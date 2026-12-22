"""the marks: colour says whose it is, shape says what it is. One sheet with every picture -> tisr (txd with mip levels) + isgen.h"""
import struct,math,sys,numpy as np; from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
S=4; C=128*S; DARK=(20,10,36); WHITE=(255,255,255)
COL=dict(gold=(255,190,24),red=(242,44,52),blue=(38,128,255),green=(32,196,92),violet=(176,72,255),cyan=(38,214,232),grey=(226,226,236))
def E(a,lim=64):                                              # distance to the nearest False, up to lim pixels
    big=float(lim*lim); g=np.where(a,big,0).astype('float32'); 
    for ax in(1,0):
        o=g.copy()
        for k in range(1,lim):
            for s in(k,-k):
                t=np.full_like(g,big); 
                if ax: t[:,max(0,s):C+min(0,s)]=g[:,max(0,-s):C-max(0,s)]
                else: t[max(0,s):C+min(0,s)]=g[max(0,-s):C-max(0,s)]
                np.minimum(o,t+k*k,out=o)
        g=o
    return np.sqrt(g)
def M(): return Image.new('L',(C,C),0)
def poly(pts,r=0):                                            # rounded polygon in units of 0..128
    m=M(); d=ImageDraw.Draw(m); p=[(x*S,y*S) for x,y in pts]; d.polygon(p,fill=255)
    if r: k=int(r*S); m=grow(m,r)
    return m
def grow(m,u):                                                # round widening by u units
    a=np.asarray(m)>127; d=E(~a); return Image.fromarray((np.clip(u*S-d+.5,0,1)*255).astype('uint8'))
def shrink(m,u):
    a=np.asarray(m)>127; d=E(a); return Image.fromarray((np.clip(d-u*S+.5,0,1)*255).astype('uint8'))
def rnd(m,u): return grow(shrink(m,u),u)
def circ(cx,cy,r): m=M(); ImageDraw.Draw(m).ellipse([(cx-r)*S,(cy-r)*S,(cx+r)*S,(cy+r)*S],fill=255); return m
def box(x0,y0,x1,y1,r): m=M(); ImageDraw.Draw(m).rounded_rectangle([x0*S,y0*S,x1*S,y1*S],r*S,fill=255); return m
def add(*a):
    o=a[0]
    for b in a[1:]: o=ImageChops.lighter(o,b)
    return o
def sub(a,*b):
    for x in b: a=ImageChops.subtract(a,x)
    return a
def fill(im,m,c,c2=None):
    if c2:
        g=np.linspace(0,1,C)[:,None,None]; a=(np.array(c)[None,None]*(1-g)+np.array(c2)[None,None]*g).repeat(C,1).astype('uint8'); im.paste(Image.fromarray(a),(0,0),m)
    else: im.paste(Image.new('RGB',(C,C),c),(0,0),m)
def lum(c,k): return tuple(int(min(255,x*k)) if k<=1 else int(x+(255-x)*(k-1)) for x in c)
def badge(shape,col,glyph,gc=WHITE,rim=6,out=4.5):
    c=COL[col]; r=grow(shape,rim); o=grow(shape,rim+out); im=Image.new('RGB',(C,C),DARK); fill(im,r,WHITE); fill(im,shape,lum(c,1.22),lum(c,.80)); fill(im,sub(shape,Image.fromarray(np.roll(np.asarray(shape),-3*S,0))),lum(c,.62))
    if glyph is not None: fill(im,glyph,gc)
    a=o; im=im.convert('RGBA'); im.putalpha(a); return im
cx=64
def star(R,r,cy=66,n=5): return poly([(cx+(R if i%2==0 else r)*math.sin(i*math.pi/n),cy-(R if i%2==0 else r)*math.cos(i*math.pi/n)) for i in range(2*n)])
def car(k=1,cy=64):                                            # the front of a car
    t=lambda x,y:(cx+(x-64)*k,cy+(y-64)*k); b=add(poly([t(44,44),t(84,44),t(92,64),t(36,64)]),box(*t(32,60),*t(96,84),7*k),box(*t(36,80),*t(48,92),3*k),box(*t(80,80),*t(92,92),3*k))
    return sub(b,poly([t(48,49),t(80,49),t(85,61),t(43,61)]),circ(*t(43,71),4.6*k),circ(*t(85,71),4.6*k),box(*t(54,69),*t(74,74),2*k))
def person(k=1,cy=64):
    t=lambda x,y:(cx+(x-64)*k,cy+(y-64)*k); body=sub(box(*t(42,64),*t(86,112),20*k),box(0,cy+(90-64)*k,128,128,0)); return add(circ(*t(64,48),13*k),body)
tri=rnd(poly([(14,24),(114,24),(64,110)]),7)
shield=rnd(poly([(64,14),(106,26),(104,66),(90,92),(64,112),(38,92),(24,66),(22,26)]),4)
square=box(22,22,106,106,18)
dia=rnd(poly([(64,12),(116,64),(64,116),(12,64)]),8)
hexa=rnd(poly([(64+50*math.sin(i*math.pi/3),64-50*math.cos(i*math.pi/3)) for i in range(6)]),6)
skull=sub(add(circ(64,48,19),box(53,58,75,72,4)),circ(56.5,49,5.2),circ(71.5,49,5.2),box(58.6,65,60.6,74,0),box(63,65,65,74,0),box(67.4,65,69.4,74,0))
I=dict(
 git=badge(circ(64,64,46),'gold',add(sub(circ(64,64,29),circ(64,64,20)),circ(64,64,10)),DARK),
 dusman=badge(tri,'red',skull),
 darac=badge(square,'red',car(.98,64)),
 dost=badge(shield,'blue',person(.92,60)),
 arac=badge(square,'blue',car(.98,64)),
 esya=badge(dia,'green',sub(add(box(43,45,85,83,4)),box(43,55,85,58.5,0),box(59.5,58.5,68.5,67,0))),
 ek=badge(star(56,27),'violet',None),
 ekd=badge(tri,'violet',skull),
 basla=badge(hexa,'cyan',poly([(52,42),(86,64),(52,86)]),DARK),
 nokta=badge(circ(64,64,34),'grey',None))
if __name__=='__main__':
    N=list(I); W=Image.new('RGB',(150*len(N),420),(58,30,96)); d=ImageDraw.Draw(W); f=ImageFont.truetype('C:/Windows/Fonts/bahnschrift.ttf',18)
    for i,n in enumerate(N):
        a=I[n].resize((128,128),Image.LANCZOS); W.paste(a,(150*i+11,10),a); d.text((150*i+75,150),n,fill=WHITE,font=f,anchor='mm')
        x=150*i+10
        for s in(48,36,26,18,13): b=I[n].resize((s,s),Image.LANCZOS); W.paste(b,(x,200-s//2),b); x+=s-8 if s>30 else s+2
    m=Image.open('../harita/bizim.png').convert('RGB').crop((2450,2150,2750,2330)).resize((750,450)).crop((0,0,750,160))
    for k in(0,1): W.paste(m.crop((0,0,750,160)),(750*k,250))
    for i,n in enumerate(N):
        for j,s in enumerate((34,26,16)): b=I[n].resize((s,s),Image.LANCZOS); W.paste(b,(150*i+20+j*42,300-s//2),b); W.paste(b,(150*i+30+j*40,370-s//2),b)
    W.save('ikon.png')
