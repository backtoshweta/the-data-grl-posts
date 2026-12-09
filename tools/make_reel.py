"""Also writes cover.jpg (1080x1920, from slide 1) next to the output video.
Turn 1080x1350 slide PNGs into a 1080x1920 Reel with generated music.
Usage: python3 -I make_reel.py <slides_dir> <mood: focus|tech|suspense|cinematic|warm> <out.mp4>
Slides must be named slide*.png (sorted order). First slide 5s, last 5.5s, others 6.5s."""
import sys, glob, os, subprocess
from PIL import Image, ImageFilter, ImageDraw
here=os.path.dirname(os.path.abspath(__file__))
src_dir, mood, out = sys.argv[1], sys.argv[2], sys.argv[3]
work=os.path.join(os.path.dirname(os.path.abspath(out)) or ".", "_reel_work"); os.makedirs(work, exist_ok=True)
src=sorted(glob.glob(os.path.join(src_dir,'slide*.png')))
assert src, "no slides"
durs=[5]+[6.5]*(len(src)-2)+[5.5] if len(src)>1 else [8]
lst=[]
for i,(f,d) in enumerate(zip(src,durs),1):
    s=Image.open(f).convert("RGB")
    bgimg=s.resize((1536,1920)).crop((228,0,1308,1920)).filter(ImageFilter.GaussianBlur(40))
    bgimg=Image.blend(bgimg,Image.new("RGB",(1080,1920),(4,26,34)),0.55)
    bgimg.paste(s,(0,285)); ImageDraw.Draw(bgimg).rectangle([0,1904,1080,1920],fill=(198,93,33))
    fp=os.path.join(work,f"f{i}.png"); bgimg.save(fp)
    if i==1:
        cover=os.path.join(os.path.dirname(os.path.abspath(out)),"cover.jpg"); bgimg.save(cover,quality=92)
    tmp=os.path.join(work,f"s{i}.tmp.mp4"); fin=os.path.join(work,f"s{i}.mp4")
    subprocess.run(["ffmpeg","-y","-loglevel","error","-framerate","30","-i",fp,"-vf",f"format=yuv420p,loop=-1:1,trim=duration={d},fade=t=in:st=0:d=0.35,fade=t=out:st={d-0.35}:d=0.35","-c:v","libx264","-crf","20","-preset","veryfast","-pix_fmt","yuv420p","-r","30",tmp],check=True)
    os.rename(tmp,fin); lst.append(f"file '{fin}'")
open(os.path.join(work,"list.txt"),"w").write("\n".join(lst))
total=sum(durs)
subprocess.run(["ffmpeg","-y","-loglevel","error","-f","concat","-safe","0","-i",os.path.join(work,"list.txt"),"-c","copy",os.path.join(work,"v.mp4")],check=True)
subprocess.run(["python3","-I",os.path.join(here,"music.py"),str(total+1),mood,os.path.join(work,"music.wav")],check=True)
subprocess.run(["ffmpeg","-y","-loglevel","error","-i",os.path.join(work,"v.mp4"),"-i",os.path.join(work,"music.wav"),"-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",out],check=True)
print("ok", out, total, "sec")
