"""One score per Reel. Times come from the reel's own animation timeline (reels/*.js)."""
from engine import *

def bar_chords(G,i,chords):
    """chords: list of (beats, notes, bassroot). returns [(t0,dur,notes,root)]"""
    out=[];b=0
    for nb,notes,root in chords:
        out.append((G.t(i,b),nb*G.beat(i),notes,root,b,nb)); b+=nb
    return out

# ======================= 1. SQL JOIN — "sophisticated minimal beats" ======================
def join():
    D=27; M=Mix(D)
    Am9=[57,60,64,67,71];F9=[53,57,60,64,67];G6=[55,59,62,64];Dm9=[50,53,57,60,64];E7s=[52,57,59,62]
    G=Grid([(0,3.5,7),(3.5,9.1,11),(9.1,15.1,12),(15.1,20.1,10),(20.1,24.2,8),(24.2,26.2,4)])
    cue=[]
    # --- S0 hook: impact on frame 1, filtered pad, building hats, riser into the INNER JOIN title
    M.add('drums',0,impact(.9,.8),.7,verb=.25); M.kick(0,1); cue.append((0,'impact + kick: hook lands on frame 1'))
    M.add('pad',0,pad(Am9,3.5,cut=900,a=.3,r=.4),.6)
    for b in range(1,7):
        for s in (0,.25,.5,.75): M.add('drums',G.t(0,b+s),hat(),(.14+.05*b)*(1 if s in (0,.5) else .55),pan=.3)
        M.add('bass',G.t(0,b+.5),bass(45,.2,cut=380),.35+.04*b)
    M.add('drums',G.t(0,3),rim(),.5,verb=.2); cue.append((1.5,'rim accent with line 2'))
    for b in (4,5,6): M.kick(G.t(0,b),.55+.1*(b-4),soft=True)
    M.add('sfx',3.5-1.3,riser(1.3,300,6000),.32); M.add('drums',3.5-1.0,revcym(1.0),.5)
    # --- S1 INNER JOIN: groove in
    i=1; cue.append((3.5,'downbeat: groove starts with INNER JOIN title'))
    M.add('lead',G.t(i,0),stab(Am9,.3),.55,verb=.25,dly=.25); M.add('drums',G.t(i,0),crash(1.2),.4)
    for t0,dur,notes,root,b0,nb in bar_chords(G,i,[(4,Am9,45),(4,F9,41),(3,G6,43)]):
        M.add('pad',t0,pad(notes,dur,cut=1300,a=.05,r=.3),.32)
        for b in range(nb):
            M.add('bass',G.t(i,b0+b+.5),bass(root,G.beat(i)*.45,cut=420),.62)
    for b in range(11):
        M.kick(G.t(i,b),.95); M.add('drums',G.t(i,b+.5),hat(),.42,pan=.25)
        for s in (.25,.75): M.add('drums',G.t(i,b+s),shaker(),.35,pan=-.3)
    M.add('sfx',9.1-1.0,riser(1.0,500,7000),.22)
    # --- S2 LEFT JOIN: full groove
    i=2; cue.append((9.1,'downbeat: full groove (clap, arp) with LEFT JOIN title'))
    M.add('drums',G.t(i,0),crash(1.6),.5); M.add('lead',G.t(i,0),stab(F9,.3),.5,verb=.25)
    arp=[0,2,1,3,2,4,3,1]
    for t0,dur,notes,root,b0,nb in bar_chords(G,i,[(4,F9,41),(4,G6,43),(4,Am9,45)]):
        M.add('pad',t0,pad(notes,dur,cut=1700,a=.05,r=.3),.3)
        for b in range(nb):
            M.add('bass',G.t(i,b0+b+.5),bass(root,G.beat(i)*.45,cut=480),.62)
            for s in (0,.5):
                k=int((b0+b)*2+s*2)%8; m=notes[arp[k]%len(notes)]+12
                M.add('lead',G.t(i,b0+b+s),pluck(m,.35,2600,9),.32,pan=(-.35 if k%2 else .35),dly=.32)
    for b in range(12):
        M.kick(G.t(i,b),1)
        if b%2: M.add('drums',G.t(i,b),clap(),.55,verb=.15)
        for s in (.25,.5,.75): M.add('drums',G.t(i,b+s),hat(s==.5),.32 if s==.5 else .2,pan=.25)
    M.add('lead',G.t(i,5),stab(Am9,.25),.45,verb=.3); cue.append((11.6,'stab on "= 5 rows" (beat 5 lands exactly)'))
    for k in range(8): M.add('drums',G.t(i,10+k*.25),snare(),.18+.05*k)
    M.add('sfx',15.1-1.0,riser(1.0,400,7000),.25); M.add('drums',15.1-.9,revcym(.9),.45)
    # --- S3 FAN-OUT: tension, then a one-beat drop-out before the take
    i=3; cue.append((15.1,'downbeat: tension section (Dm9 -> E7sus, 16th bass)'))
    M.add('drums',G.t(i,0),crash(1.5),.45); M.add('lead',G.t(i,0),stab(Dm9,.3),.5,verb=.3)
    for t0,dur,notes,root,b0,nb in bar_chords(G,i,[(4,Dm9,50),(6,E7s,40)]):
        M.add('pad',t0,pad(notes,dur,cut=2200,a=.05,r=.3),.3)
        for b in range(nb):
            if b0+b>=8: continue
            for s in (0,.25,.5,.75): M.add('bass',G.t(i,b0+b+s),bass(root,G.beat(i)*.22,cut=520),.5 if s else .62)
    for b in range(8):
        M.kick(G.t(i,b),1)
        if b%2: M.add('drums',G.t(i,b),clap(),.55,verb=.15)
        for s in (.25,.5,.75): M.add('drums',G.t(i,b+s),hat(),.22,pan=.25)
    for k in range(16): M.add('drums',G.t(i,8+k*.125),snare(),.08+.03*k)   # 2-beat roll into the take
    M.add('sfx',20.1-1.1,riser(1.1,300,8000,tone=180),.3); M.add('drums',20.1-1.0,revcym(1.0),.55)
    # --- S4 MY TAKE: breakdown, no drums, so the words carry it
    i=4; cue.append((20.1,'big impact, drums out: MY TAKE breakdown'))
    M.add('drums',G.t(i,0),impact(1.1,1),.75,verb=.35); M.ducks.append((20.1,.35,.4))
    for t0,dur,notes,root,b0,nb in bar_chords(G,i,[(4,F9,41),(4,Am9,45)]):
        M.add('pad',t0,pad(notes,dur,cut=2600,a=.4,r=.6),.42,verb=.25)
        M.add('bass',t0,bass(root,dur,cut=260,pluck=False),.45)
    M.add('lead',G.t(i,3),bell(76,2.2),.45,verb=.45,dly=.3); M.add('lead',G.t(i,3),bell(69,2.2),.3,verb=.4)
    cue.append((21.64,'bell on "It\'s a wrong number." (beat 3)'))
    M.add('sfx',24.2-.8,riser(.8,600,6000),.2)
    # --- S5 outro: groove back for one bar, then a final hit that rings out
    i=5; cue.append((24.2,'downbeat: groove returns for CTA')); cue.append((26.2,'final hit, rings out to 27.0'))
    M.add('lead',G.t(i,0),stab(Am9,.3),.5,verb=.3)
    for b in range(4):
        M.kick(G.t(i,b),.9); M.add('drums',G.t(i,b+.5),hat(),.35,pan=.25)
        M.add('bass',G.t(i,b+.5),bass(45,.22,cut=420),.55)
    M.add('pad',24.2,pad(Am9,2.0,cut=1700,a=.05,r=.2),.3)
    M.add('lead',26.2,stab(Am9,.5,cut=2400),.6,verb=.5); M.add('drums',26.2,impact(.5,.6),.45,verb=.3)
    M.add('lead',26.2,bell(81,1.5),.35,verb=.5); M.add('drums',26.2,crash(1.4),.35)
    M.add('pad',26.2,pad(Am9,.8,cut=2200,a=.02,r=.5),.4,verb=.4)
    # --- SFX tied to exact visual moments
    sfx=[(0.12,'whoosh',dict(dur=.9,up=False,lo=300,hi=4000),.3,'cubes fly in'),
         (3.5,'whoosh',dict(dur=.45),.3,'INNER JOIN wipe'),
         (4.2,'blip',dict(f0=500,f1=1400,dur=.25),.3,'beam 1'),(4.5,'blip',dict(f0=600,f1=1700,dur=.25),.3,'beam 2'),(4.8,'blip',dict(f0=700,f1=2000,dur=.25),.3,'beam 3'),
         (6.2,'pop',dict(f=520),.6,'= 3 rows'),
         (9.1,'whoosh',dict(dur=.45),.3,'LEFT JOIN wipe'),
         (10.2,'glitch',{},.55,'NULL ghost 1'),(10.55,'glitch',{},.45,'NULL ghost 2'),
         (11.6,'pop',dict(f=700),.6,'= 5 rows'),
         (15.1,'whoosh',dict(dur=.45),.3,'FAN-OUT wipe'),
         (15.6,'blip',dict(f0=900,f1=1900,dur=.35),.35,'patient duplicates'),
         (17.0,'typing',dict(dur=1.4,chars=26),.6,'COUNT(DISTINCT ...) types'),
         (20.05,'whoosh',dict(dur=1.0,up=False,lo=200,hi=3000),.35,'cubes recede'),
         (24.2,'whoosh',dict(dur=.5),.22,'CTA')]
    return M,G,cue,sfx

# ======================= 2. AI next word — "futuristic electronic" ======================
def nextword():
    D=25; M=Mix(D)
    Dm9=[50,53,57,60,64];Bb7=[58,62,65,69];Gm9=[55,58,62,65,69];A7s=[57,62,64,67];F7=[53,57,60,64]
    G=Grid([(0,3.3,1),(3.3,8.5,7),(8.5,10.6,3),(10.6,13.4,4),(13.4,17.7,6),(17.7,21.7,6),(21.7,23.8,3)])
    cue=[]
    # --- S0 hook: boom on frame 1, sub swell + shimmer riser while the particles converge (0-2.6 s)
    M.add('drums',0,impact(.8,1),.6,verb=.35); cue.append((0,'deep boom on frame 1'))
    M.add('pad',0,pad([38,50,57,64],3.3,cut=900,a=.6,r=.3),.6)
    M.add('sfx',0.1,riser(2.5,1800,9000,tone=440),.18); cue.append((2.6,'shimmer riser peaks as particles lock into the core'))
    M.add('lead',1.6,bell(86,2.0),.3,verb=.5,dly=.3); cue.append((1.6,'bell on "It guesses the next word."'))
    for k in range(9): M.add('lead',.8+k*.28,lead_arp([62,69,74,69][k%4],.2,1500+200*k),.12+.02*k,pan=(.4 if k%2 else -.4),dly=.3)
    M.add('drums',3.3-1.1,revcym(1.1),.45)
    # --- S1 sentence + candidate words: arp + half-time pulse
    i=1; cue.append((3.3,'downbeat: arp and half-time kick start as the sentence types'))
    seq=[0,2,4,3,1,3,2,4]
    for t0,dur,notes,root,b0,nb in bar_chords(G,i,[(4,Dm9,38),(3,Bb7,46)]):
        M.add('pad',t0,pad(notes,dur,cut=1400,a=.1,r=.3),.32)
        M.add('bass',t0,bass(root,dur,cut=240,pluck=False),.5)
        for b in range(nb):
            for s in range(4):
                m=notes[seq[(b*4+s)%8]%len(notes)]+12
                M.add('lead',G.t(i,b0+b+s/4),lead_arp(m,.22,2200),.26,pan=(.4 if s%2 else -.4),dly=.3)
    for b in range(7):
        if b%4==0: M.kick(G.t(i,b),.8)
        if b%4==2: M.add('drums',G.t(i,b),clap(),.35,verb=.3)
        M.add('drums',G.t(i,b+.5),hat(),.2,pan=.3)
    # --- S2 build under the probability bars
    i=2; cue.append((8.5,'build: snare roll + riser under the bars'))
    M.add('pad',8.5,pad(Gm9,2.1,cut=2600,a=.6,r=.1),.36)
    for b,div in ((0,2),(1,4),(2,8)):
        for k in range(div): M.add('drums',G.t(i,b+k/div),snare(),.12+.1*b+.02*k)
    for b in range(3):
        for s in range(4):
            m=Gm9[seq[(b*4+s)%8]%5]+12+ (5 if b==2 else 0)
            M.add('lead',G.t(i,b+s/4),lead_arp(m,.2,3000+1500*b),.26,pan=(.4 if s%2 else -.4),dly=.25)
    M.add('sfx',8.5,riser(2.1,300,8000,tone=220),.32); M.add('drums',10.6-1.2,revcym(1.2),.55)
    # --- S3 DROP when "hospital" wins and flies into the sentence
    i=3; cue.append((10.6,'DROP: impact + full beat as the winning word flies'))
    M.add('drums',10.6,impact(1.1,1.1),.75,verb=.35); M.add('drums',10.6,crash(1.8),.5); M.ducks.append((10.6,.3,.35))
    M.add('lead',10.6,stab(Dm9,.4),.55,verb=.3)
    for t0,dur,notes,root,b0,nb in bar_chords(G,i,[(2,Dm9,38),(2,A7s,45)]):
        M.add('pad',t0,pad(notes,dur,cut=2400,a=.02,r=.2),.32)
        for b in range(nb):
            for s in (0,.5): M.add('bass',G.t(i,b0+b+s+.0),bass(root+12,G.beat(i)*.45,cut=600),.55)
            for s in range(4):
                m=notes[seq[(b*4+s)%8]%len(notes)]+24
                M.add('lead',G.t(i,b0+b+s/4),lead_arp(m,.18,4200),.22,pan=(.45 if s%2 else -.45),dly=.25)
    for b in range(4):
        M.kick(G.t(i,b),1); 
        if b%2: M.add('drums',G.t(i,b),clap(),.55,verb=.2)
        for s in (.25,.5,.75): M.add('drums',G.t(i,b+s),hat(s==.5),.3 if s==.5 else .18,pan=.25)
    # --- S4 "again and again": the beat IS the core pulse (13.4, 14.1, 14.8, 15.5, 16.2)
    i=4; cue.append((13.4,'every beat = one core pulse = one new word'))
    for t0,dur,notes,root,b0,nb in bar_chords(G,i,[(2,Bb7,46),(2,F7,41),(2,A7s,45)]):
        M.add('pad',t0,pad(notes,dur,cut=2000,a=.02,r=.2),.3)
        for b in range(nb):
            for s in (0,.5): M.add('bass',G.t(i,b0+b+s),bass(root+12,G.beat(i)*.45,cut=550),.52)
            for s in range(4):
                m=notes[seq[(b*4+s)%8]%len(notes)]+12
                M.add('lead',G.t(i,b0+b+s/4),lead_arp(m,.2,3000),.22,pan=(.4 if s%2 else -.4),dly=.28)
    for b in range(6):
        M.kick(G.t(i,b),1)
        if b%2: M.add('drums',G.t(i,b),clap(),.5,verb=.2)
        for s in (.25,.5,.75): M.add('drums',G.t(i,b+s),hat(),.18,pan=.25)
    for k in range(5): M.add('sfx',G.t(i,k),heartbeat_thump(),.45)
    M.add('drums',17.7-.8,revcym(.8),.4)
    # --- S5 MY TAKE: drums out, space
    i=5; cue.append((17.7,'drums out: MY TAKE, filtered pad'))
    M.add('drums',17.7,impact(.6,.8),.5,verb=.4)
    for t0,dur,notes,root,b0,nb in bar_chords(G,i,[(3,Dm9,38),(3,Bb7,46)]):
        M.add('pad',t0,pad(notes,dur,cut=1100,a=.5,r=.5),.42,verb=.25); M.add('bass',t0,bass(root,dur,cut=220,pluck=False),.4)
    M.add('lead',G.t(i,0),bell(74,2.0),.3,verb=.5,dly=.35); M.add('lead',G.t(i,2),bell(77,2.0),.25,verb=.5,dly=.35)
    cue.append((19.03,'bell on "So it can sound sure..." (beat 2)'))
    M.add('sfx',21.7-1.0,riser(1.0,500,6000),.22)
    # --- S6 outro: one bar of beat, then a final chord that rings out
    i=6; cue.append((21.7,'downbeat: outro "AI, without the hype."')); cue.append((23.8,'final hit, rings to 25.0'))
    M.add('lead',21.7,stab(Dm9,.3),.5,verb=.3)
    for b in range(3):
        M.kick(G.t(i,b),.85); M.add('drums',G.t(i,b+.5),hat(),.25,pan=.25)
        for s in range(4): M.add('lead',G.t(i,b+s/4),lead_arp(Dm9[seq[(b*4+s)%8]%5]+12,.2,2600),.2,pan=(.4 if s%2 else -.4),dly=.3)
    M.add('pad',21.7,pad(Dm9,2.1,cut=1800,a=.05,r=.1),.3)
    M.add('lead',23.8,stab([50,57,62,64,69],.6,2400),.55,verb=.55); M.add('drums',23.8,impact(.55,.7),.45,verb=.35)
    M.add('lead',23.8,bell(86,1.2),.3,verb=.5); M.add('pad',23.8,pad([50,57,62,64,69],.7,cut=2000,a=.02,r=.5),.42,verb=.4)
    sfx=[(0.15,'tick',dict(f=2600),.35,'hook text'),
         (3.3,'typing',dict(dur=1.6,chars=35),.55,'sentence types'),
         (4.6,'tick',dict(f=2200),.3,'"Every possible next word..."'),
         (4.9,'blip',dict(f0=700,f1=1100),.4,'chip: hospital'),(5.25,'blip',dict(f0=800,f1=1250),.4,'chip: ICU'),
         (5.6,'blip',dict(f0=900,f1=1400),.4,'chip: clinic'),(5.95,'blip',dict(f0=1000,f1=1600),.4,'chip: moon'),
         (8.5,'whoosh',dict(dur=.45),.28,'bars panel'),
         (9.0,'blip',dict(f0=300,f1=1800,dur=1.0),.22,'bars fill'),
         (10.2,'blip',dict(f0=900,f1=350,dur=.3),.3,'losers dim'),
         (10.6,'whoosh',dict(dur=.9,lo=400,hi=7000),.35,'winner flies'),
         (11.5,'pop',dict(f=880),.55,'"hospital" locks into the slot'),
         (13.1,'typing',dict(dur=2.6,chars=28),.5,'sentence continues'),
         (17.65,'whoosh',dict(dur=.8,up=False,lo=200,hi=3500),.3,'particles fade'),
         (21.7,'whoosh',dict(dur=.5),.22,'outro')]
    return M,G,cue,sfx

# ======================= 3. Lab result journey — "subtle atmospheric" ======================
def lab():
    D=29; M=Mix(D)
    C9=[48,52,55,59,62];Am9=[45,48,52,55,59];F9=[41,45,48,52,55];G6=[43,47,50,52,55];Em7=[40,43,47,50,55];F11=[41,45,48,52,59]
    Dm9=[50,53,57,60,64];Gs=[43,48,50,55];C69=[48,52,55,57,62]
    ST=[3.4,6.4,9.4,12.4,15.4,18.4]
    G=Grid([(0,3.4,1)]+[(s,s+3,4) for s in ST[:5]]+[(18.4,21.5,4),(21.5,25.7,6),(25.7,28.9,4)])
    cue=[]
    # --- S0 hook: soft felt boom, warm swell, riser into stop 01
    M.add('drums',0,impact(.4,.5),.5,verb=.4); cue.append((0,'soft felt boom on frame 1, warm swell'))
    M.add('pad',0,pad(C9,3.4,cut=900,a=1.6,r=.3),.45,verb=.2)
    M.add('lead',.15,marimba(72),.45,verb=.35,dly=.2); M.add('lead',1.7,marimba(79),.4,verb=.35,dly=.2); M.add('lead',1.7,marimba(76),.3,verb=.3)
    cue.append((1.7,'marimba answer on "Here\'s the trip it takes."'))
    M.add('sfx',3.4-1.4,riser(1.4,400,4500),.2); M.add('drums',3.4-.8,revcym(.8),.3)
    # --- S1-S6 stations: each is exactly one bar at 80 BPM, so every STOP lands on a downbeat
    chords=[(C9,48),(Am9,45),(F9,41),(G6,43),(Em7,40),(F11,41)]
    chime=[84,86,88,91,93,96]
    pat=[0,2,4,3,1,3,2,4]
    for k in range(6):
        i=k+1; notes,root=chords[k]; t0=G.t(i,0); dur=G.t(i,4)-t0
        cue.append((t0,f'downbeat: STOP 0{k+1}'))
        M.add('pad',t0,pad(notes,dur,cut=1600,a=.08,r=.35),.32,verb=.15)
        M.add('bass',t0,bass(root+12 if root<43 else root,dur,cut=300,pluck=False),.42)
        M.kick(t0,.55,soft=True); M.kick(G.t(i,2),.45,soft=True)
        for b in range(4):
            for s in (0,.5):
                m=notes[pat[int(b*2+s*2)%8]%len(notes)]+24
                M.add('lead',G.t(i,b+s),marimba(m,.6),.28,pan=(.35 if (b*2+s*2)%2 else -.35),verb=.15,dly=.15)
                if k>=1: M.add('drums',G.t(i,b+s+.25),shaker(),.4,pan=-.25)
        if k>=2: M.add('drums',G.t(i,3),rim(),.3,verb=.2)
        if k<5: M.add('lead',G.t(i,1.5),bell(chime[k],1.8,1.6,2.6),.32,verb=.45,pan=.15)
        if k<5: cue.append((G.t(i,1.5),f'chime (note rises each stop) as the dot reaches station {k+1}'))
        else: cue.append((19.52,'notification ding as the result lands on the phone'))
    # --- S7 MY TAKE: camera pulls wide; drums out
    i=7; cue.append((21.5,'drums out: wide shot + MY TAKE')); M.add('drums',21.5,impact(.35,.5),.4,verb=.4)
    for t0,dur,notes,root,b0,nb in bar_chords(G,i,[(3,Dm9,38),(3,Gs,43)]):
        M.add('pad',t0,pad(notes,dur,cut=2000,a=.5,r=.6),.42,verb=.3); M.add('bass',t0,bass(root+12,dur,cut=220,pluck=False),.32)
    M.add('lead',23.1,marimba(81),.35,verb=.4,dly=.3); M.add('lead',23.1,marimba(76),.25,verb=.4)
    M.add('sfx',25.7-1.0,riser(1.0,500,4000),.16)
    # --- S8 outro: home chord + signature rising arpeggio, long natural ring-out
    cue.append((25.7,'home chord + rising arpeggio for "Healthcare Data, Decoded"; rings out to 29.0'))
    M.add('drums',25.7,impact(.35,.5),.45,verb=.4)
    M.add('pad',25.7,pad(C69,2.4,cut=2200,a=.05,r=1.2),.45,verb=.35)
    M.add('bass',25.7,bass(36,2.6,cut=260,pluck=False),.4)
    for j,m in enumerate([72,76,79,83,86]): M.add('lead',25.7+j*G.beat(8)/2,marimba(m,1.0),.32,pan=-.3+.15*j,verb=.35,dly=.2)
    M.add('lead',25.7+5*G.beat(8)/2,bell(96,2.2,1.4,2.0),.28,verb=.55)
    sfx=[(3.4,'whoosh',dict(dur=.45),.2,'stop 01 title'),(4.5,'scanner',{},.5,'barcode scan'),
         (6.4,'whoosh',dict(dur=.45),.2,'stop 02'),(7.45,'whir',dict(dur=.9),.6,'analyzer runs'),
         (9.4,'whoosh',dict(dur=.45),.2,'stop 03'),(10.5,'chirp',{},.45,'LIS checks'),
         (12.4,'whoosh',dict(dur=.45),.2,'stop 04'),(13.2,'typing',dict(dur=.9,chars=22),.45,'LOINC code types'),
         (15.4,'whoosh',dict(dur=.45),.2,'stop 05'),(16.2,'typing',dict(dur=1.3,chars=44),.42,'HL7 line types'),
         (18.4,'whoosh',dict(dur=.45),.2,'stop 06'),(19.52,'notify',{},.55,'result lands on the phone'),
         (21.2,'whoosh',dict(dur=2.3,lo=200,hi=2500),.28,'camera pulls wide')]
    return M,G,cue,sfx

SCORES={'join':(join,'Minimal tech-house, 117-120 BPM, A minor (sophisticated, rhythmic)'),
        'nextword':(nextword,'Futuristic electronic: arps, half-time build, drop, 81-90 BPM, D minor'),
        'lab':(lab,'Warm atmospheric: marimba, felt kick, bells, 80 BPM, C major')}
SFXFN={'whoosh':whoosh,'blip':blip,'pop':pop,'glitch':glitch,'typing':typing,'tick':tick,'scanner':scanner,'whir':whir,'chirp':chirp,'notify':notify}
