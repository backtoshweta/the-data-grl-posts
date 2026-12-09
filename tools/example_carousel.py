# Example 7-slide carousel built with brand.py (the "5 data terms" post, Dec 8 2026).
# Run from a work folder: python3 -I example_carousel.py  (with brand.py copied beside it)
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from brand import *
import brand
brand.TOTAL = 7
# 1 cover
im=bg(81); d=ImageDraw.Draw(im); pill(d,"THE WORLD OF DATA")
y=230
d.text((72,y),"5 data terms",font=F(SER,110),fill=OFF); y+=120
d.text((72,y),"everyone",font=F(SER,110),fill=OFF); y+=120
d.text((72,y),"uses wrong.",font=F(SERI,130),fill=GOLD); y+=175
d.rectangle([72,y,430,y+8],fill=ORANGE); y+=50
y=para(d,"Even people who work in data. Save this before your next meeting.",F(INM,42),72,y,820,OFF,1.3)
d.rounded_rectangle([72,y+50,300,y+122],radius=36,fill=ORANGE); d.text((108,y+67),"Swipe →",font=F(INB,32),fill=OFF)
chrome(im,1); save(im,"slide1_cover.png")

def term(n,seed,word,says,means,example,fname):
    im=bg(seed); d=ImageDraw.Draw(im)
    d.text((60,40),f"0{n-1}",font=F(SERI,200),fill=GOLD)
    y=para(d,word,F(SER,80),72,270,920,OFF,1.08)
    d.rectangle([72,y+10,400,y+18],fill=ORANGE); y+=50
    card(im,[72,y,1008,y+190]); d=ImageDraw.Draw(im)
    d.text((105,y+28),"WHAT PEOPLE SAY",font=F(INB,24),fill=(200,140,120))
    para(d,says,F(INM,34),105,y+70,860,(225,220,210),1.25); y+=210
    card(im,[72,y,1008,y+230],outline=GOLD+(255,)); d=ImageDraw.Draw(im)
    d.text((105,y+28),"WHAT IT ACTUALLY MEANS",font=F(INB,24),fill=GOLD)
    para(d,means,F(INB,34),105,y+70,860,OFF,1.25); y+=250
    card(im,[72,y,1008,y+170],fill=ORANGE+(255,)); d=ImageDraw.Draw(im)
    d.text((105,y+26),"IN HEALTHCARE",font=F(INB,24),fill=(255,225,190))
    para(d,example,F(INM,32),105,y+66,870,OFF,1.25)
    chrome(im,n); save(im,fname)

term(2,82,"Data lake vs. data warehouse","“We put it in the data lake, so it's ready for reporting.”","A lake stores raw data as-is. A warehouse holds cleaned, structured data built for answering questions.","Raw lab feeds land in the lake. Only modeled, checked tables belong in the warehouse.","slide2_lake.png")
term(3,83,"Real-time","“Our dashboard is real-time.”","Most dashboards refresh every few minutes or hours. Ask: how fresh does this decision need to be?","Bed availability may need minutes. Monthly readmission rates don't.","slide3_realtime.png")
term(4,84,"AI, ML and generative AI","“We're using AI” (for everything).","They're nested: generative AI is a type of machine learning, which is one way to build AI.","A risk score model is ML. A chatbot writing visit summaries is generative AI.","slide4_ai.png")
term(5,85,"Clean data","“The data is clean now.”","Data is only “clean” for a purpose. Quality means fit for the job it's used for.","Fine for a monthly volume report. Not fine for billing a specific patient.","slide5_clean.png")
term(6,86,"Correlation vs. causation","“Patients who use the app have fewer readmissions, so the app works.”","Two things moving together doesn't prove one caused the other.","App users may already be healthier or more engaged. Test it before you claim it.","slide6_causation.png")

# 7 cta
im=bg(87); d=ImageDraw.Draw(im); pill(d,"YOUR TURN")
y=headline(d,"Which one do you hear most at work?",190,size=86)
y+=40
for t in ["1.  Lake vs. warehouse","2.  Real-time","3.  AI vs. ML","4.  Clean data","5.  Correlation"]:
    card(im,[72,y,1008,y+86],outline=GOLD+(255,)); d=ImageDraw.Draw(im); d.text((110,y+43),t,font=F(INB,36),fill=OFF,anchor="lm"); y+=100
card(im,[72,y+10,1008,y+100],fill=ORANGE+(255,)); d=ImageDraw.Draw(im)
d.text((110,y+55),"Comment the number below",font=F(INB,38),fill=OFF,anchor="lm")
chrome(im,7); save(im,"slide7_cta.png")
print("done")
