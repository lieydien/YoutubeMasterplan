"""Contact sheet of picture candidates: python sheet.py DIR OUT.jpg [prefix ...]"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
d, out, pre = Path(sys.argv[1]), sys.argv[2], sys.argv[3:]
fs = sorted(p for p in d.glob("*.jpg") if not pre or p.stem.rsplit("_", 1)[0] in pre)
W, H, cols = 240, 185, 8
sh = Image.new("RGB", (cols * W, max(1, -(-len(fs) // cols)) * H), (30, 30, 30))
dr = ImageDraw.Draw(sh)
f = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 15)
for i, p in enumerate(fs):
    im = Image.open(p).convert("RGB")
    im.thumbnail((W - 6, H - 24))
    x, y = i % cols * W, i // cols * H
    sh.paste(im, (x + 3, y + 3))
    dr.text((x + 4, y + H - 20), p.stem, fill="yellow", font=f)
sh.save(out, quality=85)
print(len(fs), sh.size)
