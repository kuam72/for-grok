"""Used by the builds. Prints fanyi's version; with a package name, also records which package and build this is.

    python desktop/version.py            -> 0.7.0
    python desktop/version.py android    -> writes fanyi/_build.py from $BUILD_NUMBER, prints 0.7.0
"""

import os
import re
import sys
from pathlib import Path

root = Path(__file__).resolve().parent.parent
version = re.search(r'__version__ = "([^"]+)"', (root / "fanyi" / "__init__.py").read_text(encoding="utf-8")).group(1)
if len(sys.argv) > 1:
    build = int(os.environ.get("BUILD_NUMBER") or 0)
    (root / "fanyi" / "_build.py").write_text(f'BUILD = {build}\nCHANNEL = "{sys.argv[1]}"\n', encoding="utf-8")
print(version)
