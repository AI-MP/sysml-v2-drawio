"""Cut each shape out of the overview PNG for the side-by-side check with OMG's pictures.

draw.io's export offset is not exactly predictable, so this measures it: it exports a copy of the overview with a
small red marker at each shape box's top-left corner, finds the markers, and cuts the clean PNG at those pixels.
Usage: python crops.py <overview.drawio> <overview.png (--scale 1.2)> <overview-boxes.json> <outDir> [firstNumber]
Keep each PNG under 16384 px tall (Chromium's limit; draw.io squashes taller exports): one page per palette if needed.
"""
import json
import os
import subprocess
import sys
from pathlib import Path

from PIL import Image

DRAWIO = os.environ.get("DRAWIO", r"C:\Program Files\draw.io\draw.io.exe")  # draw.io desktop CLI
SCALE = 1.2
drawio, png, boxes_file, out = (Path(a) for a in sys.argv[1:5])
START = int(sys.argv[5]) if len(sys.argv) > 5 else 0  # crops are numbered START+1, START+2, ...
boxes = json.loads(boxes_file.read_text(encoding="utf-8"))["boxes"]
out.mkdir(parents=True, exist_ok=True)

markers = "".join(
    f'<mxCell id="mk{i}" value="" style="rounded=0;fillColor=#ff0000;strokeColor=none" vertex="1" parent="1">'
    f'<mxGeometry x="{b["x"]}" y="{b["y"]}" width="3" height="3" as="geometry"/></mxCell>'
    for i, b in enumerate(boxes)
)
calib = out / "_calibration.drawio"
calib.write_text(drawio.read_text(encoding="utf-8").replace("</root>", markers + "</root>"), encoding="utf-8")
calib_png = calib.with_suffix(".png")
subprocess.run([DRAWIO, "--export", "--format", "png", "--scale", str(SCALE), "--border", "10", "--output",
                str(calib_png), str(calib)], check=True, capture_output=True)
cal = Image.open(calib_png).convert("RGB")
clean = Image.open(png)
assert cal.size == clean.size, (cal.size, clean.size)
px = cal.load()
W, H = cal.size


def red(x: int, y: int) -> bool:
    r, g, b = px[x, y]
    return r > 200 and g < 60 and b < 60


# All red pixels, then the top-left of each marker cluster.
reds = sorted({(x, y) for y in range(H) for x in range(0, W, 1) if red(x, y)}, key=lambda p: (p[1], p[0]))
found = []
for x, y in reds:  # one point per marker: skip red pixels close to one already taken
    if all(abs(x - fx) > 6 or abs(y - fy) > 6 for fx, fy in found[-400:]):
        found.append((x, y))
found = [(min(x for x, y in reds if abs(x - fx) <= 6 and abs(y - fy) <= 6),
          min(y for x, y in reds if abs(x - fx) <= 6 and abs(y - fy) <= 6)) for fx, fy in found]
if len(found) != len(boxes):
    raise SystemExit(f"found {len(found)} markers for {len(boxes)} boxes")
# Pair markers with boxes in layout order (row by row, left to right): the render drifts down the page, so a
# position formula would pick a neighbour's marker further down.
def rows_of(points, key_y, key_x, tol):
    out = []
    for pt in sorted(points, key=key_y):
        if out and abs(key_y(pt) - key_y(out[-1][0])) <= tol:
            out[-1].append(pt)
        else:
            out.append([pt])
    return [sorted(r, key=key_x) for r in out]


marker_order = [m for r in rows_of(found, lambda q: q[1], lambda q: q[0], 4) for m in r]
box_order = [bx for r in rows_of(list(enumerate(boxes)), lambda q: q[1]["y"], lambda q: q[1]["x"], 1) for bx in r]
if [len(r) for r in rows_of(found, lambda q: q[1], lambda q: q[0], 4)] != \
        [len(r) for r in rows_of(list(enumerate(boxes)), lambda q: q[1]["y"], lambda q: q[1]["x"], 1)]:
    raise SystemExit("marker rows do not match box rows")
clean = clean.convert("RGB")
for (mx, my), (i, b) in zip(marker_order, box_order):
    box = (mx, my, round(mx + b["w"] * SCALE), round(my + b["h"] * SCALE))
    crop = Image.new("RGB", (box[2] - box[0], box[3] - box[1]), "white")  # past the image edge: white, not black
    crop.paste(clean.crop((box[0], box[1], min(box[2], W), min(box[3], H))), (0, 0))
    crop.save(out / f"{START + i + 1:03d}.png")
calib.unlink()
calib_png.unlink()
print(f"{len(boxes)} crops → {out}")
