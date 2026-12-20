import sys, asyncio, json, subprocess, os
from playwright.async_api import async_playwright
reel=sys.argv[1]; mode=sys.argv[2] if len(sys.argv)>2 else "video"; FPS=30
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader"])
        pg=await b.new_page(viewport={"width":540,"height":960},device_scale_factor=2)
        msgs=[]; pg.on("console",lambda m: msgs.append(m.text)); pg.on("pageerror",lambda e: msgs.append("ERR "+str(e)))
        await pg.goto(f"http://127.0.0.1:8765/page.html?reel={reel}")
        try: await pg.wait_for_function("window.ready==1",timeout=30000)
        except Exception as e: print("\n".join(msgs)); raise
        meta=await pg.evaluate("window.meta"); D=meta["duration"]
        json.dump(meta,open(f"out/{reel}_meta.json","w"))
        if mode=="stills":
            ts=[float(x) for x in sys.argv[3].split(",")]
            for t in ts:
                await pg.evaluate(f"renderAt({t})"); await pg.screenshot(path=f"out/{reel}_st_{t:05.1f}.jpg",type="jpeg",quality=88)
        else:
            os.makedirs(f"out/{reel}_fr",exist_ok=True)
            n=int(D*FPS)
            for i in range(n):
                await pg.evaluate(f"renderAt({i/FPS})"); await pg.screenshot(path=f"out/{reel}_fr/{i:05d}.jpg",type="jpeg",quality=92)
            subprocess.run(["ffmpeg","-y","-loglevel","error","-framerate",str(FPS),"-i",f"out/{reel}_fr/%05d.jpg","-c:v","libx264","-preset","veryfast","-crf","18","-pix_fmt","yuv420p",f"out/{reel}_v.mp4"],check=True)
        if msgs: print("console:", msgs[:5])
        await b.close()
asyncio.run(main())
