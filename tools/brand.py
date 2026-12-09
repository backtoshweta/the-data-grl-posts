import random, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
TEAL=(15,76,92); ORANGE=(198,93,33); GOLD=(224,165,38); OFF=(247,241,229)
W,H=1080,1350
TOTAL=7  # set brand.TOTAL = number of slides before drawing
SER="/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERI="/usr/share/fonts/truetype/liberation/LiberationSerif-BoldItalic.ttf"
INB="/usr/share/fonts/opentype/inter/Inter-Bold.otf"
INM="/usr/share/fonts/opentype/inter/Inter-Medium.otf"
import os, subprocess
def _font(path, fam):
    if os.path.exists(path): return path
    try: return subprocess.check_output(["fc-match","-f","%{file}",fam]).decode()
    except Exception: return path
SER=_font(SER,"Liberation Serif:bold"); SERI=_font(SERI,"Liberation Serif:bold:italic")
INB=_font(INB,"Inter:bold"); INM=_font(INM,"Inter:medium")
def F(p,s): return ImageFont.truetype(p,s)
def layer(): 
    ov=Image.new("RGBA",(W,H),(0,0,0,0)); return ov,ImageDraw.Draw(ov)
def bg(seed):
    random.seed(seed)
    g=Image.new("RGB",(1,H))
    for y in range(H):
        t=y/H; top=(14,70,86); bot=(3,22,30)
        g.putpixel((0,y),tuple(int(top[i]*(1-t)+bot[i]*t) for i in range(3)))
    im=g.resize((W,H)).convert("RGBA")
    # far glows
    for cx,cy,r,c,a in [(900,180,360,(50,170,190),120),(120,1250,420,ORANGE,110),(980,1100,260,GOLD,70)]:
        ov,d=layer(); d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=c+(a,)); im.alpha_composite(ov.filter(ImageFilter.GaussianBlur(r*0.5)))
    # light rays
    ov,d=layer()
    for i in range(5):
        x=600+i*110; d.polygon([(x,-50),(x+40,-50),(x-260,H),(x-330,H)],fill=OFF+(10,))
    im.alpha_composite(ov.filter(ImageFilter.GaussianBlur(18)))
    # far bokeh (blurred)
    ov,d=layer()
    for _ in range(26):
        x,y,r=random.uniform(0,W),random.uniform(0,H),random.uniform(8,30)
        c=random.choice([GOLD,ORANGE,(90,190,205)]); d.ellipse([x-r,y-r,x+r,y+r],fill=c+(random.randint(40,90),))
    im.alpha_composite(ov.filter(ImageFilter.GaussianBlur(9)))
    # far glass cards (blurred)
    for _ in range(3):
        ov,d=layer(); x,y=random.uniform(560,960),random.uniform(80,1150); w,h=random.uniform(150,230),random.uniform(100,150)
        d.rounded_rectangle([x,y,x+w,y+h],radius=22,fill=(120,200,210,28),outline=(200,240,245,60),width=2)
        im.alpha_composite(ov.filter(ImageFilter.GaussianBlur(5)))
    # network (mid depth) right side
    pts=[(random.uniform(640,1060),random.uniform(60,1200)) for _ in range(18)]
    ov,d=layer()
    for i,a in enumerate(pts):
        for b in pts[i+1:]:
            if math.dist(a,b)<240: d.line([a,b],fill=OFF+(38,),width=2)
    im.alpha_composite(ov)
    ov,d=layer()
    for i,(x,y) in enumerate(pts):
        c=GOLD if i%3 else ORANGE; d.ellipse([x-16,y-16,x+16,y+16],fill=c+(110,))
    im.alpha_composite(ov.filter(ImageFilter.GaussianBlur(8)))
    ov,d=layer()
    for i,(x,y) in enumerate(pts):
        c=GOLD if i%3 else ORANGE; r=7 if i%4 else 10; d.ellipse([x-r,y-r,x+r,y+r],fill=c+(240,))
    im.alpha_composite(ov)
    # readability scrim on left
    ov=Image.new("RGBA",(W,H),(0,0,0,0)); px=ov.load()
    sc=Image.new("L",(W,1))
    for x in range(W): sc.putpixel((x,0),int(150*max(0,1-x/860)))
    mask=sc.resize((W,H)); dark=Image.new("RGBA",(W,H),(2,18,26,255)); dark.putalpha(mask); im.alpha_composite(dark)
    return im
def wrap(d,t,f,mw):
    out=[];c=""
    for w in t.split():
        x=(c+" "+w).strip()
        if d.textlength(x,font=f)<=mw: c=x
        else: out.append(c);c=w
    if c: out.append(c)
    return out
def para(d,t,f,x,y,mw,fill,lh=1.25):
    for ln in wrap(d,t,f,mw): d.text((x,y),ln,font=f,fill=fill); y+=f.size*lh
    return y
def chrome(im,n,source=None):
    d=ImageDraw.Draw(im)
    if source: d.text((72,1200),source,font=F(INM,21),fill=(200,215,215))
    d.text((72,1262),"Shweta Mishra",font=F(INB,27),fill=OFF); d.text((282,1262),"|",font=F(INB,27),fill=GOLD); d.text((306,1262),"@the_data_grl",font=F(INB,27),fill=OFF)
    t=f"{n}/{TOTAL}"; f=F(INB,27); d.text((W-72-d.textlength(t,font=f),1262),t,font=f,fill=GOLD)
    d.rectangle([0,H-14,W,H],fill=ORANGE)
def pill(d,t,y=72,fill=ORANGE,tc=OFF):
    f=F(INB,25); tw=d.textlength(t,font=f); d.rounded_rectangle([72,y,72+tw+52,y+52],radius=26,fill=fill); d.text((98,y+12),t,font=f,fill=tc)
def headline(d,t,y,size=82,mw=760,col=OFF):
    f=F(SER,size); y0=y
    for ln in wrap(d,t,f,mw): d.text((102,y),ln,font=f,fill=col); y+=size*1.1
    d.rectangle([72,y0+8,80,y-12],fill=ORANGE); return y
def card(im,box,fill=(4,28,36,225),outline=None):
    ov,d=layer(); d.rounded_rectangle(box,radius=24,fill=fill,outline=outline,width=3 if outline else 0); im.alpha_composite(ov)
def save(im,name): im.convert("RGB").save(name,quality=95)

import math as m
