# -*- coding: utf-8 -*-
"""the big billboards"""
from kit import *
W,Ht=2560,1024                              # drawn at 2.5:1, stored at 1024x512
def bb(n,asp=2.5): return tex(n,1024,512,False,asp)
def V(w,h): return Image.new('RGBA',(w,h))
def on(im,z,ang,xy): z=z.rotate(ang,expand=True,resample=Image.BICUBIC); im.paste(z,xy,z)
# ---- homies sharp -> tea
def tea():
    im=vgrad(W,Ht,(250,246,236),(226,214,194)); rays(im,560,560,36,(240,228,206)); d=ImageDraw.Draw(im)
    R(im,(0,0,W,46),(176,26,34)); R(im,(0,Ht-46,W,Ht),(176,26,34))
    d.ellipse([190,850,930,985],fill=(150,20,28)); d.ellipse([205,838,915,960],fill=(252,250,246),outline=(176,26,34),width=16); d.ellipse([360,868,760,935],fill=(226,216,206))
    y=np.linspace(0,1,60); r=170*(1-.42*np.exp(-((y-.45)/.20)**2)-.10*np.clip((y-.85)/.15,0,1)**2); P=lambda g,s,e:[(560-a*g,210+b*690) for a,b in zip(r[s:e],y[s:e])]+[(560+a*g,210+b*690) for a,b in list(zip(r[s:e],y[s:e]))[::-1]]
    d.polygon([(560+(x-560)*1.09,q) for x,q in P(1,0,60)],fill=INK); d.polygon(P(1,0,60),fill=(232,236,238)); d.polygon(P(.93,8,58),fill=(168,30,18)); d.ellipse([560-r[8]*.93,278,560+r[8]*.93,328],fill=(214,74,30))
    q=Image.new('L',im.size); ImageDraw.Draw(q).polygon([(560-a*.74,210+b*690) for a,b in zip(r[9:57],y[9:57])]+[(560-a*.52,210+b*690) for a,b in list(zip(r[9:57],y[9:57]))[::-1]],fill=130); im.paste(new(W,Ht,(255,206,160)),(0,0),q); d.ellipse([390,196,730,228],outline=(150,160,166),width=7)
    s=Image.new('L',im.size); e=ImageDraw.Draw(s)
    for x0,a in((500,1),(560,-1),(620,1)): e.line([(x0+26*a*np.sin(t*6),190-t*140) for t in np.linspace(0,1,30)],fill=150,width=16)
    im.paste(new(W,Ht,(150,140,132)),(0,0),s.filter(ImageFilter.GaussianBlur(5)))
    for x,yy,a in((800,905,12),(842,880,-8)): z=V(120,90); R(z,(10,10,108,78),WH,10,(170,170,170),5); on(im,z,a,(x-60,yy-50))
    for g,c in((1.0,(40,66,120)),(.955,WH),(.915,(178,24,34))): d.polygon([(1720-760*g,520),(1720,520-460*g),(1720+760*g,520),(1720,520+460*g)],fill=c)
    T(im,(1230,345,2210,640),'topal','gta',c=WH,st=(16,INK),sh=(12,14,INK)); T(im,(1400,668,2040,800),'ÇAY','ROCKEB.TTF',c=WH,st=(8,INK),sp=.12)
    z=V(620,260); T(z,(30,20,590,130),'%100','ariblk.ttf',c=WH,st=(12,(30,86,52)),sq=1.1); T(z,(30,135,590,235),'TAVŞAN KANI','ariblk.ttf',c=WH,st=(12,(30,86,52)),sq=1.2); on(im,z,13,(1880,40)); return im
# ---- eris -> topal bisiklet / motor
def bmx():
    im=new(W,Ht,(242,132,28)); rays(im,820,900,40,(234,116,14)); d=ImageDraw.Draw(im); d.polygon([(0,0),(260,0),(120,Ht),(0,Ht)],fill=(250,176,74)); d.polygon([(1560,0),(1800,0),(1480,Ht),(1180,Ht)],fill=(250,176,74)); d.polygon([(2420,0),(W,0),(W,Ht),(2280,Ht)],fill=(250,176,74))
    d.ellipse([300,900,1420,985],fill=(176,78,10)); fig(im,'bmx',830,965,900); T(im,(1520,110,2460,420),'topal','gta',c=WH,st=(12,INK),sh=(10,12,INK)); T(im,(1500,450,2470,590),'BİSİKLET','ariblk.ttf',c=INK,sq=1.2); R(im,(1500,625,2470,640),INK); T(im,(1500,675,2470,790),'PEDALA KUVVET!','ariblk.ttf',c=WH,sq=1.1); T(im,(1500,830,2470,900),'Tamir • Satış • Zincir yağlama','GOTHICB.TTF',c=INK,sq=1.1); return im
def moto():
    im=new(W,Ht,(236,104,26)); d=ImageDraw.Draw(im); [d.polygon([(x,0),(x+90,0),(x-420,Ht),(x-510,Ht)],fill=(250,156,56)) for x in range(300,3200,360)]; d.polygon([(0,820),(W,740),(W,Ht),(0,Ht)],fill=(44,24,64)); d.ellipse([180,900,1420,990],fill=INK); fig(im,'nrg',800,965,880)
    T(im,(1460,90,2480,330),'topal','gta',c=WH,st=(12,INK),sh=(10,12,INK)); T(im,(1460,365,2480,560),'MOTOR','ariblk.ttf',c=INK,shear=.16,sq=1.5); T(im,(1500,600,2400,700),'KASKSIZ BİNME!','ariblk.ttf',c=WH,shear=.16,st=(6,INK)); T(im,(1500,830,2470,920),'Yedek parça • Bakım • Yağ','GOTHICB.TTF',c=(250,190,96)); return im
def rent():
    im=vgrad(W,Ht,(255,196,96),(240,92,70)); rays(im,1280,620,44,(255,214,128),110); d=ImageDraw.Draw(im); d.ellipse([870,60,1690,880],fill=(255,236,180)); [palm(d,x,900,s,(120,36,84),np.random.default_rng(i)) for i,(x,s) in enumerate(((60,620),(900,420),(2510,620),(1700,400)))]; d.rectangle([0,860,W,Ht],fill=(74,24,74)); d.rectangle([0,930,W,942],fill=(255,206,96))
    fig(im,'drive',1290,950,620); T(im,(80,50,830,270),'topal','gta',c=WH,st=(12,INK),sh=(10,12,INK)); T(im,(80,300,830,400),'RENT A CAR','ariblk.ttf',c=WH,st=(9,INK),sq=1.2); T(im,(1760,60,2490,210),'LOWRIDER','ariblk.ttf',c=WH,st=(9,INK)); T(im,(1760,235,2490,335),'GÜNLÜĞÜ 99$','ariblk.ttf',c=(255,226,60),st=(9,INK)); return im
# ---- true grime -> keep the hood clean
def clean():
    im=vgrad(W,Ht,(120,206,232),(214,240,244)); d=ImageDraw.Draw(im); d.ellipse([1500,-260,2300,540],fill=(255,246,196)); [d.ellipse([x,y,x+r*2.2,y+r],fill=WH) for x,y,r in((1280,400,90),(1370,370,110),(2260,130,90),(2360,100,120))]
    r=np.random.default_rng(4); x=0
    while x<W: w=r.integers(120,260); h=r.integers(120,420); d.rectangle([x,800-h,x+w,800],fill=(120,170,200)); x+=w
    d.rectangle([0,780,W,Ht],fill=(86,168,84)); d.rectangle([0,880,W,Ht],fill=(58,60,70)); d.rectangle([0,872,W,890],fill=(200,200,196))
    for cx,cy,q in((1990,820,120),(2120,850,96),(1890,856,88)): d.ellipse([cx-q,cy-q,cx+q,cy+q*.9],fill=INK); d.ellipse([cx-q+10,cy-q+10,cx+q-10,cy+q*.9-10],fill=(52,48,64)); d.polygon([(cx-26,cy-q+8),(cx+26,cy-q+8),(cx+44,cy-q-44),(cx-40,cy-q-40)],fill=INK)
    d.polygon([(2180,470),(2480,470),(2440,960),(2220,960)],fill=INK); d.polygon([(2194,484),(2466,484),(2428,946),(2232,946)],fill=(36,134,92)); [d.line([(2194+i*54,500),(2236+i*39,940)],fill=(20,96,64),width=9) for i in range(1,5)]; R(im,(2160,425,2500,490),(36,134,92),20,INK,12); T(im,(2240,650,2420,740),'topal','gta',c=WH,st=(5,INK))
    fig(im,'sign_t',1600,Ht,820); T(im,(80,50,1290,235),'MAHALLENİ','impact.ttf',c=INK,st=(12,WH),sq=1.4); T(im,(80,265,1290,470),'TEMİZ TUT!','impact.ttf',c=(178,24,34),st=(12,WH),sq=1.4); T(im,(80,905,1190,1000),'TOPAL TEMİZLİK İŞLERİ  •  555-3434','ariblk.ttf',c=WH); return im
# ---- heat -> topal tişört
def shirt(tone=0,person=1):
    im=vgrad(W,Ht,(238,236,242),(206,204,214)); d=ImageDraw.Draw(im); c=(176,172,190)
    d.polygon([(0,0),(0,170),(1000,560),(1000,400)],fill=c); d.polygon([(0,480),(0,620),(980,900),(980,770)],fill=c)
    if person: d.ellipse([640,150,1520,1030],fill=c); fig(im,'sign_t',1080,Ht+250,1250)
    else:
        for r,q in((450,c),(330,(226,224,232))): d.ellipse([960-r,540-r,960+r,540+r],fill=q)
        fig(im,dogpic(),980,1000,900)
    if tone: g=np.array(im.convert('L')).astype('f4')[...,None]/255; im=Image.fromarray((np.array((14,40,92))*(1-g)+np.array((196,232,246))*g).astype('u1'))
    R(im,(1800,560,2480,960),(22,120,190),40,WH,14); R(im,(1826,586,2454,726),WH,26); T(im,(1860,615,2420,700),'GİYEN KAZANIR','ariblk.ttf',c=(22,120,190),sq=1.2); T(im,(1880,755,2400,920),'topal','gta',c=WH)
    T(im,(1640,120,2480,300),'YENİ SEZON','ariblk.ttf',c=INK,sq=1.2); T(im,(1640,330,2480,450),'TİŞÖRTLER GELDİ','ariblk.ttf',c=PUR,sq=1.2); return im
# ---- cereal
def pops():
    im=new(W,Ht,(246,150,20)); rays(im,700,620,30,(252,196,40)); dots(im,(232,96,16),110,44); d=ImageDraw.Draw(im)
    fig(im,dogpic(),560,960,860,sh=(22,20,INK)); z=V(1660,560); T(z,(40,30,1060,150),'Reisin kahvaltısı','FORTE.TTF',c=(26,110,50),st=(10,(255,240,120)),al='l'); T(z,(40,190,900,500),'topal','gta',c=(190,24,40),st=(20,WH),st2=(14,INK),sh=(12,16,INK)); T(z,(930,180,1620,500),'POPS','COOPBL.TTF',c=WH,st=(22,(190,24,40)),st2=(14,INK),sh=(12,16,INK)); on(im,z,6,(880,-40))
    r=np.random.default_rng(1); d.ellipse([1120,560,2340,900],fill=INK); d.ellipse([1138,574,2322,880],fill=(250,250,252)); d.ellipse([1200,606,2260,840],fill=(236,232,226))
    for i in range(170):
        t=r.uniform(0,6.28); q=np.sqrt(r.random()); x,y=1730+q*470*np.cos(t),715+q*88*np.sin(t)-(1-q)*70; s=30; c=[(206,132,58),(226,156,76),(160,84,200),(72,200,230)][r.integers(0,4)]; d.ellipse([x-s-5,y-s*.7-5,x+s+5,y+s*.7+5],fill=(96,44,20)); d.ellipse([x-s,y-s*.7,x+s,y+s*.7],fill=c); d.ellipse([x-s*.35,y-s*.22,x+s*.35,y+s*.22],fill=(96,44,20))
    d.polygon([(1126,740),(2334,740),(2090,990),(1370,990)],fill=INK); d.polygon([(1146,742),(2314,742),(2080,976),(1380,976)],fill=(36,120,190)); T(im,(1400,790,2060,930),'Sütle de olur, ekmekle de!','FORTE.TTF',c=WH); return im
# ---- bobo -> college letters with the masked dog
def bobo():
    im=vgrad(W,Ht,(232,232,240),(196,196,210)); k=dict(f='ROCKEB.TTF',c=(96,40,176),st=(24,WH),st2=(24,INK),sh=(16,20,INK),sq=9); T(im,(70,130,560,820),'T',**k); T(im,(1260,130,2490,820),'PAL',**k); fig(im,dogpic(),905,940,880,halo=(14,INK)); T(im,(1330,880,2490,985),'LOS SANTOS KULÜBÜ','ROCKEB.TTF',c=WH,st=(14,INK),sq=1.2); return im
# ---- prolaps
def prolaps(spray=0):
    im=vgrad(W,Ht,(22,20,28),(10,9,14)); d=ImageDraw.Draw(im)
    T(im,(140,330,1620 if spray else 1980,640),'ABONE OL','ariblk.ttf',c=WH,sq=1.1,al='l')
    R(im,(1900,800,2470,960),(214,30,40),34); d.polygon([(1960,830),(1960,930),(2046,880)],fill=WH); T(im,(2080,838,2430,922),'topal','gta',c=WH)
    if spray:
        import graf; graf.hand(im,(1600,230,2520,720),'DUN MU?',(246,60,74),40,seed=4,drip=7)
    else:
        x=2230; d.pieslice([x-110,330,x+110,600],180,360,fill=WH); d.rectangle([x-110,464,x+110,590],fill=WH); d.polygon([(x-145,625),(x+145,625),(x+110,586),(x-110,586)],fill=WH); d.pieslice([x-38,600,x+38,676],0,180,fill=WH); d.ellipse([x-22,300,x+22,344],fill=WH); d.ellipse([x+50,310,x+140,400],fill=(214,30,40)); T(im,(x+78,328,x+112,382),'1','ariblk.ttf',c=WH)
    return im
def lux():
    im=new(W,Ht,(9,8,11)); d=ImageDraw.Draw(im); g=((250,226,160),(176,126,52)); cx=1280
    for r,w in((240,10),(214,4)): d.ellipse([cx-r,360-r,cx+r,360+r],outline=(214,172,96),width=w)
    T(im,(cx-150,230,cx+150,490),'T','CASTELAR.TTF',c=g,sq=1.1); T(im,(560,660,2000,810),'TOPAL','CASTELAR.TTF',c=g,sp=.2,sq=1.1); T(im,(800,850,1760,910),'GÖZLÜK  •  SAAT  •  ALTIN ZİNCİR','GOTHIC.TTF',c=(224,206,170),sq=1.1); return im
def stencil():
    im=vgrad(W,Ht,(222,214,206),(196,188,182)); d=ImageDraw.Draw(im); d.polygon([(660,40),(900,330),(860,960),(660,1010),(450,950),(400,330)],fill=(150,146,150)); fig(im,'lean_t',655,1000,950)
    for i,s in enumerate(('GÖZLÜKSÜZ','SOKAĞA','ÇIKMAM!')): T(im,(1010,90+i*215,2010,270+i*215),s,'STENCIL.TTF',c=(36,32,44),al='l',sq=1.1)
    z=V(560,330); R(z,(10,10,550,320),(22,120,190),40,WH,12); dd=ImageDraw.Draw(z)
    for x in(80,300): dd.rounded_rectangle([x,60,x+180,160],28,outline=WH+(255,),width=20)
    dd.line([(255,95),(305,95)],fill=WH+(255,),width=18); T(z,(60,190,500,290),'TOPAL OPTİK','ariblk.ttf',c=WH); on(im,z,-8,(1900,600)); return im
# ---- upper half carpet wall / lower half radio
def radio():
    im=new(2048,2048); w,h=2048,1024; a=new(W,Ht,(236,232,222)); R(a,(0,0,W,70),(150,30,36)); R(a,(0,Ht-70,W,Ht),(150,30,36)); T(a,(90,130,1500,480),'TOPAL HALI','ROCKEB.TTF',c=(196,74,30),st=(8,WH),sh=(12,12,(110,40,20)),sq=1.3); T(a,(90,540,1500,660),'YIKAMA  •  TAMİR  •  KİRALAMA','FRADMCN.TTF',c=(40,36,48),sq=1.2); T(a,(90,720,1500,900),'555-3434','ariblk.ttf',c=(24,60,130),sq=1.2)
    ox,oy,ww,hh=1640,110,820,800; R(a,(ox-14,oy-14,ox+ww+14,oy+hh+14),INK); d=ImageDraw.Draw(a); C=((150,24,34),(236,206,150),(24,52,104),(206,104,36),(52,110,96)); d.rectangle([ox,oy,ox+ww,oy+hh],fill=C[0])
    for k in range(8): d.rectangle([ox+k*20,oy+k*20,ox+ww-k*20,oy+hh-k*20],outline=C[(k*2+1)%5],width=10)
    for i in range(3):
        for s,c in((110,1),(88,2),(62,3),(36,1),(16,0)): cx,cy=ox+ww/2+(i-1)*200,oy+hh/2; d.polygon([(cx-s,cy),(cx,cy-s*1.9),(cx+s,cy),(cx,cy+s*1.9)],fill=C[c])
    for y in range(oy,oy+hh,22): d.line([(ox-44,y),(ox-14,y)],fill=C[1],width=7); d.line([(ox+ww+14,y),(ox+ww+44,y)],fill=C[1],width=7)
    b=vgrad(W,Ht,(120,30,96),(60,16,84)); rays(b,1280,1150,40,(150,44,120),150); d=ImageDraw.Draw(b)
    for r,c in((640,INK),(620,(26,22,32)),(230,CYAN),(40,INK)): d.ellipse([1280-r,1120-r,1280+r,1120+r],fill=c)
    for r in range(270,600,26): d.ellipse([1280-r,1120-r,1280+r,1120+r],outline=(48,42,58),width=4)
    T(b,(120,60,1500,420),'topal','gta',c=WH,st=(16,INK),sh=(12,14,INK)); T(b,(1580,90,2440,390),'FM 34','ariblk.ttf',c=CYAN,st=(14,INK),sh=(12,14,INK)); T(b,(100,500,780,600),'MAHALLENİN SESİ','ariblk.ttf',c=WH,st=(7,INK)); T(b,(1780,500,2460,600),'7 / 24 CANLI','ariblk.ttf',c=WH,st=(7,INK))
    im.paste(wear(a,.9,25).resize((w,h)),(0,0)); im.paste(wear(sheets(b),.6,26).resize((w,h)),(0,h)); return im
# ---- sprunk boards -> topal gazoz
def soda():
    im=vgrad(W,Ht,(18,150,176),(120,226,230)); r=np.random.default_rng(6); m=Image.new('L',im.size); d=ImageDraw.Draw(m)
    for i in range(220): x,y,s=r.uniform(0,W),r.uniform(0,Ht),r.uniform(5,34); d.ellipse([x-s,y-s,x+s,y+s],outline=150,width=5); d.ellipse([x-s*.5,y-s*.6,x-s*.1,y-s*.2],fill=170)
    im.paste(new(W,Ht),(0,0),m); d=ImageDraw.Draw(im)
    for i in range(W//170+2): x=i*170-30; y=950+20*(i%2); d.ellipse([x-104,y-82,x+104,y+92],fill=(150,110,0)); d.ellipse([x-100,y-80,x+100,y+86],fill=(250,216,40)); d.ellipse([x-60,y-60,x+6,y-22],fill=(255,244,160))
    B=V(360,980); e=ImageDraw.Draw(B); s=[(130,60),(230,60),(236,250),(320,420),(330,900),(290,960),(70,960),(30,900),(40,420),(124,250)]; e.polygon(s,fill=INK+(255,)); e.polygon([(180+(x-180)*.90,510+(y-510)*.975) for x,y in s],fill=(30,150,96,255)); e.polygon([(80,440),(112,400),(104,900),(70,890)],fill=(150,236,190,255)); R(B,(118,20,242,92),(214,30,40),16,INK,9); R(B,(36,500,326,760),(250,248,240)); T(B,(56,540,306,650),'topal','gta',c=VIO,st=(6,INK)); T(B,(70,675,292,735),'GAZOZ','ariblk.ttf',c=INK); on(im,B,-13,(W-620,-30))
    T(im,(80,40,760,170),'Şşşşt! Buz gibi...','FORTE.TTF',c=WH,st=(8,(8,70,90)),al='l'); z=V(1860,760); T(z,(40,60,1480,470),'topal','gta',c=WH,st=(20,(8,70,90)),sh=(18,22,(8,70,90))); T(z,(500,490,1480,690),'GAZOZ','ariblk.ttf',c=(255,226,60),st=(16,(8,70,90)),sh=(10,14,(8,70,90)),sq=1.3); on(im,z,6,(60,90)); return im
def victim():
    a=np.array(new(W,Ht,(226,224,224))).astype('f4')*(1+.03*noise(W,Ht,9,31)[...,None]); im=Image.fromarray(a.clip(0,255).astype('u1')); T(im,(90,90,2470,680),'TOPAL','FRAHV.TTF',c=(22,20,26),sq=9); r=np.random.default_rng(12); m=Image.new('L',im.size); d=ImageDraw.Draw(m); cx,cy=1010,620
    for i in range(76): big=i<16; t=r.uniform(0,6.28); q=r.uniform(40,190) if big else r.uniform(200,460); s=r.uniform(30,105) if big else r.uniform(4,26); d.ellipse([cx+q*np.cos(t)-s,cy+q*np.sin(t)-s,cx+q*np.cos(t)+s,cy+q*np.sin(t)+s],fill=255)
    for x,l in((930,260),(1010,330),(1090,210)): d.line([(x,cy),(x,cy+l)],fill=255,width=26); d.ellipse([x-18,cy+l-18,x+18,cy+l+22],fill=255)
    m=m.filter(ImageFilter.GaussianBlur(9)).point(lambda v:max(0,min(255,(v-100)*6))); im.paste(grad(im.size,(150,50,220),(120,30,200)),(0,0),m); im.paste(new(W,Ht),(0,0),ImageChops.subtract(m,ImageChops.offset(m,9,11)).point(lambda v:v//2)); T(im,(1300,770,2470,900),'GİYEN PİŞMAN OLMAZ','GOTHICB.TTF',c=(22,20,26)); return im
def b5():
    im=new(1900,1024,(250,246,238)); dots(im,(206,170,236),140,38); fig(im,'uzi_t',560,1040,1010,halo=(14,INK)); T(im,(1060,80,1840,380),'topal','gta',c='cv',st=(16,INK),sh=(10,12,INK)); T(im,(1060,430,1840,620),'SOKAK','ariblk.ttf',c=INK,sq=1.5); T(im,(1060,640,1840,830),'GİYİM','ariblk.ttf',c=INK,sq=1.5); T(im,(1060,870,1840,950),'Ganton  •  Idlewood  •  Jefferson','GOTHICB.TTF',c=PUR); return im
def film():
    im=vgrad(W,Ht,(34,24,58),(150,60,60)); d=ImageDraw.Draw(im); d.ellipse([1500,150,2300,950],fill=(224,150,80)); r=np.random.default_rng(3); x=0
    while x<W: w=r.integers(90,240); h=r.integers(160,560); d.rectangle([x,980-h,x+w,Ht],fill=(28,16,44)); x+=w
    fig(im,'cops',1920,1010,900); a=np.array(im).astype('f4'); y,x=np.mgrid[0:Ht,0:W]; a*=(1-.75*np.clip((y/Ht-.82)/.18,0,1))[...,None]; im=Image.fromarray(a.astype('u1')); T(im,(70,60,1300,150),'BİR KOMİSER, BİR YAYINCI,','ROCKB.TTF',c=(250,236,206),al='l'); T(im,(70,175,1180,265),'TEK BİR DEVRİYE ARABASI','ROCKB.TTF',c=(250,236,206),al='l'); T(im,(60,320,1300,610),'topal','gta',c=((255,240,200),(236,160,70)),st=(12,INK)); T(im,(60,635,1300,830),'KOMİSERE KARŞI','ROCKEB.TTF',c=((255,240,200),(236,160,70)),st=(9,INK),sq=1.3); T(im,(70,890,1300,960),'BU YAZ TÜM SİNEMALARDA','GOTHICB.TTF',c=(250,120,110)); return im
bb('homies_2',2.7)(lambda:wear(sheets(tea()),.7,2)); bb('homies_1',2.)(lambda:wear(peel(tea(),5,.42,old=bmx()),1.,3)); bb('homies_1_128')(lambda:wear(peel(tea(),15,.5),1.,4))
bb('eris_3')(lambda:wear(sheets(bmx()),.6,7)); bb('eris_5')(lambda:wear(peel(bmx(),8,.42,old=tea()),1.,8)); bb('eris_1',2.8)(lambda:wear(sheets(moto()),.6,9)); bb('eris_2',3.2)(lambda:wear(sheets(rent()),.6,10)); bb('sunbillb03',3.1)(lambda:wear(sheets(clean()),.6,11))
bb('heat_02')(lambda:wear(sheets(shirt()),.5,12)); bb('heat_03',2.9)(lambda:wear(sheets(shirt(1)),.5,13)); bb('heat_01',2.7)(lambda:wear(sheets(shirt(0,0)),.5,14)); bb('heat_04',2.)(lambda:wear(peel(shirt(),18,.42,old=bmx()),1.,15))
bb('cokopops_1')(lambda:wear(sheets(pops()),.5,16)); bb('cokopops_2',2.)(lambda:wear(peel(pops(),21,.40,old=tea()),1.,17)); bb('bobo_2',3.1)(lambda:wear(sheets(bobo()),.5,18)); bb('bobo_3',2.9)(lambda:wear(peel(bobo(),23,.42,old=tea()),1.,19)); bb('bobobillboard1')(lambda:wear(peel(bobo(),29,.56),1.,20))
bb('prolaps01')(lambda:wear(sheets(prolaps()),.6,21)); bb('prolaps02')(lambda:wear(sheets(prolaps(1)),.7,22)); bb('didersachs01')(lambda:wear(lux(),.35,23,sat=1)); bb('ads003 copy')(lambda:wear(sheets(stencil()),.8,24)); tex('billbd1_lae',1024,1024,False,1.27)(radio)
bb('cj_sprunk_front2',3.)(lambda:wear(sheets(soda()),.5,27)); bb('sprunk_temp',2.9)(lambda:wear(soda(),.5,28)); bb('victim_bboard')(lambda:wear(sheets(victim()),.8,29)); bb('base5_1',2.1)(lambda:wear(b5(),.6,30)); bb('zombiegeddon')(lambda:wear(film(),.4,32,sat=1))
BILL=['homies_2','homies_1','homies_1_128','eris_3','eris_5','eris_1','eris_2','sunbillb03','heat_02','heat_03','heat_01','heat_04','cokopops_1','cokopops_2','bobo_2','bobo_3','bobobillboard1','prolaps01','prolaps02','didersachs01','ads003 copy','billbd1_lae','cj_sprunk_front2','sprunk_temp','victim_bboard','base5_1','zombiegeddon']
if __name__=='__main__': run(BILL,H+'/s_bill.png',cols=4,cw=480,ch=262)
