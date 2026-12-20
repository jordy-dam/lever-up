"""Knipt een beeldpaar (twee panelen naast elkaar op een licht blad) in een begin- en eindbeeld van 448 x 336 webp.
Gebruik: python3 tools/pair-cut.py blad.jpg uitmap naam   ->  uitmap/naam-start.webp en naam-end.webp
Zoekt per helft het grijze paneel, laat de rand weg en vult tot 4:3 aan met de achtergrond van het paneel,
zodat de hele figuur in beeld blijft. Vereist pillow en numpy."""
import sys, os
import numpy as np
from PIL import Image
src, outdir, name = sys.argv[1:4]
im = Image.open(src).convert("RGB")
a = np.asarray(im).astype(int)
H, W = a.shape[:2]
page = np.median(a[:12, :12].reshape(-1, 3), axis=0)
mask = (np.abs(a - page).max(axis=2) > 6)
OW, OH = 448, 336
os.makedirs(outdir, exist_ok=True)
for half, suffix in ((0, "start"), (1, "end")):
    x0, x1 = (0, W // 2) if half == 0 else (W // 2, W)
    m = mask[:, x0:x1]
    cols = np.where(m.mean(axis=0) > 0.5)[0]; rows = np.where(m.mean(axis=1) > 0.4)[0]
    ins = 8
    box = (x0 + cols[0] + ins, rows[0] + ins, x0 + cols[-1] + 1 - ins, rows[-1] + 1 - ins)
    p = im.crop(box)
    s = min(OW / p.width, OH / p.height)
    p = p.resize((round(p.width * s), round(p.height * s)), Image.LANCZOS)
    out = Image.new("RGB", (OW, OH))
    ox, oy = (OW - p.width) // 2, (OH - p.height) // 2
    if ox > 0:
        out.paste(p.crop((0, 0, 1, p.height)).resize((ox, p.height)), (0, oy))
        out.paste(p.crop((p.width - 1, 0, p.width, p.height)).resize((OW - ox - p.width, p.height)), (ox + p.width, oy))
    out.paste(p, (ox, oy))
    if oy > 0:
        out.paste(out.crop((0, oy, OW, oy + 1)).resize((OW, oy)), (0, 0))
        out.paste(out.crop((0, oy + p.height - 1, OW, oy + p.height)).resize((OW, OH - oy - p.height)), (0, oy + p.height))
    f = os.path.join(outdir, name + "-" + suffix + ".webp")
    out.save(f, quality=82)
    print(f, box)
