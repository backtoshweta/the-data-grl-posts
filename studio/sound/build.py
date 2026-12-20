"""build.py <reel> [--voice voice.wav]
Scores a rendered Reel: music composed to the timeline + synced SFX, mastered to -14 LUFS / -1.5 dBTP,
muxed onto the untouched video stream (-c:v copy). With --voice, music+SFX duck under the voice."""
import sys, json, subprocess, os, re, numpy as np
sys.path.insert(0,os.path.dirname(__file__))
from scipy.io import wavfile
from engine import SR
from scores import SCORES, SFXFN
reel=sys.argv[1]; voice=sys.argv[sys.argv.index('--voice')+1] if '--voice' in sys.argv else None
OUT='/home/claude/studio/out'
fn,desc=SCORES[reel]; M,G,cue,sfx=fn()
for t,kind,kw,g,label in sfx:
    x=SFXFN[kind](**kw)
    if kind=='whoosh': t=t-kw.get('dur',.5)*.5   # whoosh peaks on the visual moment
    M.add('sfx',t,x,g,pan=0,verb=.12)
mix=M.render(fade_out={'join':.8,'nextword':.9,'lab':1.4}[reel])
raw=f'{OUT}/{reel}_score_raw.wav'; wavfile.write(raw,SR,(mix.T/ max(1e-9,np.abs(mix).max())*.7).astype(np.float32))
def loudnorm(src,dst,I=-14,TP=-1.5):
    r=subprocess.run(['ffmpeg','-hide_banner','-i',src,'-af',f'loudnorm=I={I}:TP={TP}:LRA=9:print_format=json','-f','null','-'],capture_output=True,text=True).stderr
    j=json.loads(r[r.rindex('{'):r.rindex('}')+1])
    af=f"loudnorm=I={I}:TP={TP}:LRA=9:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true"
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',src,'-af',af,'-ar','48000',dst],check=True)
audio=f'{OUT}/{reel}_score.wav'
if voice:
    # voice-over: duck music+sfx ~8 dB under speech, smooth attack/release, then master
    duck=f'{OUT}/{reel}_ducked.wav'
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',raw,'-i',voice,'-filter_complex',
      '[1:a]aformat=channel_layouts=stereo,asplit=2[v1][v2];[0:a][v1]sidechaincompress=threshold=0.03:ratio=6:attack=40:release=450:makeup=1[bed];[bed][v2]amix=inputs=2:duration=first:weights=1 1.6:normalize=0',duck],check=True)
    loudnorm(duck,audio)
else: loudnorm(raw,audio)
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'{OUT}/{reel}_v.mp4','-i',audio,'-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','256k','-shortest',f'{OUT}/{reel}_reel_v2.mp4'],check=True)
json.dump({'reel':reel,'music':desc,'tempo_map':G.report(),'cues':[(round(t,2),c) for t,c in cue],'sfx':[(t,l) for t,_,_,_,l in sfx]},open(f'{OUT}/{reel}_cuesheet.json','w'),indent=1)
print(reel,'ok; tempo map',G.report())
