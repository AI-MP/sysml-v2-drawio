"""Write the README's preview images: one per palette, one per page of the example.

    python tools/previews.py        (after build_library.py and examples.py; needs draw.io Desktop)

Writes previews/palette-N-<name>.png, previews/diagram-N-<name>.png (the palettes by diagram type) and
previews/example-N-<page>.png.
"""
import os
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageChops

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
import build_library as b  # noqa: E402

DRAWIO = os.environ.get("DRAWIO", r"C:\Program Files\draw.io\draw.io.exe")
OUT = HERE / "previews"


def export(src: Path, png: Path, page: int | None = None) -> None:
    cmd = [DRAWIO, "--export", "--format", "png", "--scale", "1", "--border", "10", "--output", str(png)]
    if page is not None:
        cmd += ["--page-index", str(page)]  # 1-based in the draw.io CLI
    subprocess.run(cmd + [str(src)], check=True, capture_output=True)
    im = Image.open(png).convert("RGB")  # trim the white sheet to the drawing, 20 px around it
    box = ImageChops.difference(im, Image.new("RGB", im.size, "white")).getbbox()
    if box:
        im.crop((max(box[0] - 20, 0), max(box[1] - 20, 0), min(box[2] + 20, im.width), min(box[3] + 20, im.height))).save(png)


def main() -> None:
    OUT.mkdir(exist_ok=True)
    for old in OUT.glob("*.png"):
        old.unlink()
    palettes = [b.structure(), b.behaviour(), b.requirements(), b.relationships(), b.occurrences(), b.views(),
                b.templates()]
    with tempfile.TemporaryDirectory() as tmp:
        for i, p in enumerate(palettes, 1):
            name = p.file.removeprefix(f"SysML-v2-{i}-").removesuffix(".xml").lower()
            src = b.write_overview([p], Path(tmp) / f"p{i}.drawio", boxes_file=None)
            export(src, OUT / f"palette-{i}-{name}.png")
        for i, p in enumerate(b.diagrams(palettes), 1):
            name = p.file.removeprefix(f"SysML-v2-D{i}-").removesuffix(".xml").lower()
            src = b.write_overview([p], Path(tmp) / f"d{i}.drawio", boxes_file=None)
            export(src, OUT / f"diagram-{i}-{name}.png")
    for i, name in enumerate(("structure", "behaviour", "requirements"), 1):
        export(HERE / "examples" / "Mars-rover.drawio", OUT / f"example-{i}-{name}.png", page=i)
    for f in sorted(OUT.glob("*.png")):
        print(f.relative_to(HERE))


if __name__ == "__main__":
    main()
