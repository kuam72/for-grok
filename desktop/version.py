"""Used by the builds. Prints fanyi's version; with a package name, also records which package and build this is.

    python desktop/version.py            -> 0.8.0
    python desktop/version.py android    -> writes fanyi/_build.py from $BUILD_NUMBER, prints 0.8.0
    python desktop/version.py windows    -> the same, and writes desktop/version_info.txt (what Windows shows under "Properties")
    python desktop/version.py --changes  -> what is new in this version (the top section of CHANGES.md), for the release page
"""

import os
import re
import sys
from pathlib import Path

root = Path(__file__).resolve().parent.parent
version = re.search(r'__version__ = "([^"]+)"', (root / "fanyi" / "__init__.py").read_text(encoding="utf-8")).group(1)


def changes() -> str:
    """The lines under the first "## " heading of CHANGES.md."""
    text = (root / "CHANGES.md").read_text(encoding="utf-8")
    parts = re.split(r"^## .*$", text, flags=re.M)
    return parts[1].strip() if len(parts) > 1 else ""


if sys.argv[1:] == ["--changes"]:
    sys.stdout.reconfigure(encoding="utf-8")
    print("<!-- changes -->\n" + changes() + "\n<!-- /changes -->")
    raise SystemExit(0)
if len(sys.argv) > 1:
    build = int(os.environ.get("BUILD_NUMBER") or 0)
    (root / "fanyi" / "_build.py").write_text(f'BUILD = {build}\nCHANNEL = "{sys.argv[1]}"\n', encoding="utf-8")
    if sys.argv[1].startswith("windows"):
        nums = tuple(int(x) for x in (version.split(".") + ["0", "0"])[:3]) + (build,)
        dotted = ".".join(map(str, nums))
        fields = {"CompanyName": "fanyi", "FileDescription": "fanyi", "FileVersion": dotted, "InternalName": "fanyi",
                  "OriginalFilename": "fanyi.exe", "ProductName": "fanyi", "ProductVersion": dotted}
        table = ", ".join(f"StringStruct({k!r}, {v!r})" for k, v in fields.items())
        (root / "desktop" / "version_info.txt").write_text(
            f"VSVersionInfo(ffi=FixedFileInfo(filevers={nums}, prodvers={nums}, mask=0x3f, flags=0x0, OS=0x40004, fileType=0x1, subtype=0x0, date=(0, 0)),\n"
            f"  kids=[StringFileInfo([StringTable('080404B0', [{table}])]), VarFileInfo([VarStruct('Translation', [2052, 1200])])])\n", encoding="utf-8")
print(version)
