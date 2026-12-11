"""Use the Mac's local Simplified Chinese emoji names in the preview."""
import json
import plistlib
from pathlib import Path


SYSTEM_NAMES = Path(
    "/System/Library/PrivateFrameworks/CoreEmoji.framework/Resources/"
    "zh_CN.lproj/AppleName.strings"
)
EMOJI_RESOURCE = Path("Contents/Resources/emoji.json")


def localize_table(table, names):
    translated = 0
    for row in table["emoji"]:
        name = names.get(row["s"])
        if not isinstance(name, str) or not name.strip() or name == row["n"]:
            continue
        original = row["n"]
        aliases = row.setdefault("a", [])
        if original not in aliases:
            aliases.append(original)
        row["n"] = name
        translated += 1
    return translated


def localize_emoji(app):
    if not SYSTEM_NAMES.is_file():
        return 0
    resource = app / EMOJI_RESOURCE
    table = json.loads(resource.read_bytes())
    names = plistlib.loads(SYSTEM_NAMES.read_bytes())
    translated = localize_table(table, names)
    if translated:
        resource.write_text(json.dumps(table, ensure_ascii=False), encoding="utf-8")
    return translated
