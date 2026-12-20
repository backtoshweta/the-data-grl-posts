import sys, math
from anim import *
from PIL import Image, ImageDraw
DUR=39.0
# background: warm off-white, faint dot grid, soft teal corner glow
bg=Image.new("RGBA",(W,H),OFF+(255,)); g=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(g)
d.ellipse([700,-300,1500,500],fill=(15,76,92,40)); d.ellipse([-400,1500,400,2300],fill=(198,93,33,35))
bg.alpha_composite(g.filter(ImageFilter.GaussianBlur(160)))
d=ImageDraw.Draw(bg)
for x in range(30,W,48):
    for y in range(30,H,48): d.ellipse([x-2,y-2,x+2,y+2],fill=(15,76,92,22))
d.text((72,1640),"@the_data_grl",font=F(INB,32),fill=TEAL)
d.text((W-72-d.textlength("Healthcare Data, Decoded",font=F(INM,28)),1645),"Healthcare Data, Decoded",font=F(INM,28),fill=(90,110,115))
els=[]
OFS=110
def T(t,font,col,x,y,t0,t1,mw=940,dy=60,dx=0,align="left",lh=1.15):
    im=text(t,font,col,mw,lh,align); 
    if align=="center": x=(W-im.width)//2
    els.append(El(im,x,y+OFS,t0,t1,dx,dy)); return im
def pill(label,x,y,t0,t1,fill=ORANGE,col=OFF,size=30):
    f=F(INB,size); w=int(ImageDraw.Draw(Image.new("L",(1,1))).textlength(label,font=f))+56
    im,pad=box(w,size+30,fill+(255,),r=(size+30)//2,shadow=False); ImageDraw.Draw(im).text((28,13),label,font=f,fill=col)
    els.append(El(im,x,y+OFS,t0,t1,dy=30))
def card(x,y,w,h,t0,t1,fill=(255,255,255,255),outline=None,content=None,dy=70):
    im,pad=box(w,h,fill,outline=outline)
    if content: content(ImageDraw.Draw(im),pad)
    els.append(El(im,x-pad,y-pad+OFS,t0,t1,dy=dy))
# S1 hook (moves from frame 1)
pill("HEALTHCARE DATA, DECODED  #1",72,300,0,3.2)
T("Your hospital",F(SER,104),INK,72,470,0.0,3.2)
T("and your health app",F(SER,104),INK,72,590,0.2,3.2)
T("speak different",F(SER,104),INK,72,740,0.45,3.2)
T("languages.",F(SERI,132),ORANGE,72,860,0.7,3.2)
def bar(fr,t):
    dd=ImageDraw.Draw(fr)
    # progress bar
    dd.rectangle([0,0,int(W*t/DUR),12],fill=ORANGE)
    if 1.0<=t<=3.2:
        k=ease((t-1.0)/0.5); a=min(1,(3.2-t)/0.3); dd.rectangle([72,1030+OFS,72+int(420*k),1040+OFS],fill=TEAL+(int(255*a),))
    # S2 red X and broken link
    if 5.0<=t<=8.0:
        a=int(255*min(1,(t-5.0)/0.3)*min(1,(8.0-t)/0.3))
        for i in range(8):
            xx=520+i*6; dd.line([(500+i*10,840+OFS),(505+i*10,840+OFS)],fill=TEAL+(a,),width=6)
        r=42; cx,cy=540,840+OFS; dd.ellipse([cx-r,cy-r,cx+r,cy+r],fill=RED+(a,)); dd.line([(cx-16,cy-16),(cx+16,cy+16)],fill=OFF+(a,),width=9); dd.line([(cx-16,cy+16),(cx+16,cy-16)],fill=OFF+(a,),width=9)
    # S5 moving packets
    if 20.6<=t<=25.0:
        a=int(255*min(1,(25.0-t)/0.3))
        dd.line([(540,790+OFS),(540,1000+OFS)],fill=TEAL+(a,),width=6)
        for k in range(3):
            p=((t-20.6)*0.9+k/3)%1; yy=790+OFS+p*210; dd.ellipse([528,yy-12,552,yy+12],fill=ORANGE+(a,))
fr_extra=bar
# S2 problem
def ehr(dd,p):
    dd.text((p+30,p+28),"Hospital EHR",font=F(INB,36),fill=TEAL)
    for i,l in enumerate(["PID|1||8473^^^MRN","OBX|5.4|mmol/L|H","DG1|E11.9|20261203"]): dd.text((p+30,p+110+i*62),l,font=F(MONO,28),fill=INK)
def app(dd,p):
    dd.text((p+30,p+28),"Your health app",font=F(INB,36),fill=TEAL)
    dd.text((p+120,p+140),"???",font=F(SER,110),fill=(170,180,182))
card(72,640,400,400,3.3,8.0,content=ehr)
card(608,640,400,400,3.6,8.0,content=app)
T("Every system can store the same patient its own way.",F(INM,44),INK,72,1180,4.2,8.0,mw=930)
# S3 meet FHIR
T("Meet FHIR.",F(SER,150),TEAL,72,420,8.1,13.0)
T("Say it like “fire.”",F(INM,44),(90,110,115),72,600,8.5,13.0)
card(72,720,936,300,9.0,13.0,fill=TEAL+(255,),content=lambda dd,p:(dd.text((p+40,p+40),"Fast Healthcare",font=F(INB,52),fill=OFF),dd.text((p+40,p+110),"Interoperability Resources",font=F(INB,52),fill=OFF),dd.text((p+40,p+200),"A standard from HL7, built on web tech.",font=F(INM,36),fill=GOLD)))
T("One shared format, so systems can understand each other.",F(INM,42),INK,72,1110,10.2,13.0,mw=930)
# S4 resources
T("It breaks health data into “resources.”",F(SER,76),INK,72,330,13.1,19.5,mw=930)
res=[("Patient",'"name": "…"'),("Observation",'"code": "glucose"'),("MedicationRequest",'"status": "active"'),("Encounter",'"class": "ER"')]
for i,(n,s) in enumerate(res):
    x=72+(i%2)*478; y=600+(i//2)*300
    card(x,y,458,260,13.6+i*0.45,19.5,fill=(255,255,255,255),outline=TEAL+(255,),content=lambda dd,p,n=n,s=s:(dd.text((p+30,p+40),n,font=F(INB,38 if len(n)<14 else 32),fill=TEAL),dd.text((p+30,p+140),s,font=F(MONO,26),fill=ORANGE)))
T("157 resource types in today's spec.",F(INB,44),ORANGE,72,1250,16.2,19.5)
T("Source: HL7 FHIR specification",F(INM,26),(110,125,128),72,1340,16.2,19.5)
# S5 web
T("And it travels like the web.",F(SER,84),INK,72,380,19.6,25.0,mw=930)
card(200,620,680,130,20.0,25.0,fill=INK+(255,),content=lambda dd,p:dd.text((p+40,p+40),"GET /Patient/123",font=F(MONO,46),fill=GOLD))
card(140,1010,800,260,20.8,25.0,fill=(255,255,255,255),outline=TEAL+(255,),content=lambda dd,p:[dd.text((p+40,p+30+i*56),l,font=F(MONO,32),fill=INK) for i,l in enumerate(['{ "resourceType": "Patient",','  "id": "123",','  "name": [ … ] }'])])
T("Same kind of request across certified EHRs.",F(INM,40),INK,72,1350,21.6,25.0,mw=930)
# S6 why it matters
T("Why you should care",F(SER,84),INK,72,380,25.1,30.5)
card(72,560,936,280,25.5,30.5,fill=TEAL+(255,),content=lambda dd,p:(dd.text((p+40,p+36),"21st Century Cures Act",font=F(INB,44),fill=GOLD),[dd.text((p+40,p+110+i*54),l,font=F(INM,36),fill=OFF) for i,l in enumerate(["Certified EHRs must offer FHIR APIs,","so apps can reach your record."])]))
card(72,900,936,280,26.4,30.5,fill=(255,255,255,255),outline=ORANGE+(255,),content=lambda dd,p:(dd.text((p+40,p+30),"2 in 3",font=F(SER,110),fill=ORANGE),dd.text((p+380,p+60),"US hospitals used a FHIR",font=F(INM,34),fill=INK),dd.text((p+380,p+110),"API for patient apps",font=F(INM,34),fill=INK),dd.text((p+380,p+160),"(2022)",font=F(INM,34),fill=INK)))
T("Sources: ONC Cures Act Final Rule; ONC/ASTP hospital API data",F(INM,26),(110,125,128),72,1250,26.4,30.5,mw=940)
# S7 my take
pill("MY TAKE",72,380,30.6,35.6,fill=TEAL)
T("FHIR moves the data.",F(SER,96),INK,72,500,30.8,35.6,mw=940)
T("It doesn't make it mean the same thing.",F(SERI,84),ORANGE,72,620,31.3,35.6,mw=940)
T("Codes, units and duplicate patients still need mapping. That's where data engineers earn their keep.",F(INM,44),INK,72,900,32.2,35.6,mw=930,lh=1.3)
# S8 CTA
T("Healthcare Data, Decoded",F(SER,84),TEAL,72,460,35.7,DUR)
T("Next up: what's inside an HL7 v2 message?",F(INM,44),INK,72,580,36.0,DUR,mw=930)
card(72,780,936,130,36.3,DUR,fill=ORANGE+(255,),content=lambda dd,p:dd.text((p+40,p+38),"Follow so you don't miss #2",font=F(INB,46),fill=OFF))
T("Save this for your next interoperability meeting.",F(INM,40),INK,72,990,36.6,DUR,mw=930)
if len(sys.argv)>1 and sys.argv[1]=="stills":
    for t in [0.15,1.5,6.0,11.5,17.5,23.0,29.0,34.5,38.0]:
        still(t,bg,els,fr_extra).save(f"st_{t:04.1f}.png")
else:
    render("v.mp4",DUR,bg,els,fr_extra)
print("ok")
