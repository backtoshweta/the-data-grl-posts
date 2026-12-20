"""Scoring engine for @the_data_grl Reels.
Original music + sound design, generated in code (no licensing issues), composed to the
video's own timeline: a tempo map puts every section start on a downbeat."""
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
SR=44100
rng=np.random.default_rng(11)
def N(sec): return max(1,int(round(sec*SR)))
def tt(L): return np.arange(L)/SR
def mf(m): return 440*2**((m-69)/12)
def _sos(kind,f,o=2):
    ny=SR/2
    if kind=='band': f=[max(20,f[0])/ny,min(f[1],ny*.98)/ny]
    else: f=min(max(f,20),ny*.98)/ny
    return butter(o,f,btype=kind,output='sos')
def lp(x,f,o=2): return sosfilt(_sos('low',f,o),x)
def hp(x,f,o=2): return sosfilt(_sos('high',f,o),x)
def bp(x,lo,hi,o=2): return sosfilt(_sos('band',[lo,hi],o),x)
def noise(L): return rng.standard_normal(L)
def saw(f,t): return 2*((f*t)%1)-1
def adsr(L,a=.005,d=.1,s=.7,r=.2):
    t=tt(L); dur=L/SR; e=np.where(t<a,t/max(a,1e-4),s+(1-s)*np.exp(-(t-a)/max(d,1e-4)))
    rel=np.clip((dur-t)/max(r,1e-4),0,1); return e*rel
def sweep_filter(x,f0,f1,q=2.5,curve=2.0):
    """time-varying state-variable band-pass (per-sample)"""
    L=len(x); out=np.empty(L); lo=bd=0.0
    fs=f0*(f1/f0)**(np.linspace(0,1,L)**(1/curve)); F=2*np.sin(np.pi*np.clip(fs,20,SR/3)/SR); damp=1/q
    for i in range(L):
        h=x[i]-lo-damp*bd; bd+=F[i]*h; lo+=F[i]*bd; out[i]=bd
    return out
# ---------------- instruments ----------------
def kick(soft=False,tone=1.0):
    L=N(.5); t=tt(L); f=44+(95 if soft else 150)*np.exp(-t*(28 if soft else 34))
    x=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*(6 if soft else 8))
    x+= (.12 if soft else .3)*hp(noise(L),2500)*np.exp(-t*400)
    return x*tone
def clap():
    L=N(.35); t=tt(L); n=bp(noise(L),900,3500); e=np.zeros(L)
    for d in (0,.011,.022): e+=np.where(t>=d,np.exp(-(t-d)*(140 if d<.02 else 18)),0)
    return n*e*.7
def snare():
    L=N(.25); t=tt(L); return (.6*bp(noise(L),1500,6000)*np.exp(-t*22)+.5*np.sin(2*np.pi*190*t)*np.exp(-t*30))
def hat(open_=False):
    L=N(.32 if open_ else .06); t=tt(L); return hp(noise(L),7500,4)*np.exp(-t*(11 if open_ else 75))*.5
def shaker():
    L=N(.09); t=tt(L); e=np.minimum(1,t/.012)*np.exp(-t*45); return bp(noise(L),4500,10000)*e*.35
def rim():
    L=N(.06); t=tt(L); return (np.sin(2*np.pi*1700*t)+.5*bp(noise(L),2000,6000))*np.exp(-t*90)*.4
def crash(L=1.8):
    L=N(L); t=tt(L); return hp(noise(L),5000,2)*np.exp(-t*2.6)*.35
def bass(m,dur,cut=500,pluck=True):
    L=N(dur); t=tt(L); f=mf(m)
    x=.55*saw(f,t)+.6*np.sin(2*np.pi*f*t)+.3*np.sin(2*np.pi*f/2*t)
    x=lp(x*(.5+np.exp(-t*12)),cut) if pluck else lp(x,cut)
    return x*adsr(L,.004,.18 if pluck else .6,.55,.05)
def pad(chord,dur,cut=1800,a=.5,r=1.0,bright=1.0):
    L=N(dur+r); t=tt(L); out=np.zeros((2,L))
    for ch in (0,1):
        x=np.zeros(L)
        for m in chord:
            f=mf(m)
            for d in ((-7,4) if ch==0 else (5,-4)):
                ph=rng.random()
                x+=saw(f*2**(d/1200),t+ph/f)
        x=lp(x,cut*bright,2)/len(chord)
        e=np.minimum(1,t/a)*np.clip((dur+r-t)/r,0,1)
        out[ch]=x*e*.5
    return out
def pluck(m,dur=.5,bright=3000,decay=6):
    L=N(dur); t=tt(L); f=mf(m)
    x=np.sin(2*np.pi*f*t)+.35*np.sign(np.sin(2*np.pi*f*t))*np.exp(-t*25)+.2*np.sin(2*np.pi*2*f*t)*np.exp(-t*12)
    return lp(x,bright)*np.exp(-t*decay)*np.minimum(1,t/.002)*.5
def marimba(m,dur=.8):
    L=N(dur); t=tt(L); f=mf(m)
    x=np.sin(2*np.pi*f*t)*np.exp(-t*7)+.25*np.sin(2*np.pi*4*f*t)*np.exp(-t*30)+.1*np.sin(2*np.pi*9.9*f*t)*np.exp(-t*60)
    return x*np.minimum(1,t/.002)*.5
def bell(m,dur=2.5,index=2.2,decay=2.2):
    L=N(dur); t=tt(L); f=mf(m)
    x=np.sin(2*np.pi*f*t+index*np.exp(-t*3)*np.sin(2*np.pi*3.5*f*t))*np.exp(-t*decay)
    return x*np.minimum(1,t/.003)*.4
def stab(chord,dur=.35,cut=3200):
    L=N(dur+.3); t=tt(L); x=np.zeros(L)
    for m in chord:
        for d in (-6,6): x+=saw(mf(m)*2**(d/1200),t)
    x=lp(x*(np.exp(-t*7)),cut)/len(chord)
    return x*adsr(L,.003,.12,.25,.25)*.8
def lead_arp(m,dur,cut=2600):
    L=N(dur); t=tt(L); f=mf(m)
    x=np.sign(np.sin(2*np.pi*f*t))*.5+saw(f*1.004,t)*.5
    xd=lp(x,cut*.4); xb=lp(x,cut*1.4); x=xd+(xb-xd)*np.exp(-t*14)
    return x*np.exp(-t*7)*np.minimum(1,t/.002)*.35
# ---------------- sound design ----------------
def riser(dur,f0=250,f1=7000,tone=None):
    L=N(dur); t=tt(L); x=sweep_filter(noise(L),f0,f1,q=3)*(t/dur)**2.2*.9*np.clip((dur-t)/.06,0,1)
    if tone: x+=.25*np.sin(2*np.pi*np.cumsum(tone*2**(3*t/dur))/SR)*(t/dur)**2
    return x
def revcym(dur=1.2):
    L=N(dur); t=tt(L); return hp(noise(L),4000)*(t/dur)**3*.5*np.clip((dur-t)/.05,0,1)
def impact(size=1.0,sub=1.0):
    L=N(2.2); t=tt(L); f=32+70*np.exp(-t*6)
    s=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*2.2)*sub
    n=lp(noise(L),2500)*np.exp(-t*9)*.6
    return (s+n)*size*.8
def whoosh(dur=.5,up=True,lo=350,hi=5500):
    L=N(dur); t=tt(L); x=sweep_filter(noise(L),lo if up else hi,hi if up else lo,q=1.6,curve=1.4)
    e=np.sin(np.pi*np.clip(t/dur,0,1))**1.6
    return x*e*.75
def tick(f=2300):
    L=N(.05); t=tt(L); return (np.sin(2*np.pi*f*t)*np.exp(-t*110)+.3*hp(noise(L),4000)*np.exp(-t*500))*.35
def blip(f0,f1,dur=.09):
    L=N(dur); t=tt(L); f=f0*(f1/f0)**(t/dur); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*30)*np.minimum(1,t/.002)*.4
def pop(f=600):
    L=N(.18); t=tt(L); fr=f*(1+1.6*(1-np.exp(-t*60)))
    return (np.sin(2*np.pi*np.cumsum(fr)/SR)*np.exp(-t*22)+.2*hp(noise(L),3000)*np.exp(-t*300))*.5
def typing(dur,chars):
    L=N(dur+.05); x=np.zeros(L)
    for i in range(chars):
        p=N(i*dur/chars+rng.uniform(-.008,.008)) if i else 0
        cl=N(.018); t=tt(cl); c=hp(noise(cl),2500+rng.uniform(-500,900))*np.exp(-t*420)*rng.uniform(.5,1)
        e=min(L,p+cl); x[p:e]+=c[:e-p]
    return x*.32
def glitch(dur=.16):
    L=N(dur); t=tt(L); sq=np.sign(np.sin(2*np.pi*rng.choice([180,240,320])*t))
    gate=(np.floor(t*90)%2)
    x=(.5*sq+.5*noise(L))*gate; x=np.round(x*6)/6
    return lp(x,5000)*np.exp(-t*12)*.3
def scanner():
    L=N(.32); t=tt(L); g=((t<.07)|((t>.12)&(t<.19))).astype(float)
    return np.sin(2*np.pi*1950*t)*lp(g,300)*.25
def whir(dur=.9):
    L=N(dur); t=tt(L); x=lp(saw(95,t)+.5*saw(190.5,t),900)*np.sin(np.pi*t/dur)**2
    return x*.18
def chirp(n=7,dur=.35):
    L=N(dur); x=np.zeros(L)
    for i in range(n):
        p=N(i*dur/n); b=blip(rng.uniform(1500,3200),rng.uniform(1500,3200),.03); e=min(L,p+len(b)); x[p:e]+=b[:e-p]*.6
    return x
def notify():
    a=bell(88,1.2,1.2,4); b=bell(95,1.0,1.2,4); out=np.zeros(N(1.4)); out[:len(a)]+=a; s=N(.11); out[s:s+len(b)]+=b[:len(out)-s]; return out*.8
def heartbeat_thump():
    L=N(.35); t=tt(L); f=55+40*np.exp(-t*30); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*9)*.7
# ---------------- tempo map ----------------
class Grid:
    """sections: list of (t0,t1,beats). Each section starts on a downbeat; tempo per section = (t1-t0)/beats."""
    def __init__(s,secs): s.secs=[(a,b,n,(b-a)/n) for a,b,n in secs]
    def t(s,i,beat): a,b,n,bt=s.secs[i]; return a+beat*bt
    def beat(s,i): return s.secs[i][3]
    def report(s): return [(round(a,2),round(b,2),n,round(60/bt,1)) for a,b,n,bt in s.secs]
# ---------------- mixer ----------------
class Mix:
    def __init__(s,dur):
        s.dur=dur; s.n=N(dur)+N(3); s.bus={k:np.zeros((2,s.n)) for k in ('drums','bass','pad','lead','sfx','verb','dly')}; s.kicks=[]; s.ducks=[]
    def add(s,bus,t,x,g=1.0,pan=0.0,verb=0.0,dly=0.0):
        p=N(t) if t>0 else 0; x=np.asarray(x)
        if x.ndim==1: L_,R_=np.cos((pan+1)*np.pi/4),np.sin((pan+1)*np.pi/4); x=np.vstack([x*L_*1.414,x*R_*1.414])
        e=min(s.n,p+x.shape[1]); seg=x[:,:e-p]*g
        s.bus[bus][:,p:e]+=seg
        if verb: s.bus['verb'][:,p:e]+=seg*verb
        if dly: s.bus['dly'][:,p:e]+=seg*dly
    def kick(s,t,g=1,soft=False): s.add('drums',t,kick(soft),g); s.kicks.append((t,g))
    def render(s,delay_time=.375,verb_rt=2.4,sc_depth=.55,fade_out=.8,music_end=None):
        n=s.n; t=np.arange(n)/SR
        sc=np.ones(n)
        for tk,g in s.kicks:
            m=t>=tk; sc[m]=np.minimum(sc[m],1-sc_depth*min(1,g)*np.exp(-(t[m]-tk)/.13))
        for td,dep,ln in s.ducks:
            m=(t>=td-.02); sc[m]=np.minimum(sc[m],1-dep*np.exp(-np.maximum(0,t[m]-td)/ln))
        mus=s.bus['drums']+(s.bus['bass']+s.bus['pad']+s.bus['lead'])*sc
        # delay (ping-pong)
        d=s.bus['dly']; out=np.zeros_like(d); dn=N(delay_time)
        for k in range(1,6):
            ch=(k%2); sh=dn*k
            if sh<n: out[ch,sh:]+=lp(d[(ch+1)%2,:n-sh],4000)*(.42**k)
        mus+=out
        # reverb: stereo exponential-noise IR
        L=N(verb_rt); ti=tt(L); ir=np.vstack([lp(noise(L),5500)*np.exp(-ti*6.9/verb_rt) for _ in (0,1)]); ir/=np.sqrt((ir**2).sum(1,keepdims=True))
        wet=np.vstack([fftconvolve(hp(s.bus['verb'][c],180),ir[c])[:n] for c in (0,1)])*.9
        mix=mus+s.bus['sfx']+wet
        mix=hp(mix,28,2)
        # end: cosine fade on the last fade_out seconds of the video
        e=N(s.dur); f=N(fade_out); mix[:,e-f:e]*=np.cos(np.linspace(0,np.pi/2,f))**2; mix[:,e:]=0
        # gentle glue + soft limiter
        mix=np.tanh(mix*1.2)/1.2
        return mix[:,:e]
