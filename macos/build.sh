#!/bin/bash
set -euo pipefail

# Build on an Intel Mac. The signed output and all intermediates stay outside Git.
if [[ $# != 2 || $(uname -m) != x86_64 || $(/usr/sbin/sysctl -in sysctl.proc_translated) == 1 ]]; then
    echo '用法（Intel Mac）：macos/build.sh <PBS full.tar.zst 路径> <新输出目录>' >&2
    exit 1
fi
root="$(cd "$(dirname "$0")/.." && pwd)"
archive="$(cd "$(dirname "$1")" && pwd)/$(basename "$1")"
checksum=47d47906edff48d30974c606091711fcc5d50942546e8ba93b0766d7d8101f27
[[ $(/usr/bin/shasum -a 256 < "$archive") == "$checksum  -" ]] || {
    echo 'Python Build Standalone 运行时归档校验失败' >&2
    exit 1
}
mkdir "$2"
output="$(cd "$2" && pwd)"
work="$output/work"
mkdir "$work"

python="$(uv python find --managed-python 3.12.16)"
[[ $(cat "${python%/bin/*}/BUILD") == 20261201 ]] || {
    echo '需要 Python Build Standalone 3.12.16（20261201）' >&2
    exit 1
}
uv venv --python "$python" "$work/venv"
venv="$work/venv/bin/python"
uv pip install --python "$venv" --no-deps \
    altgraph==0.17.5 macholib==1.16.4 packaging==26.4 PyInstaller==6.22.3 \
    pyinstaller-hooks-contrib==2026.11 setuptools==84.2.1 zstandard==0.26.0
"$venv" -c 'import sys, zstandard; zstandard.ZstdDecompressor().copy_stream(sys.stdin.buffer, sys.stdout.buffer)' \
    < "$archive" | /usr/bin/tar -xf - -C "$work" python/licenses

"$venv" -m PyInstaller --onedir --windowed --target-arch x86_64 \
    --name PatchWorker --osx-bundle-identifier local.raycastintelzh.launcher \
    --workpath "$work/pyinstaller" --specpath "$work" --distpath "$work/dist" \
    --exclude-module _hashlib --exclude-module _ssl --exclude-module _lzma \
    --exclude-module _bz2 --exclude-module _sqlite3 --exclude-module _ctypes \
    --exclude-module _decimal "$root/patch.py"

app="$output/Raycast Intel 汉化工具.app"
mv "$work/dist/PatchWorker.app" "$app"
contents="$app/Contents"
plist="$contents/Info.plist"
/usr/bin/plutil -replace CFBundleExecutable -string Launcher "$plist"
/usr/bin/plutil -replace CFBundleName -string 'Raycast Intel 汉化工具' "$plist"
/usr/bin/plutil -replace CFBundleDisplayName -string 'Raycast Intel 汉化工具' "$plist"
/usr/bin/plutil -insert CFBundleDevelopmentRegion -string 'zh-Hans' "$plist"
/usr/bin/plutil -replace CFBundleShortVersionString -string '1.0' "$plist"
/usr/bin/plutil -insert LSMinimumSystemVersion -string '12.0' "$plist"
/usr/bin/plutil -remove CFBundleIconFile "$plist"
rm "$contents/Resources/icon-windowed.icns"
/usr/bin/clang -arch x86_64 -mmacosx-version-min=12.0 -fobjc-arc -Wall -Wextra -Werror \
    -framework Cocoa -framework UniformTypeIdentifiers "$root/macos/Launcher.m" \
    -o "$contents/MacOS/Launcher"

notices="$contents/Resources/Licenses"
mkdir "$notices"
cp "$root/LICENSE" "$notices/汉化补丁-MIT.txt"
cp "$work/python/licenses/"* "$notices/"
cp "$work/venv/lib/python3.12/site-packages/pyinstaller-6.22.3.dist-info/licenses/COPYING.txt" \
    "$notices/PyInstaller-6.22.3-COPYING.txt"
printf '%s\n' \
    'CPython 3.12.16, Astral Python Build Standalone 20261201 (x86_64-apple-darwin, pgo+lto)' \
    'https://github.com/astral-sh/python-build-standalone/releases/tag/20261201' \
    'PyInstaller 6.22.3 (bootloader, runtime hooks)' \
    'https://github.com/pyinstaller/pyinstaller/tree/v6.22.3' > "$notices/运行时版本.txt"

# PyInstaller signed the worker as the old main executable. Re-sign it as
# an auxiliary executable before sealing the app with its new main executable.
/usr/bin/codesign --force --sign - --identifier local.raycastintelzh.patchworker "$contents/MacOS/PatchWorker"
/usr/bin/codesign --force --sign - "$app"
/usr/bin/codesign --verify --deep --strict "$app"
cp "$root/macos/使用说明.txt" "$output/"
cd "$output"
/usr/bin/zip -q -r -y 'Raycast-Intel-1.104.39-汉化工具.zip' 'Raycast Intel 汉化工具.app' '使用说明.txt'
