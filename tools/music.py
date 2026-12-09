import numpy as np, sys
from scipy.signal import butter, lfilter
from scipy.io import wavfile
SR=44100; DUR=float(sys.argv[1]) if len(sys.argv)>1 else 42; MOOD=sys.argv[2] if len(sys.argv)>2 else "focus"; OUT=sys.argv[3] if len(sys.argv)>3 else "music.wav"
rng=np.random.default_rng(7)
bpm={"focus":84,"tech":112,"suspense":76,"warm":80,"cinematic":72}[MOOD]
beat=60/bpm; n=int(SR*DUR); t=np.arange(n)/SR
def midi(m): return 440*2**((m-69)/12)
prog={"focus":[[57,60,64,67],[53,57,60,64],[48,52,55,60],[55,59,62,67]],
      "tech":[[57,60,64],[53,57,60],[48,52,55],[55,59,62]],
      "suspense":[[57,60,64],[57,60,65],[56,59,64],[57,60,64]],
      "warm":[[48,52,55,59],[45,48,52,55],[53,57,60,64],[55,59,62,65]],
      "cinematic":[[50,57,62,65],[46,53,58,62],[48,55,60,64],[45,52,57,61]]}[MOOD]
bar=4*beat*2
out=np.zeros(n)
def lp(x,fc): b,a=butter(2,fc/(SR/2)); return lfilter(b,a,x)
# pad
pad=np.zeros(n)
for i in range(int(DUR/bar)+1):
    s=int(i*bar*SR); e=min(n,int((i+1)*bar*SR)+int(0.5*SR))
    if s>=n: break
    tt=np.arange(e-s)/SR; env=np.minimum(1,tt/1.2)*np.minimum(1,np.maximum(0,(e-s)/SR-tt)/1.0)
    ch=prog[i%len(prog)]
    for m in ch:
        f=midi(m-12)
        for det in (-0.12,0.12):
            ph=2*np.pi*f*2**(det/12)*tt
            pad[s:e]+=env*(2*((f*2**(det/12)*tt)%1)-1)*0.06
pad=lp(pad,1200 if MOOD!="suspense" else 700)
out+=pad
# arp / pluck
step=beat/2 if MOOD in("tech","focus") else beat
k=0
while k*step<DUR-0.2:
    s=int(k*step*SR); L=int(min(1.2,DUR-k*step)*SR); tt=np.arange(L)/SR
    ch=prog[int(k*step/bar)%len(prog)]
    m=ch[[0,2,1,3,2,1,3,2][k%8]%len(ch)]+12
    if MOOD=="suspense" and k%2: k+=1; continue
    env=np.exp(-tt*(5 if MOOD!="cinematic" else 2.5))
    out[s:s+L]+=0.09*env*np.sin(2*np.pi*midi(m)*tt)*(1 if MOOD!="warm" else 0.8)
    k+=1
# drums
if MOOD in ("tech","focus","cinematic"):
    for b in range(int(DUR/beat)):
        s=int(b*beat*SR); L=int(0.35*SR)
        if s+L>n: break
        tt=np.arange(L)/SR
        if b%2==0 or MOOD=="tech":
            kick=np.sin(2*np.pi*(50+90*np.exp(-tt*30))*tt)*np.exp(-tt*9)
            out[s:s+L]+=kick*(0.22 if MOOD!="cinematic" else 0.3)*(1 if b%4==0 or MOOD=="tech" else 0.6)
        if MOOD!="cinematic":
            hs=s+int(beat/2*SR); HL=int(0.06*SR)
            if hs+HL<n:
                hat=rng.standard_normal(HL)*np.exp(-np.arange(HL)/SR*60)
                b2,a2=butter(2,6000/(SR/2),'high'); out[hs:hs+HL]+=lfilter(b2,a2,hat)*0.05
# simple reverb
rev=out.copy()
for d,g in ((0.031,0.35),(0.047,0.3),(0.071,0.25),(0.113,0.2),(0.173,0.15)):
    D=int(d*SR); rev[D:]+=out[:-D]*g
out=lp(rev,9000)
# fades + normalize
fi=int(1.5*SR); fo=int(2.5*SR)
out[:fi]*=np.linspace(0,1,fi); out[-fo:]*=np.linspace(1,0,fo)
out=out/np.max(np.abs(out))*0.7
st=np.stack([out,np.roll(out,int(0.012*SR))],1)
wavfile.write(OUT,SR,(st*32767).astype(np.int16)); print("ok",OUT)
