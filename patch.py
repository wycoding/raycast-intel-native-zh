#!/usr/bin/env python3
"""Build a network-disabled, local Raycast UI preview from the official app."""
import argparse
import hashlib
import json
import platform
import plistlib
import shutil
import struct
import subprocess
import sys
import tempfile
import uuid
from pathlib import Path

from emoji_names import localize_emoji
from ui_strings import apply_ui_strings

VERSION = "1.104.39"
BUNDLE_ID = "com.raycast.macos"
TEAM_ID = "SY64MV22J9"
EXECUTABLE_HASH = "01a4a31d851ae9471d9de829ba082059a3e82eee9caf61b53d839fac0f46ca1e"
EXECUTABLE = Path("Contents/MacOS/Raycast")
INFO = Path("Contents/Info.plist")
DEFAULT_OUTPUT = Path.home() / "Library/Application Support/Raycast Intel Zh"

# The executable fingerprint fixes the entire layout of this universal binary.
# These offsets are relative to the Intel slice. The untouched arm64 slice
# begins at a different offset and is outside every edit below.
INTEL_SLICE = 0x4000
TEXT_PADDING = 0x2D9AF00
SMALL_LABELS = (
    (0xF5B67A, b"\x48\xbe", b"\x48\xba", "Startup", "启动"),
    (0xF5BD37, b"\x48\xbe", b"\x48\xba", "Raycast Hotkey", "唤出快捷键"),
    (0xF5C136, b"\x48\xba", b"\x48\xb9", "Menu Bar Icon", "菜单栏图标"),
    (0xF5C9F5, b"\x48\xba", b"\x48\xb9", "Text Size", "字号"),
    (0xF5CD53, b"\x48\xba", b"\x48\xb9", "Window Mode", "窗口模式"),
    (0xF5D025, b"\x48\xba", b"\x48\xb9", "Favorites", "收藏"),
)


def run(*arguments):
    subprocess.run(arguments, check=True, stdout=sys.stderr, stderr=sys.stderr)


def verify_source(app):
    info = plistlib.loads((app / INFO).read_bytes())
    if (
        info.get("CFBundleIdentifier") != BUNDLE_ID
        or info.get("CFBundleShortVersionString") != VERSION
        or info.get("CFBundleVersion") != "0"
        or info.get("CFBundleExecutable") != EXECUTABLE.name
    ):
        version = info.get("CFBundleShortVersionString", "未知")
        build_number = info.get("CFBundleVersion", "未知")
        raise ValueError(f"找到版本 {version}（构建 {build_number}）。需要官方 Raycast {VERSION}（构建 0）")
    digest = hashlib.sha256((app / EXECUTABLE).read_bytes()).hexdigest()
    if digest != EXECUTABLE_HASH:
        raise ValueError(f"可执行文件 SHA-256 不匹配：{digest}")
    requirement = (
        f'anchor apple generic and identifier "{BUNDLE_ID}" and '
        f'certificate leaf[subject.OU] = "{TEAM_ID}"'
    )
    try:
        run("/usr/bin/codesign", "--verify", "--deep", "--strict", "-R=" + requirement, app)
    except subprocess.CalledProcessError as error:
        raise ValueError("官方签名校验未通过") from error


def apply_translations(binary):
    data = bytearray(binary.read_bytes())

    def replace(offset, expected, replacement):
        index = INTEL_SLICE + offset
        if len(expected) != len(replacement) or data[index:index + len(expected)] != expected:
            raise ValueError(f"Intel 切片偏移 {offset:#x} 的原始字节不匹配")
        data[index:index + len(expected)] = replacement

    def small_string(text):
        utf8 = text.encode("utf-8")
        if len(utf8) > 15:
            raise ValueError(f"Swift 小字符串超出 15 字节：{text}")
        tag = 0xE0 if utf8.isascii() else 0xA0
        return utf8.ljust(15, b"\0") + bytes([tag | len(utf8)])

    for offset, first_opcode, second_opcode, english, chinese in SMALL_LABELS:
        old = small_string(english)
        new = small_string(chinese)
        replace(
            offset,
            first_opcode + old[:8] + second_opcode + old[8:],
            first_opcode + new[:8] + second_opcode + new[8:],
        )

    def redirect_literal(destination, chinese, references):
        # Swift's immortal large String has a pointer biased by 32 bytes.
        # The ASCII flag must be clear for UTF-8. The replacement text is NFC.
        utf8 = chinese.encode("utf-8")
        replace(destination, bytes(len(utf8) + 1), utf8 + b"\0")
        for lea, opcode, original, count_at, old_count, count_adjustment in references:
            instruction_end = lea + 7
            old_address = struct.pack("<i", original - 32 - instruction_end)
            new_address = struct.pack("<i", destination - 32 - instruction_end)
            replace(lea, opcode + old_address, opcode + new_address)
            replace(
                count_at,
                struct.pack("<Q", 0xD000000000000000 | old_count),
                struct.pack("<Q", 0x5000000000000000 | (len(utf8) + count_adjustment)),
            )

    # Zero-filled alignment space after __eh_frame and before __DATA_CONST.
    # Redirect the UI references without touching other references to the English literals.
    redirect_literal(TEXT_PADDING, "Raycast 设置", (
        (0xF87C54, b"\x48\x8d\x0d", 0x2AD3CD0, 0xF87C76, 16, 0),
    ))
    redirect_literal(TEXT_PADDING + 0x40, "搜索应用和命令", (
        # The first site subtracts three from the count before passing the String.
        (0xBB2FCF, b"\x48\x8d\x35", 0x2B16CB0, 0xBB2FDB, 31, 3),
        (0xBC4B17, b"\x48\x8d\x05", 0x2B16CB0, 0xBC4B36, 28, 0),
    ))
    apply_ui_strings(memoryview(data)[INTEL_SLICE:], replace, small_string)
    binary.write_bytes(data)


def configure_isolation(app, identifier, name):
    info_path = app / INFO
    info = plistlib.loads(info_path.read_bytes())
    info["CFBundleIdentifier"] = identifier
    info["CFBundleName"] = name
    info["CFBundleDisplayName"] = name
    for key in ("CFBundleURLTypes", "CFBundleDocumentTypes"):
        info.pop(key, None)
    info_path.write_bytes(plistlib.dumps(info))

    # The preview must not register the original app's login item or App Intents.
    for path in ("Contents/Extensions", "Contents/Library"):
        shutil.rmtree(app / path)
    (app / "Contents/embedded.provisionprofile").unlink()


def build(source, output, language):
    verify_source(source)
    output.mkdir(parents=True, exist_ok=True, mode=0o700)
    directory = Path(tempfile.mkdtemp(prefix=f"Raycast-{language}-", dir=output))
    token = uuid.uuid4().hex
    identifier = f"local.raycastintelzh.preview.{token}"
    # Raycast also uses CFBundleName in its isolated copy's Keychain label.
    name = f"Raycast Intel Preview {token}"
    staged = directory / ".building.app"
    app = directory / "Raycast Intel Preview.app"
    try:
        run("/usr/bin/ditto", source, staged)
        verify_source(staged)
        emoji_names = 0
        if language == "zh-Hans":
            apply_translations(staged / EXECUTABLE)
            emoji_names = localize_emoji(staged)
        configure_isolation(staged, identifier, name)

        entitlements = directory / "sandbox.plist"
        entitlements.write_bytes(plistlib.dumps({"com.apple.security.app-sandbox": True}))
        run("/usr/bin/codesign", "--force", "--sign", "-", "--entitlements", entitlements, staged)
        run("/usr/bin/codesign", "--verify", "--deep", "--strict", staged)
        entitlements.unlink()
        staged.rename(app)
    except BaseException:
        shutil.rmtree(directory)
        raise
    return {
        "app": str(app), "bundle_id": identifier, "keychain_label": name,
        "language": language, "emoji_names": emoji_names,
    }


def main():
    parser = argparse.ArgumentParser(description="生成 Intel Raycast 1.104.39 的隔离预览副本")
    parser.add_argument("--source", type=Path, default=Path("/Applications/Raycast.app"))
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--check", action="store_true", help="仅校验官方应用")
    parser.add_argument("--english", action="store_true", help="生成英文对照副本")
    args = parser.parse_args()

    try:
        if platform.system() != "Darwin" or platform.machine() != "x86_64":
            raise ValueError("此版本需要 Intel macOS")
        if subprocess.check_output(
            ("/usr/sbin/sysctl", "-in", "sysctl.proc_translated"), text=True
        ).strip() == "1":
            raise ValueError("此版本需要 Intel Mac，当前进程在 Rosetta 下运行")
        try:
            source = args.source.expanduser().resolve(strict=True)
        except FileNotFoundError as error:
            raise ValueError("找不到 Raycast 应用，请确认位置或选择其他应用") from error
        if args.check:
            verify_source(source)
            print(json.dumps({"version": VERSION}, ensure_ascii=False))
            return
        output = args.output_dir.expanduser().resolve()
        if source == output or source in output.parents or any(part.endswith(".app") for part in output.parts):
            raise ValueError("请选择应用包之外的输出目录")
        result = build(source, output, "en" if args.english else "zh-Hans")
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        operation = "检查" if args.check else "生成"
        parser.exit(1, f"{operation}失败：{error}\n")
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
