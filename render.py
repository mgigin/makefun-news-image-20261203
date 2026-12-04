from PIL import Image, ImageDraw, ImageFont, ImageFilter
import textwrap, math, os
W=H=1600
NAVY=(16,42,67); CREAM=(247,241,226); PAPER=(255,252,244); INK=(24,28,34)
RED=(178,34,34); TEAL=(0,105,110); GOLD=(198,138,28); GREY=(96,100,106); LINE=(205,196,175)
F='/usr/share/fonts/truetype/noto/'
def font(n,s): return ImageFont.truetype(F+n,s)
SER=lambda s:font('NotoSerif-Bold.ttf',s)
SAN=lambda s:font('NotoSans-Regular.ttf',s)
BOLD=lambda s:font('NotoSans-Bold.ttf',s)
img=Image.new('RGB',(W,H),CREAM); d=ImageDraw.Draw(img)
def wrap(t,f,mw):
    words=t.split(); lines=[]; cur=''
    for w in words:
        x=(cur+' '+w).strip()
        if d.textlength(x,font=f)<=mw: cur=x
        else: lines.append(cur); cur=w
    if cur: lines.append(cur)
    return lines
def text(x,y,t,f,fill=INK,mw=None,lh=None,align='left'):
    lines=wrap(t,f,mw) if mw else [t]; lh=lh or int(f.size*1.18)
    for ln in lines:
        xx=x
        if align=='center': xx=x+(mw-d.textlength(ln,font=f))/2
        if align=='right': xx=x+mw-d.textlength(ln,font=f)
        d.text((xx,y),ln,font=f,fill=fill); y+=lh
    return y
def rr(box,r,fill,outline=None,w=1): d.rounded_rectangle(box,radius=r,fill=fill,outline=outline,width=w)
# masthead
d.rectangle([0,0,W,34],fill=NAVY)
text(28,7,'THE WORLD IN ONE DAY',BOLD(19),(255,205,120))
text(620,7,'58 DATED STORIES · 14 REGIONS · 13 DRAWN SCENES · SOURCED · ALL TIMES UTC',BOLD(18),(255,255,255),mw=952,align='right')
text(24,38,'Thursday 3 December 2026',SER(76),NAVY)
text(28,122,'Kyiv mall drone strike · November past 2°C · India backs 850-seat house · Europa Clipper flies past Earth',font('NotoSerif-Italic.ttf',25),RED)
d.line([24,156,W-24,156],fill=NAVY,width=3)
# stat band
stats=[('5¹','killed in Kyiv mall drone\nstrike'),('+2.05°C²','November above\npre-industrial'),('550→850³','India seat cap backed by\nupper house'),('181,000⁴','US jobless filings, lowest\nsince 1969'),('4,902⁷','Gaza families hit by winter\nflooding'),('3,915⁸','Nepal missing now\ndeclared dead')]
d.rectangle([24,162,190,252],fill=(255,243,214),outline=LINE,width=2); d.rectangle([24,162,190,168],fill=RED)
text(38,178,'THURSDAY\nIN NUMBERS',BOLD(20),RED,lh=25)
_acc=[RED,(235,110,30),GOLD,TEAL,(70,95,120),(90,120,170)]
x=198
for i,(n,lab) in enumerate(stats):
    d.rectangle([x,162,x+224,252],fill=PAPER,outline=LINE,width=2); d.rectangle([x,162,x+224,168],fill=_acc[i])
    text(x+12,170,n,ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf',36) if '→' in n else SER(36 if len(n)>8 else 42),NAVY)
    for j,ln in enumerate(lab.split('\n')): text(x+12,214+j*18,ln,SAN(16),GREY)
    x+=232
# scenes
def scene(box,kind):
    global d
    _base=d; _layer=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(_layer)
    x0,y0,x1,y1=box; w=x1-x0; th=y1-y0
    # scenes are drawn at their original design height, then scaled into the
    # shorter 58-story card so every drawing stays intact and confined
    h=144 if w>400 else 84; y1=y0+h
    skies={'mall':(196,220,235),'heat':(38,52,96),'india':(250,230,190),'jobs':(225,238,244),'eu':(32,58,110),'chip':(24,62,58),'train':(205,225,205),'nepal':(72,110,150),'gaza':(46,64,84),'clipper':(10,18,48),'quake':(215,235,225),'congo':(240,225,190),'brazil':(220,238,220)}
    base=skies[kind]
    for yy in range(y0,y1):
        f=(yy-y0)/max(1,h); d.line([x0,yy,x1,yy],fill=tuple(int(base[i]*(1-f*0.16)+255*f*0.05) for i in range(3)))
    def R(a,b,c,e,**kw): d.rectangle([x0+a,y0+b,x0+c,y0+e],**kw)
    def RR(a,b,c,e,r=6,**kw): d.rounded_rectangle([x0+a,y0+b,x0+c,y0+e],radius=r,**kw)
    def E(a,b,c,e,**kw): d.ellipse([x0+a,y0+b,x0+c,y0+e],**kw)
    def L(pts,**kw): d.line([(x0+a,y0+b) for a,b in pts],**kw)
    def P(pts,**kw): d.polygon([(x0+a,y0+b) for a,b in pts],**kw)
    if kind=='mall':
        # detailed mall, drone, blast, smoke and fire truck
        for bx,bh in [(18,58),(392,72),(438,52)]:
            R(bx,h-bh,bx+42,h-18,fill=(150,170,188),outline=(90,110,130))
            for wy in range(h-bh+8,h-26,14): R(bx+7,wy,bx+16,wy+7,fill=(225,240,248)); R(bx+24,wy,bx+33,wy+7,fill=(225,240,248))
        R(52,48,382,h-18,fill=(238,240,242),outline=(80,92,104),width=3)
        R(52,48,382,66,fill=(82,104,128))
        for i in range(7): R(66+i*44,74,98+i*44,h-28,fill=(116,168,202),outline=(70,105,135),width=2)
        R(52,h-28,382,h-18,fill=(190,198,205))
        # broken roof / blast
        P([(286,48),(322,28),(348,52),(382,48),(382,68),(286,68)],fill=(70,72,78))
        cx,cy=338,48
        for ang,ln in [(0,42),(35,36),(75,30),(120,34),(165,40),(210,30),(255,36),(305,42)]:
            a=math.radians(ang); L([(cx,cy),(cx+ln*math.cos(a),cy+ln*math.sin(a))],fill=(245,120,25),width=7)
        E(cx-24,cy-18,cx+24,cy+20,fill=(255,190,45)); E(cx-12,cy-10,cx+13,cy+12,fill=(255,235,150))
        # dark smoke plume rolling left from the blast, clear of the tag
        for sx,sy,sr in [(318,34,20),(296,28,24),(268,30,20),(242,36,15),(338,44,16)]:
            E(sx-sr,sy-sr//2,sx+sr,sy+sr//2,fill=(62,68,76))
        for sx,sy,sr in [(306,30,13),(282,26,15),(258,32,11)]:
            E(sx-sr,sy-sr//2,sx+sr,sy+sr//2,fill=(92,98,106))
        # flames licking from the broken roof
        for fx,fh in [(306,30),(322,40),(340,34),(356,24)]:
            P([(fx-9,66),(fx,66-fh),(fx+9,66)],fill=(238,96,22))
            P([(fx-5,66),(fx,66-fh*0.62),(fx+5,66)],fill=(255,196,64))
        for px,py in [(292,52),(366,58),(318,20),(350,16)]:
            E(px-3,py-3,px+3,py+3,fill=(255,170,60))
        # quadcopter drone
        dx,dy=196,28; L([(dx-34,dy-10),(dx+34,dy+10)],fill=INK,width=6); L([(dx+34,dy-10),(dx-34,dy+10)],fill=INK,width=6)
        RR(dx-20,dy-11,dx+20,dy+13,7,fill=(36,42,50),outline=(225,235,245),width=3); E(dx-6,dy-4,dx+6,dy+8,fill=RED)
        for px,py in [(dx-38,dy-12),(dx+38,dy-12),(dx-38,dy+12),(dx+38,dy+12)]: E(px-16,py-5,px+16,py+5,outline=INK,width=4)
        # fire truck foreground
        R(92,h-42,218,h-14,fill=(205,42,36),outline=(120,20,18),width=2); R(196,h-54,244,h-14,fill=(225,62,50),outline=(120,20,18),width=2)
        R(205,h-49,235,h-34,fill=(190,225,245)); R(104,h-36,150,h-24,fill=(255,220,210)); R(158,h-36,190,h-24,fill=(255,220,210))
        L([(120,h-42),(238,h-78)],fill=(235,235,235),width=6); L([(120,h-36),(238,h-72)],fill=(170,175,180),width=3)
        for wx in (118,178,224): E(wx-11,h-24,wx+11,h-2,fill=INK); E(wx-4,h-17,wx+4,h-9,fill=(210,215,220))
        L([(250,h-18),(318,66)],fill=(170,220,250),width=5)
    elif kind=='heat':
        # 12 annual bars, blue to red, dashed 2C line and endpoint
        L([(34,18),(34,h-24)],fill=(180,200,225),width=2); L([(34,h-24),(w-28,h-24)],fill=(180,200,225),width=2)
        for yy in (34,58,82): L([(34,yy),(w-34,yy)],fill=(70,88,130),width=1)
        for i in range(12):
            bh=18+i*6.2; bx=48+i*31
            col=(70+i*15,130-i*7,210-i*14) if i<7 else (235,150-(i-7)*18,55)
            R(bx,h-24-bh,bx+21,h-24,fill=col)
        for xx in range(42,w-120,24): L([(xx,30),(xx+13,30)],fill=(255,220,90),width=3)
        RR(196,12,282,38,4,fill=(38,52,96)); text(x0+204,y0+15,'2°C LINE',BOLD(17),(255,220,90))
        L([(58,h-48),(392,42)],fill=(255,105,70),width=4); E(382,32,402,52,fill=(255,240,220),outline=RED,width=4)
        for i,yr in enumerate(['2015','2018','2021','2024','2026']): text(x0+42+i*86,y1-21,yr,BOLD(13),(220,230,240))
    elif kind=='india':
        # parliament building plus large multicolour seat semicircle
        R(26,h-66,246,h-16,fill=(232,204,158),outline=(130,105,70),width=2)
        d.pieslice([x0+76,y0+8,x0+166,y0+76],180,360,fill=(190,140,90),outline=(130,105,70),width=2); L([(121,10),(121,2)],fill=(130,105,70),width=3); E(116,0,126,8,fill=GOLD)
        R(40,56,232,70,fill=(205,170,120))
        for i in range(7): R(50+i*26,72,64+i*26,h-22,fill=(255,250,235),outline=(170,145,105))
        for i in range(6): R(66+i*26,80,76+i*26,h-30,fill=(150,190,215))
        R(20,h-20,252,h-12,fill=(170,140,95))
        cx,cy=372,h-16
        cols=[NAVY,GOLD,RED,TEAL,(90,60,160),(225,110,35)]
        for ri,r in enumerate(range(104,34,-17)):
            for ai,a in enumerate(range(180,361,11)):
                px=cx+r*math.cos(math.radians(a)); py=cy+r*math.sin(math.radians(a))*0.86
                E(px-7,py-7,px+7,py+7,fill=cols[(ai+ri)%len(cols)],outline=(255,252,244),width=1)
        E(cx-13,cy-13,cx+13,cy+13,fill=(255,248,230),outline=GOLD,width=3)
    elif kind=='jobs':
        for yy in (18,36,54): L([(28,yy),(w-28,yy)],fill=(190,210,220),width=1)
        for i in range(10):
            bh=48-i*3.6; R(42+i*22,h-10-bh,58+i*22,h-10,fill=(0,125,135) if i<7 else (0,165,150),outline=(0,80,88),width=1)
        for i in range(8): L([(48+i*28,18+i*5),(62+i*28,21+i*5)],fill=RED,width=4)
        P([(252,58),(232,56),(244,42)],fill=RED)
    elif kind=='eu':
        # visa/passport document, EU stars and prohibition sign
        RR(72,8,178,h-8,8,fill=(24,52,110),outline=(255,215,110),width=3)
        RR(82,16,168,h-16,5,outline=(255,215,110),width=2)
        for i in range(12):
            a=math.radians(i*30); cx=125+27*math.cos(a); cy=h/2+20*math.sin(a)
            P([(cx,cy-7),(cx+2,cy-2),(cx+7,cy-2),(cx+3,cy+2),(cx+5,cy+7),(cx,cy+4),(cx-5,cy+7),(cx-3,cy+2),(cx-7,cy-2),(cx-2,cy-2)],fill=(255,205,60))
        E(116,h/2-8,134,h/2+8,fill=(255,215,110))
        RR(196,36,250,h-6,6,fill=(248,250,252),outline=GREY,width=2)
        E(205,39,241,h-9,outline=RED,width=6); L([(211,h-12),(235,42)],fill=RED,width=6)
    elif kind=='chip':
        # PCB traces and a pinned AI chip
        for pts in [[(18,18),(76,18),(96,38)],[(18,52),(64,52),(84,38)],[(264,16),(218,16),(198,34)],[(264,54),(224,54),(202,40)],[(34,h-8),(82,h-8),(98,h-24)],[(248,h-8),(204,h-8),(190,h-24)]]:
            L(pts,fill=(95,205,160),width=3)
            E(pts[0][0]-4,pts[0][1]-4,pts[0][0]+4,pts[0][1]+4,fill=GOLD)
        for i in range(5):
            yy=18+i*11; L([(82,yy),(66,yy)],fill=GOLD,width=4); L([(152,yy),(168,yy)],fill=GOLD,width=4)
        RR(82,10,152,h-10,9,fill=(18,145,92),outline=(190,255,215),width=3)
        RR(92,19,142,h-19,5,outline=(170,240,200),width=2)
        text(x0+82,y0+h/2-20,'AI',BOLD(32),(255,255,255),mw=70,align='center')
    elif kind=='brazil':
        # congress columns, flag and shield
        R(18,h-16,196,h-8,fill=(150,165,150)); R(28,24,186,38,fill=(205,225,205),outline=(70,100,80),width=2)
        P([(20,24),(107,6),(194,24)],fill=(170,205,175),outline=(70,100,80),width=2)
        for i in range(6): R(38+i*24,40,50+i*24,h-16,fill=(255,252,240),outline=(90,120,100),width=2)
        for i in range(5): R(54+i*24,44,64+i*24,h-20,fill=(160,200,190))
        L([(107,8),(107,1)],fill=INK,width=3); P([(107,1),(140,6),(107,13)],fill=(25,150,80))
        P([(216,8),(260,17),(255,50),(238,h-6),(217,50),(212,17)],fill=(25,125,75),outline=(255,220,80),width=3)
        L([(224,40),(235,52),(252,24)],fill=(255,255,255),width=8)
    elif kind=='train':
        # detailed side-view armoured train on rails
        RR(34,14,226,h-24,12,fill=(36,116,68),outline=(16,58,34),width=3)
        P([(226,22),(258,h-24),(226,h-24)],fill=(28,96,56),outline=(16,58,34),width=3)
        for i in range(4): RR(50+i*42,22,80+i*42,40,4,fill=(225,242,255),outline=(16,58,34),width=2)
        R(34,h-34,242,h-27,fill=(255,205,80)); E(238,h-34,252,h-20,fill=(255,240,170),outline=GOLD,width=2)
        for wx in (62,108,154,200,232):
            E(wx-10,h-24,wx+10,h-4,fill=INK); E(wx-4,h-18,wx+4,h-10,fill=(210,215,220))
        L([(14,h-4),(268,h-4)],fill=INK,width=5)
        for i in range(9): L([(24+i*30,h-8),(24+i*30,h)],fill=(120,90,60),width=4)
    elif kind=='nepal':
        # Himalaya, village houses and floodwater
        P([(4,h-12),(92,8),(178,h-12)],fill=(82,104,128),outline=(26,38,56),width=3)
        P([(92,h-12),(92,8),(178,h-12)],fill=(108,128,150))
        P([(72,24),(92,8),(112,24),(101,20),(92,28),(83,19)],fill=(255,255,255))
        P([(150,h-12),(218,24),(278,h-12)],fill=(94,116,138),outline=(26,38,56),width=3)
        P([(204,34),(218,24),(232,34),(218,31)],fill=(255,255,255))
        P([(104,34),(116,38),(142,h-10),(122,h-10)],fill=(156,98,52),outline=(96,58,28),width=2)
        for hx,hy,s in [(34,h-34,1),(196,h-32,0.9),(232,h-28,0.75)]:
            R(hx,hy,hx+38*s,hy+24*s,fill=(250,238,212),outline=(60,48,36),width=2)
            P([(hx-4,hy),(hx+19*s,hy-14*s),(hx+42*s,hy)],fill=(190,52,44),outline=(110,30,26),width=2)
            R(hx+14*s,hy+9*s,hx+24*s,hy+22*s,fill=(74,60,46))
        wave=[(0,h)]+[(i*(w/14),h-11-(4 if i%2 else 0)) for i in range(15)]+[(w,h)]
        P(wave,fill=(26,130,196)); L([(i*(w/14),h-11-(4 if i%2 else 0)) for i in range(15)],fill=(255,255,255),width=4)
    elif kind=='gaza':
        # rows of flooded tents under a muted blue-grey storm
        for cx,cy,cr in [(52,14,34),(118,9,40),(238,12,32)]: E(cx-cr,cy-cr//2,cx+cr,cy+cr//2,fill=(34,46,62))
        for cx,cy,cr in [(84,18,26),(196,16,28)]: E(cx-cr,cy-cr//2,cx+cr,cy+cr//2,fill=(52,68,86))
        # mist band behind the tents
        R(0,h-30,w,h-18,fill=(84,104,124))
        for tx,ty,half in [(52,24,44),(132,18,50),(214,24,44),(88,36,54),(176,36,56),(252,38,38)]:
            base=h-4; P([(tx-half,base),(tx,ty),(tx+half,base)],fill=(222,226,222),outline=(28,38,50),width=4)
            P([(tx,ty),(tx+half,base),(tx,base)],fill=(176,192,202))
            P([(tx-11,base),(tx,ty+18),(tx+11,base)],fill=(48,60,74))
            L([(tx-half+6,base-8),(tx,ty+8)],fill=(130,148,162),width=2)
        wave=[(0,h)]+[(i*(w/14),h-12-(4 if i%2 else 0)) for i in range(15)]+[(w,h)]
        P(wave,fill=(40,84,114)); L([(i*(w/14),h-12-(4 if i%2 else 0)) for i in range(15)],fill=(186,208,220),width=3)
        for i in range(14):
            rx=14+i*20; L([(rx,4+(i%2)*4),(rx-7,22+(i%2)*4)],fill=(150,180,200),width=3)
    elif kind=='clipper':
        # Earth, Jupiter, dashed trajectory and detailed spacecraft
        for i in range(24): E(12+(i*47)%258,8+(i*29)%58,15+(i*47)%258,11+(i*29)%58,fill=(255,255,255))
        E(22,9,78,65,fill=(58,140,220),outline=(150,205,255),width=2)
        P([(32,34),(50,25),(64,36),(54,48),(36,46)],fill=(90,190,120)); P([(46,52),(66,49),(72,60),(52,63)],fill=(80,175,105))
        E(230,7,272,49,fill=(205,150,95),outline=(240,200,150),width=2)
        for yy in (18,28,38): L([(230,yy),(272,yy-3)],fill=(170,105,70),width=4)
        for i in range(9): E(104+i*15,54-i*4,108+i*15,58-i*4,fill=GOLD)
        cx,cy=158,46; R(cx-14,cy-12,cx+16,cy+14,fill=(225,230,238),outline=GREY,width=2)
        P([(cx-14,cy-6),(cx-58,cy-18),(cx-58,cy+8),(cx-14,cy+8)],fill=(70,130,215),outline=(170,210,255),width=2)
        P([(cx+16,cy-6),(cx+58,cy-18),(cx+58,cy+8),(cx+16,cy+8)],fill=(70,130,215),outline=(170,210,255),width=2)
        E(cx-7,cy-7,cx+9,cy+9,fill=GOLD,outline=(255,240,190),width=2); L([(cx,cy+14),(cx-8,h-4)],fill=(200,210,220),width=3)
    elif kind=='quake':
        # cracked house, ground fissure and seismic wave
        R(34,34,122,h-20,fill=(245,240,225),outline=GREY,width=2)
        P([(26,36),(78,12),(130,36)],fill=RED,outline=(120,25,25),width=2)
        R(48,46,66,60,fill=(170,215,240)); R(88,46,106,60,fill=(170,215,240)); R(70,h-38,88,h-20,fill=(105,75,50))
        L([(78,36),(70,48),(82,56),(72,h-22)],fill=INK,width=3)
        P([(8,h-8),(92,h-16),(128,h-6),(172,h-15),(220,h-7),(274,h-13),(274,h),(8,h)],fill=(145,115,80))
        L([(92,h-14),(118,h-4),(142,h-13),(168,h-3)],fill=INK,width=4)
        pts=[(138,46),(156,28),(174,60),(192,34),(210,56),(230,42),(252,48)]; L(pts,fill=RED,width=6)
        for r in (18,30,42): d.arc([x0+210-r,y0+44-r//2,x0+210+r,y0+44+r//2],300,60,fill=(245,150,40),width=3)
    elif kind=='congo':
        # hills, path and people carrying bundles
        P([(0,h-8),(72,22),(150,h-8)],fill=(205,168,102),outline=(140,105,60),width=2)
        P([(118,h-8),(198,30),(282,h-8)],fill=(188,148,88),outline=(130,95,55),width=2)
        P([(96,h),(150,42),(178,42),(210,h)],fill=(238,214,170))
        for i,cx in enumerate([48,88,128,168,206]):
            cy=h-24-(i%2)*7
            E(cx-12,cy-34,cx+12,cy-20,fill=[RED,TEAL,GOLD,(120,70,160),(220,110,35)][i],outline=(70,50,35),width=2)
            E(cx-7,cy-20,cx+7,cy-6,fill=(70,45,32))
            L([(cx,cy-6),(cx,cy+13)],fill=INK,width=7)
            L([(cx,cy+13),(cx-10,cy+27)],fill=INK,width=6); L([(cx,cy+13),(cx+11,cy+27)],fill=INK,width=6)
            L([(cx,cy),(cx-12,cy-14)],fill=INK,width=5); L([(cx,cy),(cx+12,cy-14)],fill=INK,width=5)
    _crop=_layer.crop((x0,y0,x1,y0+h)).resize((w,th),Image.LANCZOS)
    _mask=Image.new('L',(w,th),0); ImageDraw.Draw(_mask).rounded_rectangle([0,0,w-1,th-1],radius=8,fill=255)
    img.paste(_crop,(x0,y0),_mask); d=_base
cards=[
 ('mall','UKRAINE · WAR','Russian drone strikes Kyiv shopping mall, killing five','Daytime drone hit Obolon’s Oasis mall after an all-clear; toll rose from four, 31 hurt. WHY IT MATTERS: third straight day of daytime strikes, hitting right above a busy metro hub.','3 Dec · Kyiv Post · KCMA','CONFIRMED','5 KILLED'),
 ('heat','GLOBAL · CLIMATE','November crosses 2°C heat mark for first time','Copernicus puts November 2.05°C above pre-industrial levels — a first for any month. WHY IT MATTERS: one month is not the Paris long-term average, yet the margin keeps shrinking.','3 Dec · AFP · The Guardian','CONFIRMED','+2.05°C'),
 ('india','INDIA · PARLIAMENT','India’s upper house backs bill to enlarge parliament','Lawmakers voted 177–65 to allow the lower house to grow to 850 seats before 2029. WHY IT MATTERS: state legislatures must still ratify for India’s growing population.','3 Dec · The Hindu · DD News','CONFIRMED','550→850'),
 ('jobs','US · ECONOMY','US jobless claims fall to lowest since 1969','Weekly filings dropped to 181,000, showing a surprisingly tight labor market.','3 Dec · US Labor','OFFICIAL','SINCE 1969'),
 ('eu','EUROPE · DIPLOMACY','EU ministers agree to curb Russian visas','Eight-step plan cuts non-essential Russian travel across Europe to a minimum.','3 Dec · EU Council','OFFICIAL','8 STEPS'),
 ('chip','US · TECH','US Senate questions Nvidia chief on chips','Huang vows probe into China chip diversion, warns bans aid rivals.','3 Dec · US Senate','OFFICIAL','CHIP PROBE'),
 ('gaza','GAZA · HUMANITARIAN','Winter storm floods 67 Gaza tent camps','Heavy rain swamped displaced shelters, affecting 4,902 families across the strip.','3 Dec · Anadolu','REPORTED','4,902 FAMILIES'),
 ('nepal','NEPAL · DISASTER','Nepal lists 3,915 flood missing as dead','Officials formally classify 3,292 Nepalis and 623 foreigners from August glacier floods.','3 Dec · CNN · AP','CONFIRMED','3,915 DEAD'),
 ('train','CHINA · N. KOREA','Kim Jong Un wraps three-day China visit','Tours Tianjin port and smart factory before boarding his armored train home.','3 Dec · AP','CONFIRMED','VISIT ENDS'),
 ('congo','AFRICA · HUMANITARIAN','Rebels force 1,725 to flee DR Congo','At least 1,725 crossed from South Kivu into Burundi in 72 hours, IRC says.','3 Dec · IRC · ICRC','REPORTED','1,725 FLED'),
 ('brazil','BRAZIL · POLITICS','Brazil enacts sweeping security law','Congress enacts unified national policing and tougher anti-gang laws.','3 Dec · Wash. Post','CONFIRMED','ENACTED'),
 ('quake','AUSTRALIA · DISASTER','M5.3 quake shakes Queensland coast','Shallow offshore tremor off Mackay rattled 1,100 km of coast; no tsunami threat.','3 Dec · Geosci. Aust.','OFFICIAL','M5.3 QUAKE'),
 ('clipper','SPACE · SCIENCE','NASA Europa Clipper completes Earth flyby','Passed ~3,200 km off Africa, calibrating nine instruments toward Jupiter.','3 Dec · NASA','OFFICIAL','20:14 UTC'),
]
def card(box,i,c,lead=False):
    x0,y0,x1,y1=box; kind,cat,head,det,src,status,tag=c
    rr(box,6,(255,253,246),(190,178,150),2)
    sh=104 if lead else 62
    top=6 if lead else 8  # clear top margin so row 2-3 scenes never touch the row above
    scene((x0+8,y0+top,x1-8,y0+sh),kind)
    d.ellipse([x0+16,y0+top+8,x0+56,y0+top+48],fill=NAVY); text(x0+16,y0+top+14,str(i),BOLD(22),(255,255,255),mw=40,align='center')
    _tf=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',18) if '→' in tag else BOLD(18); tw=d.textlength(tag,font=_tf)+22; rr([x1-tw-16,y0+top+8,x1-16,y0+top+38],6,RED); text(x1-tw-16,y0+top+12,tag,_tf,(255,255,255),mw=tw,align='center')
    y=y0+sh+8; text(x0+16,y,cat,BOLD(16 if lead else 14),RED); y+=23 if lead else 20
    y=text(x0+16,y,head,SER(27 if lead else 20),NAVY,mw=x1-x0-32,lh=31 if lead else 24)
    y+=3; y=text(x0+16,y,det,SAN(15 if lead else 14),(55,58,64),mw=x1-x0-32,lh=18 if lead else 17)
    text(x0+16,y1-34,src,SAN(13),GREY)
    sw=d.textlength(status,font=BOLD(15))+20; col=(0,128,64) if status=='CONFIRMED' else (0,85,170) if status=='OFFICIAL' else GOLD
    rr([x1-sw-14,y1-38,x1-14,y1-10],6,col); text(x1-sw-14,y1-34,status,BOLD(15),(255,255,255),mw=sw,align='center')
# lead row
for i in range(3): card((24+i*524,264,24+i*524+504,560),i+1,cards[i],True)
for i in range(5): card((24+i*314,568,24+i*314+298,800),i+4,cards[i+3])
for i in range(5): card((24+i*314,808,24+i*314+298,1040),i+9,cards[i+8])
# map + brief: 45 briefs (14-58) in three columns, top-3 density
rr([24,1048,520,1508],10,PAPER,LINE,2)
d.rectangle([24,1048,520,1084],fill=NAVY); text(40,1056,'THE DAY ON THE MAP',BOLD(19),(255,255,255)); text(400,1056,'PINS 1–13',BOLD(17),(255,205,120))
# neat equirectangular world map, supersampled 4x for smooth coastlines
SS=4
ml=Image.new('RGB',(488*SS,182*SS),(198,224,236)); md=ImageDraw.Draw(ml)
def mp(lon,lat): return ((244+lon*1.35)*SS,(98-lat*1.18)*SS)
for lon in range(-150,181,30):
    x,_=mp(lon,0); md.line([x,0,x,182*SS],fill=(178,205,219),width=SS)
for lat in range(-60,76,30):
    _,y=mp(0,lat); md.line([0,y,488*SS,y],fill=(178,205,219),width=SS)
land=[  # North America
[(-168,66),(-161,70),(-152,71),(-141,70),(-134,69),(-126,70),(-117,69),(-108,68),(-99,69),(-94,66),(-90,64),(-93,59),(-95,53),(-91,50),(-86,51),(-82,54),(-79,58),(-77,62),(-71,62),(-67,58),(-64,60),(-59,55),(-55,52),(-59,48),(-64,45),(-68,44),(-70,42),(-72,40),(-74,39),(-75,37),(-76,35),(-79,33),(-81,31),(-80,27),(-81,25),(-82,28),(-85,30),(-88,30),(-90,29),(-93,29),(-96,28),(-97,26),(-97,23),(-95,19),(-92,19),(-91,19),(-90,21),(-87,21),(-88,18),(-88,16),(-86,15),(-84,15),(-83,10),(-80,9),(-78,8),(-81,8),(-83,9),(-85,11),(-88,13),(-91,14),(-94,16),(-97,16),(-100,17),(-103,19),(-105,20),(-107,23),(-109,24),(-111,27),(-114,30),(-115,32),(-117,33),(-120,35),(-122,37),(-124,40),(-124,46),(-127,50),(-131,54),(-135,57),(-140,60),(-146,60),(-152,59),(-157,57),(-162,58),(-165,61),(-167,64)],
[(-110,24),(-112,28),(-114,31),(-115,32),(-113,30),(-111,26)],  # Baja California
[(-85,23),(-80,23),(-75,20),(-74,20),(-79,21),(-84,22)],  # Cuba
[(-58,64),(-54,66),(-53,70),(-55,73),(-56,76),(-50,78),(-42,80),(-33,81),(-24,79),(-20,76),(-21,72),(-26,69),(-32,68),(-39,65),(-44,60),(-49,60),(-53,61),(-56,62)],  # Greenland
[(-23,64),(-17,63),(-14,64),(-15,66),(-20,66),(-23,65)],  # Iceland
[(-77,8),(-74,11),(-70,12),(-66,10),(-61,9),(-56,6),(-52,4),(-49,0),(-44,-2),(-39,-4),(-35,-8),(-36,-11),(-38,-15),(-39,-18),(-40,-21),(-42,-23),(-46,-26),(-49,-29),(-52,-32),(-54,-34),(-57,-35),(-57,-38),(-60,-39),(-62,-41),(-64,-43),(-65,-45),(-67,-48),(-67,-51),(-68,-54),(-70,-55),(-71,-53),(-73,-49),(-74,-44),(-73,-40),(-72,-36),(-71,-31),(-70,-26),(-70,-21),(-70,-18),(-73,-16),(-76,-14),(-77,-10),(-79,-7),(-80,-4),(-80,0),(-78,4),(-77,7)],  # South America
[(-9,37),(-9,43),(-6,44),(-2,44),(-1,46),(-4,48),(-1,50),(2,51),(5,53),(8,54),(10,55),(14,54),(18,55),(21,56),(23,58),(27,59),(30,60),(31,63),(33,66),(36,67),(41,66),(46,68),(54,69),(63,69),(70,71),(76,72),(84,73),(92,75),(100,77),(108,74),(116,73),(124,72),(132,72),(140,72),(149,71),(157,70),(165,69),(173,67),(179,65),(174,62),(167,60),(162,58),(159,53),(156,51),(151,50),(145,51),(142,50),(141,46),(140,42),(136,41),(133,43),(130,42),(129,39),(129,36),(126,35),(126,38),(122,38),(121,35),(121,31),(120,28),(118,25),(114,22),(110,20),(108,17),(109,13),(107,9),(104,8),(102,6),(100,5),(99,8),(98,12),(97,15),(94,17),(93,20),(91,22),(88,22),(86,20),(83,17),(80,14),(79,10),(77,8),(76,11),(73,16),(72,20),(69,22),(66,25),(62,25),(58,26),(56,27),(52,29),(49,30),(49,27),(51,25),(55,24),(57,25),(59,22),(58,20),(55,17),(50,15),(45,13),(43,12),(41,15),(39,20),(37,23),(35,27),(34,29),(35,31),(36,34),(36,36),(31,36),(28,36),(27,37),(26,39),(24,38),(23,36),(22,37),(21,39),(19,41),(16,40),(15,43),(13,45),(10,44),(7,44),(4,43),(3,42),(1,40),(0,38),(-2,37),(-5,36),(-7,37)],  # Eurasia
[(5,59),(6,61),(8,63),(11,65),(14,67),(17,69),(21,70),(26,71),(31,70),(30,67),(27,65),(24,64),(23,61),(22,59),(19,56),(16,55),(13,55),(11,57),(8,57),(6,58)],  # Scandinavia + Finland
[(8,44),(11,45),(13,44),(14,42),(16,40),(18,40),(17,39),(16,38),(15,38),(14,40),(12,42),(10,44)],  # Italy
[(-5,50),(-4,52),(-5,54),(-4,56),(-6,57),(-4,58),(-2,58),(-1,55),(0,53),(1,51)],  # Britain
[(-10,52),(-7,52),(-6,54),(-7,55),(-10,54)],  # Ireland
[(-6,35),(-2,35),(3,37),(7,37),(10,37),(11,34),(14,32),(19,30),(23,33),(28,31),(32,31),(34,28),(35,24),(37,20),(38,18),(40,15),(42,13),(44,11),(48,11),(51,12),(49,10),(46,5),(42,0),(41,-4),(40,-9),(40,-14),(38,-18),(36,-21),(35,-24),(33,-27),(30,-30),(27,-33),(23,-34),(20,-35),(18,-33),(17,-30),(16,-26),(14,-22),(13,-18),(12,-14),(13,-10),(12,-6),(10,-2),(9,3),(6,4),(2,6),(-3,5),(-7,4),(-11,6),(-14,8),(-17,12),(-17,15),(-16,19),(-16,23),(-14,27),(-11,30),(-9,32)],  # Africa
[(44,-13),(47,-13),(50,-16),(50,-19),(48,-22),(46,-25),(44,-24),(43,-20),(43,-16)],  # Madagascar
[(113,-22),(113,-25),(114,-29),(115,-33),(117,-35),(121,-34),(126,-32),(130,-32),(133,-32),(135,-35),(137,-35),(139,-37),(141,-38),(144,-38),(147,-38),(149,-37),(151,-34),(153,-31),(153,-27),(152,-25),(150,-22),(149,-20),(146,-19),(144,-16),(143,-13),(142,-10),(141,-13),(142,-16),(141,-18),(138,-17),(136,-15),(136,-12),(133,-12),(131,-12),(128,-14),(125,-16),(122,-17),(119,-20),(116,-21)],  # Australia
[(95,5),(97,3),(100,0),(103,-3),(105,-5),(104,-3),(101,0),(98,2),(96,4)],[(109,0),(111,2),(114,4),(117,5),(119,2),(119,-1),(117,-3),(113,-3),(110,-2)],[(106,-6),(109,-6),(112,-7),(114,-8),(114,-9),(110,-8),(107,-8)],[(119,0),(120,1),(122,1),(123,0),(121,-2),(121,-4),(120,-3),(119,-2)],[(131,-1),(134,-2),(138,-2),(141,-3),(144,-4),(147,-6),(150,-9),(147,-9),(144,-8),(140,-8),(136,-5),(133,-4),(131,-3)],[(120,13),(121,15),(122,17),(121,18),(120,16),(119,14)],[(122,7),(124,8),(126,8),(126,6),(124,6),(122,6)],  # Indonesia + Philippines
[(130,31),(132,33),(134,34),(136,35),(138,35),(140,36),(141,38),(141,40),(140,41),(139,39),(137,36),(134,34),(131,32)],[(140,42),(142,42),(144,43),(145,44),(143,45),(141,45),(140,44)],  # Japan
[(172,-34),(175,-36),(177,-37),(179,-38),(177,-40),(175,-41),(173,-41),(172,-38)],[(166,-46),(168,-44),(171,-43),(173,-42),(174,-41),(171,-42),(169,-44),(166,-45)]]  # New Zealand
def smooth(pts):
    # one mild Chaikin pass: softens angular corners, keeps coastline shape
    out=[]
    for i in range(len(pts)):
        a=pts[i]; b=pts[(i+1)%len(pts)]
        out.append((a[0]*0.82+b[0]*0.18,a[1]*0.82+b[1]*0.18))
        out.append((a[0]*0.18+b[0]*0.82,a[1]*0.18+b[1]*0.82))
    return out
for poly in land:
    pts=[mp(lon,lat) for lon,lat in smooth(poly)]
    md.polygon([(x+SS,y+SS) for x,y in pts],fill=(174,196,205))
    md.polygon(pts,fill=(238,224,188),outline=(146,124,88),width=SS)
img.paste(ml.resize((488,250),Image.LANCZOS),(28,1088))
d=ImageDraw.Draw(img)
d.rectangle([28,1088,515,1337],outline=LINE,width=2)
def mpx(lon,lat): return (272+lon*1.35,1213-lat*1.62)
# Exact story locations (lon,lat). Bubbles stay close to their point; only the
# crowded Europe/Middle East/Asia cluster is offset, with short leader lines.
pins=[(30.5,50.4,14,-14),(-145,-2,0,0),(78,21,-4,22),(-98,39,-18,-12),(4.4,50.8,-14,-14),(-77,39,12,-12),(34.3,31.5,-14,14),(84,28,20,-16),(117,39,18,-14),(28,-3,0,24),(-52,-15,-10,12),(149,-21,0,20),(-35,8,0,0)]
for i,(lon,lat,dx,dy) in enumerate(pins,1):
    px,py=mpx(lon,lat); bx,by=px+dx,py+dy
    if dx or dy: d.line([px,py,bx,by],fill=(150,28,28),width=2)
for i,(lon,lat,dx,dy) in enumerate(pins,1):
    px,py=mpx(lon,lat); bx,by=px+dx,py+dy
    if i==2:  # dashed orbit ring: pin 2 is a global story, not a place
        for a in range(0,360,24):
            a1,a2=math.radians(a),math.radians(a+13)
            d.line([bx+19*math.cos(a1),by+19*math.sin(a1),bx+19*math.cos(a2),by+19*math.sin(a2)],fill=NAVY,width=2)
    if dx or dy: d.ellipse([px-3.5,py-3.5,px+3.5,py+3.5],fill=(255,255,255),outline=RED,width=2)
    d.ellipse([bx-15,by-15,bx+15,by+15],fill=RED,outline=(255,255,255),width=2); text(bx-15,by-11,str(i),BOLD(17),(255,255,255),mw=30,align='center')
text(36,1344,'Pins match stories 1–13. Pin 2 is global; pin 13 marks the Atlantic flyby.',SAN(14),GREY)
# UTC timeline fills the map panel, top-3 style
d.line([36,1372,508,1372],fill=LINE,width=2); text(36,1380,'THURSDAY IN UTC',BOLD(17),RED)
for j,(tm,ev) in enumerate([('02:21','Mackay quake'),('06:50','Kyiv mall hit'),('09:00','India vote · El Niño'),('13:30','US jobless data'),('15:00','Huang at Senate'),('20:14','Clipper flyby')]):
    yy=1406+j*16; text(36,yy,tm,BOLD(14),NAVY); text(96,yy,ev,SAN(14),INK)
rr([536,1048,1576,1508],10,PAPER,LINE,2)
d.rectangle([536,1048,1576,1084],fill=(255,243,214)); d.line([536,1084,1576,1084],fill=RED,width=3); text(552,1056,'ALSO ON THURSDAY 3 DECEMBER',BOLD(19),NAVY); text(1210,1056,'45 MORE STORIES · ALL SOURCED',BOLD(17),RED)
# 14-29: top-1 set preserved exactly. 30-58: Yuri v2.1 verified additions;
# Sudan-Quad brief dropped (contradicted EXCLUDED strip), date-cycle fixes
# applied to Soyuz batch, Lahij report framing, Patriot 3 Dec framing.
brief=[
('Climate: UN El Niño strongest since 1950','WMO'),('Saudi: Houthi debris hits Riyadh, 4 hurt','AL-MONITOR'),('EU-Meta: faults Meta on AI scam ads','EU COMM.'),('Denmark: joins France nuclear pact','REUTERS'),('Haiti: force retakes Carrefour plant','WASH. POST'),('US: Trump signs bipartisan bill','GUARDIAN'),('Argentina: BHP $8.7B copper mine OK','BHP'),('Oil: Brent falls 2.5% to $92.94','RIGZONE'),('Markets: Nasdaq +0.3%, Dow -0.2%','NASDAQ'),('Japan: yen breaches 161','TREASURY'),('Israel: six MPs back Eisenkot bid','ANADOLU'),('Lebanon: Hezbollah fans clash, Beirut','GUARDIAN'),('Iran: Hormuz mine alleged; US doubts','CBS · CLAIM'),('Malaysia: court acquits Muhyiddin','THE STAR'),('Ethiopia: MPs ratify presidency plan','WASH. POST'),('Chess: Game 8 drawn; Sindarov 5–3','FIDE'),
('S. Korea: Kim Keon Hee 5-year term final','REUTERS'),
('Markets: Bitcoin sinks 14% to $50,800','BLOOMBERG'),
('Venezuela: González flies home 21:15','EFE'),
('Washington: Trump signs 63 pardons','AP'),
('Vatican: 24,000 abuse reports counted','VATICAN NEWS'),
('France: MPs 134–0 on 1825 Haiti debt','HAITIAN TIMES'),
('Switzerland: 57 OSCE states split on Ukraine','REUTERS'),
('Ukraine: drones hit Taneco refinery','KYIV INDEP.'),
('Serbia: 2 held over $294M crypto case','AP'),
('Space: Soyuz lofts 3rd Rassvet batch','TASS'),
('Syria: navy chief among 4 killed in drill','REUTERS'),
('UAE-Israel: Flydubai resumes flights','REUTERS'),
('Yemen: reported 3 Dec; 4 children killed','AL JAZEERA'),
('S. Africa: 122 bodies in funeral-fraud probe','AP'),
('Bangladesh: Hasina return slips to 31 Dec','REUTERS'),
('Bangladesh: Sylhet mall fire kills 1','DAILY STAR'),
('UNESCO: N. Korea taekwondo listed, its 6th','AFP'),
('China: Zhang 3:31.81 breaks 400m record','AP · CBC'),
('Papua: unrest toll reaches at least 38','AMNESTY'),
('Indonesia: Prabowo claims $200B rare earth','REUTERS'),
('Australia: NSW heat hits 41.6°C, record','ABC'),
('Australia: ASIO warns of copycat risk','ABC'),
('Mexico: 4 mayors among 13 held in sweep','REUTERS'),
('Canada: to miss 2030 target, Carney says','AP'),
('Wildlife: sei whales rebound to 45,000','IUCN'),
('Russia: Kremlin warns Poland on missiles','INTERFAX'),
('Ukraine: 3 Dec, 60 Patriots await sign-off','KYIV INDEP.'),
('Ohio: recount after 2,567 ballots missed','AP'),
('Golf: Woods returns after 867 days, 77','AP')]
assert len(brief)==45, len(brief)
COND=lambda s:font('NotoSans-Condensed.ttf',s)
CONDB=lambda s:font('NotoSans-CondensedBold.ttf',s)
for i,(t,s) in enumerate(brief):
    col=i//15; row=i%15; x=548+col*346; y=1092+row*27
    d.ellipse([x,y,x+22,y+22],fill=RED); text(x,y+4,str(i+14),BOLD(12),(255,255,255),mw=22,align='center')
    text(x+27,y+4,t,COND(14),INK)
    text(x+256,y+5,s,CONDB(12),GREY,mw=78,align='right')
    if row<14: d.line([x,y+25,x+334,y+25],fill=(232,224,205),width=1)
# footer
d.rectangle([24,1514,1576,1542],fill=(232,92,28),outline=(190,65,15),width=2)
text(40,1519,'DATE CHECK · NOT 3 DEC — 29 Nov Spain vote · 30 Nov Duterte trial · 1 Dec Estonia crossings shut · 2 Dec Kyiv blast; MLB lockout',BOLD(17),(255,255,255))
d.rectangle([24,1546,1576,1572],fill=(255,243,214),outline=GOLD,width=2)
text(40,1551,'EXCLUDED · NOT 3 DEC — Mauritania boat capsize (1 Dec) · UAE quits Sudan Quad · India lower-house vote (1 Dec) · Estonia border closure',BOLD(16),(120,80,10))
text(24,1576,'All 58 stories occurred or broke on Thursday 3 December 2026 (any time zone).',SAN(15),GREY)
text(820,1576,'CONFIRMED 2+ outlets · OFFICIAL agency/data · REPORTED aid tally · CLAIM unverified',BOLD(14),NAVY,mw=756,align='right')
out=os.path.join(os.path.dirname(os.path.abspath(__file__)),'entry-revisi-yuri58.png')
img=img.resize((1024,1024),Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=2,percent=60,threshold=2))
img.save(out,optimize=True); print(out,img.size,os.path.getsize(out))
