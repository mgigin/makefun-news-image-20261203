#!/usr/bin/env python3
"""News Image 3 Dec 2026 slot2 v3: winner layout, clean map/fonts/scenes. Supersampled 2x."""
from PIL import Image, ImageDraw, ImageFont
import math, os

S = 2                      # supersample factor, final 1024x1024
W = H = 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

NAVY=(18,40,75); NAVY2=(27,58,102); CREAM=(246,238,219); PAPER=(255,252,244)
INK=(23,32,48); MUTED=(92,96,104); GOLD=(201,151,0); RED=(179,49,42)
GREEN=(34,122,62); AMBER=(176,106,0); PURPLE=(104,64,160); LINE=(205,192,165)

SERIF_B="/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_I="/usr/share/fonts/truetype/liberation/LiberationSerif-BoldItalic.ttf"
SANS_B="/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS="/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"

img = Image.new("RGB",(W*S,H*S),CREAM)
d = ImageDraw.Draw(img,"RGBA")
def F(p,size): return ImageFont.truetype(p,int(round(size*S)))
def X(v): return v*S
def _w(kw):
    if "width" in kw: kw["width"]=max(1,int(round(kw["width"]*S)))
    return kw
def rect(box,**kw): d.rectangle([X(box[0]),X(box[1]),X(box[2]),X(box[3])],**_w(kw))
def rrect(box,r,**kw): d.rounded_rectangle([X(box[0]),X(box[1]),X(box[2]),X(box[3])],X(r),**_w(kw))
def line(pts,**kw):
    if "width" in kw: kw["width"]=max(1,int(round(kw["width"]*S)))
    d.line([(X(a),X(b)) for a,b in pts],**kw)
def ell(box,**kw):
    if "width" in kw: kw["width"]=max(1,int(round(kw["width"]*S)))
    d.ellipse([X(box[0]),X(box[1]),X(box[2]),X(box[3])],**kw)
def poly(pts,**kw): d.polygon([(X(a),X(b)) for a,b in pts],**kw)
def arc(box,a0,a1,**kw):
    if "width" in kw: kw["width"]=max(1,int(round(kw["width"]*S)))
    d.arc([X(box[0]),X(box[1]),X(box[2]),X(box[3])],a0,a1,**kw)
def text(x,y,s,font,fill): d.text((X(x),X(y)),s,font=font,fill=fill)
def tw(s,font): return d.textlength(s,font=font)/S

def tracked(cx,y,s,font,fill,tracking=1.2):
    total=sum(tw(c,font) for c in s)+tracking*(len(s)-1)
    x=cx-total/2
    for c in s:
        text(x,y,c,font,fill); x+=tw(c,font)+tracking
    return total

def wrap(s,font,maxw):
    lines,cur=[],[]
    for w in s.split():
        t=" ".join(cur+[w])
        if tw(t,font)<=maxw or not cur: cur.append(w)
        else: lines.append(" ".join(cur)); cur=[w]
    if cur: lines.append(" ".join(cur))
    return lines

def block(x,y,s,font,fill,maxw,leading):
    for ln in wrap(s,font,maxw):
        text(x,y,ln,font,fill); y+=leading
    return y

PILLS={"CONFIRMED":GREEN,"OFFICIAL":NAVY2,"REPORTED":AMBER,"CLAIM":RED,"FORECAST":PURPLE}
def pill(x,y,label,size=9):
    f=F(SANS_B,size); w=tw(label,f)+16
    rrect([x,y,x+w,y+size+8],(size+8)/2,fill=PILLS[label],outline=(255,255,255),width=2)
    text(x+8,y+3.5,label,f,(255,255,255)); return w
def badge(cx,cy,n,r=15):
    ell([cx-r,cy-r,cx+r,cy+r],fill=RED,outline=(255,255,255),width=2.5)
    f=F(SANS_B,r*1.05); s=str(n)
    text(cx-tw(s,f)/2,cy-r*0.68,s,f,(255,255,255))

# ---------- scenes: drawn on own layer, clipped to scene box, art kept off corners ----------
def scene(box,kind):
    x0,y0,x1,y1=box; w,h=x1-x0,y1-y0; cx=(x0+x1)/2
    skies={"strike":(52,64,92),"court":(222,205,172),"heat":(246,150,70),
      "train":(150,188,220),"oil":(250,208,138),"tower":(38,48,84),
      "tents":(128,148,168),"boat":(118,178,212),"famine":(242,212,150),
      "troops":(158,198,158),"quake":(198,178,148),"clipper":(16,24,58),
      "flood":(128,172,200)}
    layer=Image.new("RGBA",(W*S,H*S),(0,0,0,0)); ld=ImageDraw.Draw(layer)
    def R(b,**k): ld.rectangle([X(b[0]),X(b[1]),X(b[2]),X(b[3])],**k)
    def RR(b,r,**k): ld.rounded_rectangle([X(b[0]),X(b[1]),X(b[2]),X(b[3])],X(r),**k)
    def E(b,**k):
        if "width" in k: k["width"]=max(1,int(round(k["width"]*S)))
        ld.ellipse([X(b[0]),X(b[1]),X(b[2]),X(b[3])],**k)
    def P(pts,**k): ld.polygon([(X(a),X(b)) for a,b in pts],**k)
    def L(pts,**k):
        if "width" in k: k["width"]=max(1,int(round(k["width"]*S)))
        ld.line([(X(a),X(b)) for a,b in pts],**k)
    def A(b,a0,a1,**k):
        if "width" in k: k["width"]=max(1,int(round(k["width"]*S)))
        ld.arc([X(b[0]),X(b[1]),X(b[2]),X(b[3])],a0,a1,**k)
    R(box,fill=skies.get(kind,(180,200,220)))
    gy=y1-max(8,h*0.18)
    if kind=="strike":
        R([x0,gy,x1,y1],fill=(40,44,58))
        for i,bh in enumerate([.62,.45,.78,.38,.58]):
            bx=x0+w*0.10+i*w*0.16; bw=w*0.11
            R([bx,y1-h*bh,bx+bw,y1],fill=(24,28,42))
            for r in range(3):
                for c in range(2):
                    if (i+r+c)%2==0:
                        wx=bx+bw*0.18+c*bw*0.42; wy=y1-h*bh+6+r*h*0.16
                        R([wx,wy,wx+bw*0.24,wy+h*0.09],fill=(250,205,110))
        pts=[]
        for i in range(16):
            ang=i*math.pi/8; rad=h*0.30 if i%2==0 else h*0.14
            pts.append((cx+rad*math.cos(ang),y0+h*0.34+rad*math.sin(ang)))
        P(pts,fill=(250,170,40)); E([cx-11,y0+h*0.34-11,cx+11,y0+h*0.34+11],fill=(255,232,155))
    elif kind=="court":
        R([x0,gy,x1,y1],fill=(158,132,94))
        P([(cx-w*0.30,y0+h*0.30),(cx+w*0.30,y0+h*0.30),(cx,y0+h*0.08)],fill=(122,94,58))
        R([cx-w*0.32,y0+h*0.30,cx+w*0.32,y0+h*0.37],fill=(140,110,70))
        for i in range(5):
            bx=cx-w*0.26+i*w*0.13
            R([bx,y0+h*0.40,bx+w*0.035,gy],fill=(252,248,238))
        R([cx-w*0.32,gy-3,cx+w*0.32,gy+2],fill=(122,94,58))
    elif kind=="heat":
        R([x0,gy+4,x1,y1],fill=(214,120,60))
        E([cx-8,y0+h*0.10,cx+h*0.72,y0+h*0.90],fill=(70,140,200))
        E([cx+2,y0+h*0.24,cx+h*0.34,y0+h*0.56],fill=(92,172,92))
        E([cx+h*0.30,y0+h*0.52,cx+h*0.64,y0+h*0.84],fill=(92,172,92))
        sx=x1-w*0.20
        E([sx-h*0.20,y0+h*0.08,sx+h*0.20,y0+h*0.48],fill=(255,214,64))
        tx=x0+w*0.16
        RR([tx,y0+h*0.14,tx+13,y1-h*0.20],6,fill=(255,255,255))
        R([tx+3.5,y0+h*0.34,tx+9.5,y1-h*0.20],fill=RED)
        E([tx-4,y1-h*0.34,tx+17,y1-h*0.13],fill=RED)
    elif kind=="train":
        R([x0,gy,x1,y1],fill=(96,130,96))
        P([(x0+w*0.04,gy),(x0+w*0.30,y0+h*0.26),(x0+w*0.54,gy)],fill=(112,142,122))
        P([(x0+w*0.46,gy),(x0+w*0.74,y0+h*0.20),(x0+w*0.96,gy)],fill=(92,127,107))
        ty=gy-h*0.36
        RR([x0+w*0.14,ty,x1-w*0.14,gy-5],7,fill=(36,84,140))
        R([x0+w*0.14,ty+h*0.17,x1-w*0.14,ty+h*0.24],fill=RED)
        for i in range(5):
            bx=x0+w*0.19+i*w*0.13
            R([bx,ty+4,bx+w*0.09,ty+h*0.13],fill=(222,242,252))
        L([(x0+w*0.08,gy+3),(x1-w*0.08,gy+3)],fill=(60,60,60),width=3)
    elif kind=="oil":
        R([x0,gy+4,x1,y1],fill=(70,140,180))
        for i in range(4):
            A([x0+w*0.08+i*w*0.24,gy,x0+w*0.30+i*w*0.24,gy+18],0,180,fill=(255,255,255),width=3)
        for i,col in enumerate([(40,44,52),(179,49,42),(40,44,52)]):
            bx=cx-w*0.24+i*w*0.17
            RR([bx,y0+h*0.26,bx+w*0.13,gy+6],6,fill=col)
            L([(bx+3,y0+h*0.46),(bx+w*0.13-3,y0+h*0.46)],fill=(255,255,255),width=3)
            L([(bx+3,y0+h*0.66),(bx+w*0.13-3,y0+h*0.66)],fill=(255,255,255),width=3)
        P([(cx,y0+h*0.06),(cx+11,y0+h*0.22),(cx-11,y0+h*0.22)],fill=(30,30,30))
    elif kind=="tower":
        R([x0,gy,x1,y1],fill=(26,32,54))
        R([cx-24,y0+h*0.10,cx+24,y1],fill=(74,90,124))
        for r in range(4):
            for c in range(3):
                if (r+c)%2==0:
                    wx=cx-16+c*13; wy=y0+h*0.18+r*h*0.17
                    R([wx,wy,wx+8,wy+h*0.09],fill=(250,220,140))
        P([(cx+34,y0+h*0.20),(cx+54,y0+h*0.34),(cx+38,y0+h*0.38),(cx+56,y0+h*0.54),(cx+32,y0+h*0.48)],fill=(250,170,40))
        for i in range(6):
            sx=x0+w*0.10+i*w*0.15; sy=y0+h*0.12+(i%2)*h*0.10
            E([sx,sy,sx+3,sy+3],fill=(255,255,255))
    elif kind=="tents":
        R([x0,gy,x1,y1],fill=(92,122,152))
        for i in range(3):
            bx=x0+w*0.12+i*w*0.27; twd=w*0.24
            P([(bx,gy+6),(bx+twd/2,gy-h*0.44),(bx+twd,gy+6)],fill=(240,234,216),outline=(120,120,110))
            P([(bx+twd/2-7,gy+6),(bx+twd/2,gy-h*0.24),(bx+twd/2+7,gy+6)],fill=(92,92,92))
        for i in range(12):
            rx=x0+w*0.10+(i*37)%max(10,int(w*0.8)); ry=y0+5+(i*19)%max(8,int(h*0.4))
            L([(rx,ry),(rx-4,ry+10)],fill=(222,242,255),width=2)
    elif kind=="boat":
        R([x0,gy-4,x1,y1],fill=(42,112,168))
        for i in range(4):
            A([x0+w*0.08+i*w*0.24,gy-12,x0+w*0.30+i*w*0.24,gy+8],0,180,fill=(255,255,255),width=3)
        P([(cx-w*0.26,gy-6),(cx+w*0.26,gy-6),(cx+w*0.18,gy+10),(cx-w*0.18,gy+10)],fill=(152,82,42))
        L([(cx,gy-6),(cx,y0+h*0.14)],fill=(80,55,30),width=4)
        P([(cx+4,y0+h*0.16),(cx+4,gy-12),(cx+w*0.19,gy-12)],fill=(255,252,240))
        P([(cx-4,y0+h*0.24),(cx-4,gy-12),(cx-w*0.16,gy-12)],fill=(242,227,198))
    elif kind=="famine":
        R([x0,gy,x1,y1],fill=(198,152,82))
        E([x1-w*0.24,y0+h*0.08,x1-w*0.24+h*0.42,y0+h*0.50],fill=(255,192,52))
        for i in range(6):
            bx=x0+w*0.16+i*w*0.12
            L([(bx,gy+8),(bx,y0+h*0.36)],fill=(172,127,42),width=3)
            for s in range(3):
                E([bx-6,y0+h*0.30+s*h*0.13,bx+6,y0+h*0.30+s*h*0.13+h*0.14],fill=(234,188,82))
    elif kind=="troops":
        R([x0,gy,x1,y1],fill=(112,152,107))
        for i,bh in enumerate([.48,.68,.40]):
            bx=x0+w*0.08+i*w*0.30
            R([bx,y1-h*bh,bx+w*0.20,y1],fill=(212,202,177))
        for i in range(4):
            px=cx-w*0.20+i*w*0.13; py=gy-4
            E([px-5,py-h*0.42,px+5,py-h*0.42+10],fill=(60,50,40))
            L([(px,py-h*0.42+10),(px,py-2)],fill=(44,80,52),width=6)
            L([(px,py-2),(px-6,py+9)],fill=(44,80,52),width=5)
            L([(px,py-2),(px+6,py+9)],fill=(44,80,52),width=5)
    elif kind=="quake":
        R([x0,gy-10,x1,y1],fill=(152,122,88))
        for i,bh in enumerate([.58,.42,.66]):
            bx=x0+w*0.12+i*w*0.28; tilt=6 if i==1 else 0
            P([(bx,gy-8),(bx+tilt,y1-h*bh),(bx+w*0.18+tilt,y1-h*bh),(bx+w*0.18,gy-8)],fill=(237,228,207))
        L([(x0+w*0.10,gy+12),(cx-w*0.14,gy),(cx,gy+14),(cx+w*0.16,gy-2),(x1-w*0.10,gy+10)],fill=(42,32,22),width=5)
        for r in (10,17,24):
            A([cx-r,y0+h*0.22-r,cx+r,y0+h*0.22+r],200,340,fill=RED,width=3)
    elif kind=="clipper":
        for i in range(18):
            sx=x0+w*0.06+(i*47)%max(10,int(w*0.88)); sy=y0+4+(i*23)%max(8,int(h*0.8))
            E([sx,sy,sx+2.5,sy+2.5],fill=(255,255,255))
        er=h*0.34; ex,ey=x0+w*0.20,y1-er-4
        E([ex-er,ey-er,ex+er,ey+er],fill=(70,140,200))
        E([ex-er*0.55,ey-er*0.45,ex+er*0.15,ey+er*0.25],fill=(92,172,92))
        sx,sy=cx+w*0.10,y0+h*0.42
        R([sx-w*0.22,sy-7,sx-13,sy+7],fill=(92,152,222))
        R([sx+13,sy-7,sx+w*0.22,sy+7],fill=(92,152,222))
        E([sx-13,sy-13,sx+13,sy+13],fill=(232,232,237))
        L([(sx,sy+12),(sx,sy+28)],fill=(232,232,237),width=4)
    elif kind=="flood":
        P([(x0+w*0.04,gy),(x0+w*0.32,y0+h*0.12),(x0+w*0.60,gy)],fill=(112,142,127))
        P([(x0+w*0.46,gy),(x0+w*0.73,y0+h*0.20),(x0+w*0.96,gy)],fill=(97,130,114))
        P([(x0+w*0.32-11,y0+h*0.30),(x0+w*0.32,y0+h*0.12),(x0+w*0.32+11,y0+h*0.30)],fill=(255,255,255))
        R([x0,gy-3,x1,y1],fill=(62,132,182))
        for i in range(4):
            A([x0+w*0.08+i*w*0.24,gy,x0+w*0.30+i*w*0.24,gy+16],0,180,fill=(255,255,255),width=3)
        R([cx-14,gy-24,cx+14,gy-3],fill=(237,228,207))
        P([(cx-18,gy-24),(cx+18,gy-24),(cx,gy-37)],fill=(152,82,42))
    mask=Image.new("L",(W*S,H*S),0); md=ImageDraw.Draw(mask)
    md.rounded_rectangle([X(x0),X(y0),X(x1),X(y1)],X(6),fill=255)
    img.paste(Image.composite(layer,Image.new("RGBA",(W*S,H*S),(0,0,0,0)),mask),(0,0),mask)
    rrect(box,6,outline=(190,175,150),width=1.2)

MX=16
rect([0,0,W,6],fill=NAVY); rect([0,9,W,11],fill=RED)
tracked(W/2,15,"Thursday 3 December 2026",F(SERIF_B,47),NAVY,tracking=1.6)
sub="Kyiv counts 25 dead  ·  Kim Keon Hee's 5-year term finalised  ·  November breaks 2°C"
f=F(SERIF_I,17); text((W-tw(sub,f))/2,73,sub,f,RED)
meta="32 AUDITED WORLD STORIES  •  SOURCES AND STATUS ON EVERY CARD  •  EVERY NUMBER DATE-CHECKED"
f=F(SANS_B,10.5); tracked(W/2,99,meta,f,MUTED,tracking=0.7)
line([(MX,119),(W-MX,119)],fill=NAVY,width=2); line([(MX,123),(W-MX,123)],fill=GOLD,width=1)

stats=[("25","DEAD IN UKRAINE"),("2.05°C","NOVEMBER HEAT"),("5 YEARS","KIM KEON HEE"),
 ("20,000+","GAZA TENTS FLOODED"),("224","DEAD OFF MAURITANIA"),("$95.53","BRENT CRUDE")]
sy0,sy1=128,172
rrect([MX,sy0,W-MX,sy1],6,fill=(255,250,232),outline=LINE,width=1.2)
for i,(num,lab) in enumerate(stats):
    cx=MX+(i+.5)*(W-2*MX)/6
    if i: line([(MX+i*(W-2*MX)/6,sy0+6),(MX+i*(W-2*MX)/6,sy1-6)],fill=(220,205,170),width=1.6)
    fn,fl=F(SANS_B,22),F(SANS_B,8.5)
    text(cx-tw(num,fn)/2,sy0+5,num,fn,RED if i in (0,4) else NAVY)
    text(cx-tw(lab,fl)/2,sy0+31,lab,fl,MUTED)

chips=["EUROPE 4","ASIA 9","MIDDLE EAST 5","AFRICA 4","AMERICAS 4","OCEANIA 2","CLIMATE/SPACE 4"]
cy=178; x=MX
for c in chips:
    f=F(SANS_B,10); w=tw(c,f)+18
    rrect([x,cy,x+w,cy+20],10,fill=NAVY2); text(x+9,cy+4.5,c,f,(255,255,255)); x+=w+7
note="32 stories"; text(W-MX-tw(note,F(SANS_B,11)),cy+4,note,F(SANS_B,11),NAVY)

ty=204; rect([MX,ty,W-MX,ty+26],fill=NAVY)
text(MX+10,ty+6,"THU IN UTC",F(SANS_B,11),(250,214,120))
tl="pre-dawn  Riyadh tower debris      12:21  M5.3 quake off Mackay      20:14  Europa Clipper closest approach"
text(MX+105,ty+6,tl,F(SANS_B,11.5),(255,255,255))

leads=[
 dict(n=1,kind="strike",pill="CONFIRMED",src="RTE / BBC / France 24",tag="EUROPE · WAR",
  head="Russia strikes Ukraine; Kyiv counts 24–25 dead",
  body="90+ wounded; 6 killed at a Kharkiv bus station. Moscow claims 918 drones downed.",
  why="WHY IT MATTERS: deadliest night in weeks."),
 dict(n=2,kind="court",pill="OFFICIAL",src="Yonhap / Reuters / SBS",tag="ASIA · COURTS",
  head="Court finalises 5-year term for Kim Keon Hee",
  body="Ex-first lady now faces 9 years in total — ruled on the martial-law anniversary.",
  why="WHY IT MATTERS: verdict lands a year on."),
 dict(n=3,kind="heat",pill="CONFIRMED",src="AP / Copernicus",tag="CLIMATE · RECORD",
  head="November: first month above 2°C",
  body="2.05°C above the pre-industrial level, Copernicus says, as El Niño builds.",
  why="WHY IT MATTERS: Paris limit breached monthly.")]
small=[
 dict(n=4,kind="train",pill="REPORTED",src="Yonhap",tag="ASIA · DIPLOMACY",head="Kim Jong Un rides home from China",body="First state visit since 1982; home by train."),
 dict(n=5,kind="oil",pill="CLAIM",src="Reuters",tag="ENERGY · MARKETS",head="Oil up a 3rd day; Brent $95.53",body="IRGC Hormuz tanker-mine claim is unverified."),
 dict(n=6,kind="tower",pill="REPORTED",src="SPA / Reuters / Al Jazeera",tag="MIDDLE EAST · WAR",head="Houthi debris hits Riyadh tower",body="Missile wreckage strikes office block pre-dawn; 4 wounded."),
 dict(n=7,kind="tents",pill="CONFIRMED",src="Reuters / MSF",tag="MIDDLE EAST · AID",head="Rain floods 20,000+ Gaza tents",body="Winter downpour exposes 1.5m displaced people."),
 dict(n=8,kind="boat",pill="CONFIRMED",src="BBC",tag="AFRICA · MIGRATION",head="Mauritania boat: 224 dead",body="171 survived of 395 people aboard."),
 dict(n=9,kind="famine",pill="OFFICIAL",src="Reuters / UN",tag="AFRICA · HUNGER",head="UN famine alarm: Sudan, Somalia",body="19m+ hungry in Sudan; 1.5m in emergency in Somalia."),
 dict(n=10,kind="troops",pill="REPORTED",src="France 24",tag="AMERICAS · SECURITY",head="Haiti deploys Salvadoran troops",body="Force sent to retake Carrefour from gangs."),
 dict(n=11,kind="quake",pill="CONFIRMED",src="ABC Australia",tag="OCEANIA · QUAKE",head="M5.3 quake off Mackay, Queensland",body="Offshore tremor struck at 12:21 UTC."),
 dict(n=12,kind="clipper",pill="FORECAST",src="NASA",tag="SPACE · FLYBY",head="Europa Clipper swings past Earth",body="Closest approach 20:14 UTC, just 3,200 km away."),
 dict(n=13,kind="flood",pill="OFFICIAL",src="AFP / Newsday",tag="ASIA · DISASTER",head="Nepal: 3,915 flood missing declared dead",body="August flood toll formally recognised today.")]
GAP=8
def frame(x,y,w,h): rrect([x,y,x+w,y+h],8,fill=PAPER,outline=LINE,width=1.6)

ly,lh=238,210; lw=(W-2*MX-2*GAP)/3
for i,c in enumerate(leads):
    x=MX+i*(lw+GAP); frame(x,ly,lw,lh)
    scene((x+7,ly+7,x+lw-7,ly+90),c["kind"])
    badge(x+26,ly+26,c["n"],15)
    pw=tw(c["pill"],F(SANS_B,9))+16; pill(x+lw-pw-12,ly+12,c["pill"])
    text(x+13,ly+97,c["tag"],F(SANS_B,9),RED)
    y=block(x+13,ly+109,c["head"],F(SANS_B,16.5),INK,lw-26,19)
    y=block(x+13,y+2,c["body"],F(SANS,11.5),(52,58,68),lw-26,14.5)
    text(x+13,ly+lh-35,c["why"],F(SANS_B,9.5),NAVY2)
    text(x+13,ly+lh-19,(c["src"]+"  ·  3 DEC").upper(),F(SANS_B,9.5),MUTED)

gy0,gh=456,118; gw=(W-2*MX-3*GAP)/4
for i,c in enumerate(small):
    r,col=divmod(i,4)
    if r==2 and col>=2: break
    x=MX+col*(gw+GAP); y=gy0+r*(gh+GAP); frame(x,y,gw,gh)
    scene((x+6,y+6,x+gw-6,y+46),c["kind"])
    badge(x+20,y+20,c["n"],12)
    pw=tw(c["pill"],F(SANS_B,8))+16; pill(x+gw-pw-10,y+9,c["pill"],8)
    text(x+11,y+52,c["tag"],F(SANS_B,8),RED)
    yy=block(x+11,y+63,c["head"],F(SANS_B,12.5),INK,gw-22,14.5)
    block(x+11,yy+1,c["body"],F(SANS,10),(52,58,68),gw-22,12)
    text(x+11,y+gh-16,c["src"].upper(),F(SANS_B,8.5),MUTED)

# ---- world map: simplified continent polygons in lon/lat, graticule, contrast pins ----
x=MX+2*(gw+GAP); y=gy0+2*(gh+GAP); mw=2*gw+GAP
rrect([x,y,x+mw,y+gh],8,fill=NAVY)
text(x+292,y+9,"WHERE IT\nHAPPENED",F(SANS_B,13),(250,214,120))
mx0,my0,mx1,my1=x+12,y+7,x+282,y+gh-7
def proj(lon,lat): return (mx0+(lon+175)/355*(mx1-mx0), my0+(78-lat)/136*(my1-my0))
for lon in range(-150,181,30):
    a,b=proj(lon,78),proj(lon,-58); line([a,b],fill=(52,78,120),width=0.7)
for lat in range(-45,76,30):
    a,b=proj(-175,lat),proj(180,lat); line([a,b],fill=(52,78,120),width=0.7)
LAND=(224,208,170)
continents=[
 [(-168,65),(-145,70),(-128,70),(-115,68),(-100,69),(-88,67),(-82,63),(-79,58),(-68,52),(-56,47),(-64,44),(-69,42),(-73,40),(-75,36),(-79,33),(-81,27),(-84,30),(-89,29),(-94,29),(-97,26),(-97,22),(-95,19),(-91,19),(-87,21),(-88,16),(-84,10),(-79,9),(-83,14),(-90,14),(-96,16),(-102,18),(-106,21),(-110,24),(-114,29),(-118,33),(-123,38),(-124,46),(-129,53),(-142,60),(-156,59),(-164,61)],
 [(-78,8),(-72,12),(-64,10),(-54,6),(-46,0),(-38,-5),(-35,-9),(-39,-14),(-40,-21),(-47,-25),(-51,-31),(-56,-36),(-60,-40),(-64,-44),(-67,-49),(-68,-54),(-70,-54),(-72,-47),(-73,-39),(-72,-31),(-70,-21),(-74,-16),(-78,-9),(-80,-4),(-80,1),(-77,4)],
 [(-16,16),(-11,27),(-6,34),(3,37),(11,34),(20,32),(30,31),(33,27),(36,22),(40,15),(44,11),(50,12),(48,6),(42,-1),(40,-9),(37,-17),(34,-24),(29,-31),(22,-34),(18,-33),(15,-27),(13,-19),(12,-11),(13,-4),(9,1),(6,4),(-3,5),(-9,5),(-14,8),(-17,12)],
 [(-9,43),(-3,48),(1,51),(6,53),(8,55),(12,56),(18,56),(19,59),(23,61),(24,66),(29,70),(38,67),(45,65),(48,60),(44,54),(40,50),(36,48),(31,46),(28,41),(24,38),(20,40),(16,39),(13,44),(8,44),(4,43),(0,40),(-2,37),(-7,37),(-9,39)],
 [(36,66),(48,68),(65,69),(82,73),(100,77),(118,73),(136,72),(154,70),(170,67),(179,65),(168,61),(159,54),(150,49),(142,50),(141,43),(133,40),(127,39),(122,37),(120,31),(122,27),(116,23),(109,18),(107,11),(104,6),(101,7),(99,13),(95,17),(92,21),(89,22),(85,19),(81,15),(78,9),(74,15),(70,21),(66,25),(59,25),(54,26),(51,28),(48,30),(44,26),(40,20),(38,24),(36,31),(36,37),(40,42),(38,48),(42,56),(40,62)],
 [(113,-22),(114,-29),(116,-34),(120,-34),(126,-32),(132,-32),(137,-35),(140,-38),(145,-38),(149,-37),(152,-32),(153,-26),(151,-21),(148,-18),(145,-15),(142,-11),(141,-16),(139,-18),(136,-15),(135,-12),(131,-11),(126,-14),(121,-17),(117,-20)],
]
for cont in continents:
    poly([proj(lon,lat) for lon,lat in cont],fill=LAND)
pins=[(30,50,"1",-7,-5),(127,37,"2",0,0),(34,31,"7",6,6),(-17,20,"8",0,0),(-72,19,"10",0,0),(149,-21,"11",0,0),(85,28,"13",0,0)]
for lon,lat,lab,dx,dy in pins:
    px,py=proj(lon,lat); px+=dx; py+=dy; r=8.5
    ell([px-r,py-r,px+r,py+r],fill=RED,outline=(255,255,255),width=2)
    f=F(SANS_B,9.5); text(px-tw(lab,f)/2,py-6,lab,f,(255,255,255))
for i,lab in enumerate(["1 Kyiv","2 Seoul","7 Gaza","8 Mauritania","10 Haiti","11 Mackay","13 Nepal"]):
    text(x+292,y+42+i*10.5,lab,F(SANS_B,10),(222,232,246))

also=["India's Rajya Sabha votes today — 850 seats, 33% women's quota",
 "Yen at 161.47 per dollar","Papua clashes leave 17 dead","Epstein files released today",
 "Haaland scores his 178th goal","South Korea inflation at 2.9%",
 "Bougainville bid rejected 81–25 by PNG","Israel: Eisenkot bid rejected",
 "Rosatom to build Uzbekistan plant","ASIO briefing in Australia",
 "Cuba detains a US citizen","Germany: $7bn space defence",
 "Washington: Huang chip hearing","Congo M23 fighting continues",
 "Nigeria attack kills 40+","Tijuana floods in Mexico",
 "Philippines: Sara Duterte impeachment","Spain denies blocking probe",
 "Baklava wins UNESCO listing"]
ay=gy0+3*gh+2*GAP+6; ah=96
rrect([MX,ay,W-MX,ay+ah],8,fill=PAPER,outline=LINE,width=1.6)
text(MX+13,ay+7,"ALSO TODAY — 14 TO 32",F(SANS_B,13),NAVY)
text(W-MX-13-tw("wire reports",F(SANS,10)),ay+10,"wire reports",F(SANS,10),MUTED)
colw=(W-2*MX-26)/3
for i,s in enumerate(also):
    if i<7: col,row=0,i
    elif i<13: col,row=1,i-7
    else: col,row=2,i-13
    xx=MX+13+col*colw; yy=ay+26+row*10.5
    text(xx,yy,f"{14+i}.",F(SANS_B,9.5),RED)
    fs=10.5
    while tw(s,F(SANS,fs))>colw-36 and fs>8: fs-=0.5
    text(xx+27,yy,s,F(SANS,fs),INK)

dy=ay+ah+7
rrect([MX,dy,W-MX,dy+44],8,fill=(253,240,214),outline=GOLD,width=2)
text(MX+13,dy+6,"DATE CHECK — left out, not 3 Dec news:",F(SANS_B,12.5),(120,84,0))
text(MX+13,dy+25,"Buffett & Michael Caine deaths (1 Dec)  •  Epstein bill passed the Senate (2 Dec)  •  Kim Jong Un arrived in Beijing (1 Dec)",
     F(SANS,11),INK)
fy=dy+51; x=MX
text(x,fy+2,"STATUS:",F(SANS_B,10),NAVY); x+=58
for lab in ["CONFIRMED","OFFICIAL","REPORTED","CLAIM","FORECAST"]:
    x+=pill(x,fy,lab,9)+8
note="Scenes are illustrations, not photos"
text(W-MX-tw(note,F(SANS,10)),fy+2,note,F(SANS,10),MUTED)
text(MX,fy+23,"32 stories from Thursday 3 December 2026 only — figures as reported by the sources named on each card.",
     F(SANS,10),MUTED)

img=img.resize((W,H),Image.LANCZOS)
img.save(OUT); print(OUT,img.size,os.path.getsize(OUT))
