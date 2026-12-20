"""Backdrops and the logo, drawn flat like the original loading pictures."""
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.dirname(H))
import numpy as np,cv2; from PIL import Image,ImageDraw,ImageFilter; from txdlib import textures,decode
G='D:/SteamLibrary/steamapps/common/Grand Theft Auto San Andreas'; _b=open(G+'/models/fonts.txd','rb').read(); FT={t['name']:decode(_b,t).getchannel('A') for t in textures(_b)}
LOW={c:(9+(11+i)//16,(11+i)%16) for i,c in enumerate('abcdefghijklmnopqrstuvwxyz')}
def glyphs(txt,font='font1',h=400,gap=.10,space=.45):
    f=FT[font]; w0=f.width//16; h0=f.width*40/512; k=10; G_=[]
    for ch in txt:
        if ch==' ': G_.append(None); continue
        r,c=LOW[ch] if font=='font1' else divmod(ord(ch)-32,16); g=f.crop((c*w0,int(r*h0),(c+1)*w0,int((r+1)*h0))).resize((w0*k,int(h0*k)),Image.BICUBIC).filter(ImageFilter.GaussianBlur(4.5)).point(lambda v:max(0,min(255,int((v-112)*9)))); b=g.getbbox(); G_.append(g.crop((b[0],0,b[2],g.height)))
    sp=int(w0*k*space); gp=int(w0*k*gap); W=sum(sp if g is None else g.width+gp for g in G_); o=Image.new('L',(W,int(h0*k))); x=0
    for g in G_:
        if g is None: x+=sp
        else: o.paste(g,(x,0),g); x+=g.width+gp
    if h is None: return o if font=='font1' else o.crop(o.getbbox())
    o=o.crop(o.getbbox()); return o.resize((max(1,int(o.width*h/o.height)),h),Image.LANCZOS)
def grow(L,r): return Image.fromarray(cv2.dilate(np.array(L),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1))))
def grad(sz,a,b,ang=0): w,h=sz; t=np.linspace(0,1,w)[None].repeat(h,0); return Image.fromarray((np.array(a)*(1-t[...,None])+np.array(b)*t[...,None]).astype('u1'))
CYAN,VIO=(72,214,240),(176,66,232)
def logo(W=1200,sub='San Andreas'):
    """grand / theft / topal + gothic San Andreas, each row with its own black edge"""
    out=Image.new('RGBA',(1700,1500)); blk=Image.new('RGBA',out.size,(12,7,18,255)); wh=Image.new('RGBA',out.size,(255,255,255,255)); y=40
    for t,x,dy in(('grand',150,262),('theft',270,262),('topal',170,262)):
        g=glyphs(t,h=None,gap=.16); m=Image.new('L',out.size); m.paste(g,(x,y),g); out.paste(blk,(0,0),grow(m,19)); fillc=wh
        if t=='topal': fillc=Image.new('RGBA',out.size); fillc.paste(grad(g.size,CYAN,VIO).convert('RGBA'),(x,y))
        out.paste(fillc,(0,0),m); y+=dy
    if sub:
        sa=glyphs(sub,'font2',h=None,gap=.03,space=.30); sa=sa.resize((1130,int(sa.height*1130/sa.width*1.12)),Image.LANCZOS); m=Image.new('L',out.size); m.paste(sa,(60,y-25),sa); out.paste(wh,(0,0),grow(m,27)); out.paste(blk,(0,0),grow(m,17)); out.paste(wh,(0,0),m)
    out=out.crop(out.getbbox()); return out.resize((W,int(out.height*W/out.width)),Image.LANCZOS)
def sky(a,b,w=3840,h=2160):
    t=np.linspace(0,1,h)[:,None,None]**1.1; im=(np.array(b)*(1-t)+np.array(a)*t)*np.ones((1,w,1)); r=np.random.default_rng(2); n=cv2.resize(r.normal(0,1,(h//6,w//6)).astype('f4'),(w,h)); return Image.fromarray((im+n[...,None]*1.6).clip(0,255).astype('u1'))
mix=lambda a,b,t:tuple(int(x*(1-t)+y*t) for x,y in zip(a,b))
def palm(D,x,y,s,c,r):
    lean=r.uniform(-.16,.16); P=[(x+lean*s*t**2,y-s*t) for t in np.linspace(0,1,14)]
    for i in range(13): D.line([P[i],P[i+1]],fill=c,width=max(3,int(s*.026*(1.25-.6*i/13))))
    hx,hy=P[-1]
    for k in range(11):
        a=np.radians(-200+k*22+r.uniform(-7,7)); L=s*r.uniform(.30,.40); pts=[]; N=12
        for t in np.linspace(0,1,N): pts.append((hx+np.cos(a)*L*t,hy+np.sin(a)*L*t*.95+L*.50*t**2.4))
        for i in range(1,N-1):
            (x0,y0),(x1,y1)=pts[i],pts[i+1]; dx,dy=x1-x0,y1-y0; l=np.hypot(dx,dy)+1e-6; nx,ny=-dy/l,dx/l; f=L*.12*np.sin(np.pi*(i/N)**.7)
            for sgn in(1,-1): D.polygon([(x0,y0),(x1,y1),(x1+nx*f*sgn+dx*.9,y1+ny*f*sgn+dy*.9+f*.35)],fill=c)
def pole(D,x,y,s,c):
    D.line([(x,y),(x,y-s)],fill=c,width=int(s*.028)); 
    for q,w in((.93,.20),(.80,.15)): D.line([(x-s*w,y-s*q),(x+s*w,y-s*q)],fill=c,width=int(s*.018)); [D.rectangle([x+s*w*e-6,y-s*q-s*.04,x+s*w*e+6,y-s*q],fill=c) for e in(-.95,-.5,.5,.95)]
    return [(x+s*w*e,y-s*q-s*.04) for q,w in((.93,.20),(.80,.15)) for e in(-.95,.95)]
def wires(D,A,B,c,sag=60):
    for (x0,y0),(x1,y1) in zip(A,B): D.line([(x0+(x1-x0)*t,y0+(y1-y0)*t+sag*4*t*(1-t)) for t in np.linspace(0,1,24)],fill=c,width=5)
def backdrop(kind,a,b,seed=1,hor=1380):
    im=sky(a,b); D=ImageDraw.Draw(im); r=np.random.default_rng(seed); W,HH=im.size; c1=mix(a,b,.45); c2=mix(a,b,.80); c3=mix(b,(30,10,50),.22)
    def blocks(y,lo,hi,c,step):
        x=-60
        while x<W:
            w=r.integers(*step); h=r.integers(lo,hi); D.rectangle([x,y-h,x+w,HH],fill=c); k=r.random()
            if k<.25: D.polygon([(x,y-h),(x+w/2,y-h-w*.35),(x+w,y-h)],fill=c)
            elif k<.5: D.rectangle([x+w*.25,y-h-50,x+w*.7,y-h],fill=c)
            elif k<.65: D.line([(x+w/2,y-h),(x+w/2,y-h-190)],fill=c,width=10)
            x+=w+r.integers(-10,30)
    if kind=='city':
        blocks(hor,260,900,c1,(120,300)); blocks(hor,90,330,c2,(240,520)); p=[pole(D,x,hor+60,s,c3) for x,s in((-260,900),(760,820),(2850,900),(4100,980))]; [wires(D,p[i],p[i+1],c3) for i in(0,1,2)]
        for x,s in((330,760),(1800,620),(3350,820)): palm(D,x,hor+40,s,c3,r)
    elif kind=='palms':
        D.ellipse([2350,260,3250,1160],fill=mix(a,(255,255,255),.55)); blocks(1750,120,520,c1,(160,420))
        for x,s,c in((250,1250,c2),(900,900,c1),(3100,1050,c1),(3560,1500,c2),(2560,760,c1),(1400,720,c1)): palm(D,x,2300,s*1.15,c,r)
    elif kind=='hills':
        x=np.linspace(0,W,80)
        for f,y0,c in((1.,1150,c1),(1.7,1450,c2)): D.polygon([(0,HH)]+[(q,y0-260*np.sin(q/W*3.1*f+f)-90*np.sin(q/W*9*f)) for q in x]+[(W,HH)],fill=c)
    elif kind=='plain':
        D.polygon([(W*.58,0),(W,0),(W,HH),(W*.40,HH)],fill=mix(a,b,.55)); 
    elif kind=='room':
        D.rectangle([0,0,W,HH],fill=mix(b,a,.25)); 
        for x in range(0,W,480): D.rectangle([x,0,x+10,HH],fill=mix(b,a,.12))
        D.rounded_rectangle([1330,90,2330,690],60,outline=(72,214,240),width=26); D.rounded_rectangle([1380,140,2280,640],40,outline=mix(b,(72,214,240),.35),width=14); g=glyphs('topal',h=215); im.paste(grad(g.size,CYAN,VIO),(1830-g.width//2,285),g); D.rectangle([300,420,1150,450],fill=mix(a,b,.2)); [D.rectangle([340+i*86,420-hh,340+i*86+62,420],fill=c) for i,(hh,c) in enumerate(((150,(176,66,232)),(190,(72,214,240)),(120,(240,120,170)),(170,(120,90,210)),(140,(250,200,120)),(180,(72,150,220)),(130,(176,66,232))))]
    elif kind=='night':
        for y0,lo,hi,c,step in((2200,700,1500,c1,(220,420)),(2200,300,1050,c2,(260,520))):
            x=-40
            while x<W:
                w=r.integers(*step); hh=r.integers(lo,hi); D.rectangle([x,y0-hh,x+w,HH],fill=c); warm=mix(c,(255,226,150),.80); cool=mix(c,(90,220,245),.55)
                for wy in range(int(y0-hh)+36,HH,62):
                    for wx in range(int(x)+26,int(x+w)-34,54):
                        if r.random()<.20: D.rectangle([wx,wy,wx+22,wy+30],fill=warm if r.random()<.75 else cool)
                x+=w+r.integers(4,30)
    return im
