"""Make the Windows and Mac icon files from icon.png (run by the build; needs Pillow)."""

from pathlib import Path

from PIL import Image

here = Path(__file__).parent
img = Image.open(here / "icon.png").convert("RGBA")
img.save(here / "fanyi.ico", sizes=[(s, s) for s in (16, 24, 32, 48, 64, 128, 256)])
img.save(here / "fanyi.icns")
print("icons:", (here / "fanyi.ico").stat().st_size, (here / "fanyi.icns").stat().st_size)
