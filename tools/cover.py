"""Brand Reel cover, 1080x1920. Key text sits in the middle 1080x1350 so it survives the profile-grid crop.
Usage (python3 -I): from cover import make_cover
make_cover("out/cover.png", eyebrow="THE WORLD OF DATA", lines=["5 data terms","everyone"], gold="uses wrong.", sub="Even people who work in data.", seed=1)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import brand
from brand import F, SER, SERI, INB, INM, ORANGE, GOLD, OFF, para, wrap
from PIL import ImageDraw
def make_cover(path, eyebrow, lines, gold, sub="", seed=1):
    brand.H = 1920
    try:
        im = brand.bg(seed)
    finally:
        brand.H = 1350
    d = ImageDraw.Draw(im)
    f = F(INB, 30); tw = d.textlength(eyebrow, font=f)
    d.rounded_rectangle([72, 430, 72+tw+56, 490], radius=30, fill=ORANGE); d.text((100, 444), eyebrow, font=f, fill=OFF)
    size = 112
    while any(d.textlength(l, font=F(SER, size)) > 930 for l in lines) or d.textlength(gold, font=F(SERI, int(size*1.15))) > 930:
        size -= 4
    y = 560
    for l in lines: d.text((72, y), l, font=F(SER, size), fill=OFF); y += int(size*1.1)
    d.text((72, y), gold, font=F(SERI, int(size*1.15)), fill=GOLD); y += int(size*1.45)
    d.rectangle([72, y, 430, y+9], fill=ORANGE); y += 50
    if sub: y = para(d, sub, F(INM, 44), 72, y, 900, OFF, 1.3)
    d.rounded_rectangle([72, y+40, 340, y+116], radius=38, fill=ORANGE); d.text((106, y+57), "▶  Watch", font=F(INB, 34), fill=OFF)
    f = F(INB, 30); d.text((72, 1640), "Shweta Mishra", font=f, fill=OFF); d.text((302, 1640), "|", font=f, fill=GOLD); d.text((328, 1640), "@the_data_grl", font=f, fill=OFF)
    d.rectangle([0, 1904, 1080, 1920], fill=ORANGE)
    im.convert("RGB").save(path)
    return path
