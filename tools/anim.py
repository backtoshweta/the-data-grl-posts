# Small motion-graphics engine: cached element images + per-frame compositing, piped to ffmpeg.
import math, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H,FPS=1080,1920,30
TEAL=(15,76,92); DEEP=(9,48,58); ORANGE=(198,93,33); GOLD=(224,165,38); OFF=(247,241,229); INK=(22,40,46); RED=(190,60,50)
SER="/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERI="/usr/share/fonts/truetype/liberation/LiberationSerif-BoldItalic.ttf"
INB="/usr/share/fonts/opentype/inter/Inter-Bold.otf"
INM="/usr/share/fonts/opentype/inter/Inter-Medium.otf"
MONO="/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
def F(p,s): return ImageFont.truetype(p,s)
def wrap(t,f,mw):
    d=ImageDraw.Draw(Image.new("L",(1,1))); out=[];c=""
    for w in t.split():
        x=(c+" "+w).strip()
        if d.textlength(x,font=f)<=mw: c=x
        else: out.append(c); c=w
    return out+([c] if c else [])
def text(t,font,color,mw=940,lh=1.15,align="left"):
    lines=[]
    for para in t.split("\n"): lines+=wrap(para,font,mw) if para else [""]
    asc,desc=font.getmetrics(); step=int(font.size*lh)
    d0=ImageDraw.Draw(Image.new("L",(1,1)))
    w=int(max(d0.textlength(l,font=font) for l in lines))+4; h=step*(len(lines)-1)+asc+desc+4
    im=Image.new("RGBA",(w,h),(0,0,0,0)); d=ImageDraw.Draw(im)
    for i,l in enumerate(lines):
        x=(w-d.textlength(l,font=font))/2 if align=="center" else 0
        d.text((x,i*step),l,font=font,fill=color)
    return im
def box(w,h,fill,outline=None,r=28,width=4,shadow=True):
    pad=30 if shadow else 0
    im=Image.new("RGBA",(w+2*pad,h+2*pad),(0,0,0,0))
    if shadow:
        s=Image.new("RGBA",im.size,(0,0,0,0)); ImageDraw.Draw(s).rounded_rectangle([pad,pad+10,pad+w,pad+h+10],r,fill=(10,40,50,55))
        im.alpha_composite(s.filter(ImageFilter.GaussianBlur(14)))
    ImageDraw.Draw(im).rounded_rectangle([pad,pad,pad+w,pad+h],r,fill=fill,outline=outline,width=width if outline else 0)
    return im, pad
def ease(x): x=max(0,min(1,x)); return 1-(1-x)**3
class El:
    def __init__(s,img,x,y,t0,t1,dx=0,dy=60,dur=0.45):
        s.img,s.x,s.y,s.t0,s.t1,s.dx,s.dy,s.dur=img,x,y,t0,t1,dx,dy,dur
    def draw(s,frame,t):
        if t<s.t0 or t>s.t1: return
        a=ease((t-s.t0)/s.dur)*min(1,max(0,(s.t1-t)/0.3))
        if a<=0.01: return
        x=int(s.x+s.dx*(1-ease((t-s.t0)/s.dur))); y=int(s.y+s.dy*(1-ease((t-s.t0)/s.dur)))
        im=s.img
        if a<0.999:
            im=im.copy(); al=im.getchannel("A").point(lambda v:int(v*a)); im.putalpha(al)
        frame.alpha_composite(im,(x,y)) if x>=0 and y>=0 else frame.paste(im,(x,y),im)
def render(path,dur,bg,els,extra=None):
    p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-preset","veryfast","-crf","19","-pix_fmt","yuv420p",path],stdin=subprocess.PIPE)
    n=int(dur*FPS)
    for i in range(n):
        t=i/FPS; fr=bg.copy()
        for e in els: e.draw(fr,t)
        if extra: extra(fr,t)
        p.stdin.write(fr.convert("RGB").tobytes())
    p.stdin.close(); p.wait()
def still(dur_t,bg,els,extra=None):
    fr=bg.copy()
    for e in els: e.draw(fr,dur_t)
    if extra: extra(fr,dur_t)
    return fr.convert("RGB")
