import sys, asyncio
from playwright.async_api import async_playwright
from PIL import Image, ImageDraw, ImageFont, ImageFilter
reel,t,light=sys.argv[1],float(sys.argv[2]),sys.argv[3]=="light"
title=sys.argv[4]; kicker=sys.argv[5]; tag=sys.argv[6]
async def grab():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader"])
        pg=await b.new_page(viewport={"width":540,"height":960},device_scale_factor=2)
        await pg.goto(f"http://127.0.0.1:8765/page.html?reel={reel}"); await pg.wait_for_function("window.ready==1",timeout=30000)
        await pg.evaluate(f"renderAt({t})"); await pg.evaluate("document.getElementById('ov').style.display='none'")
        await pg.screenshot(path=f"out/{reel}_coverbg.jpg",type="jpeg",quality=95); await b.close()
asyncio.run(grab())
im=Image.open(f"out/{reel}_coverbg.jpg").convert("RGB")
F="/home/claude/studio/fonts/"
anton=ImageFont.truetype(F+"Anton-Regular.ttf",150); kf=ImageFont.truetype(F+"InterDisplay-SemiBold.otf",44); tf=ImageFont.truetype(F+"InterDisplay-Bold.otf",30)
ink=(22,40,46) if light else (255,255,255); gold=(224,165,38); orange=(198,93,33); teal=(15,76,92)
# scrim band for legibility in the 4:5 grid-safe centre
sc=Image.new("L",im.size,0); d=ImageDraw.Draw(sc); d.rectangle([0,560,1080,1360],fill=110 if not light else 150); sc=sc.filter(ImageFilter.GaussianBlur(120))
col=Image.new("RGB",im.size,(4,14,20) if not light else (244,239,230)); im=Image.composite(col,im,sc)
d=ImageDraw.Draw(im)
lines=title.split("|"); y=690
d.rounded_rectangle([90,y-110,90+d.textlength(tag,font=tf)+48,y-56],radius=27,fill=teal if not light else orange); d.text((114,y-102),tag,font=tf,fill=(255,255,255))
for i,l in enumerate(lines):
    d.text((90,y),l,font=anton,fill=gold if (i==len(lines)-1) else ink); y+=170
d.text((92,y+20),kicker,font=kf,fill=ink)
d.text((92,1740),"@the_data_grl",font=tf,fill=ink)
im.save(f"out/{reel}_cover.jpg",quality=92); print("cover ok")
