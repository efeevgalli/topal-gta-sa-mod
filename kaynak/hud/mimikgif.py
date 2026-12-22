# -*- coding: utf-8 -*-
import hud, numpy as np; from hud import *; from mimik import NAMES; from PIL import ImageFont
FC={n:Image.open(f'pv/mimik/{n}.png') for n in NAMES}; real=hud.disc; RED=((255,60,60),(255,86,170)); NRM=(CY,VI); P1=((255,45,60),(40,120,255)); P2=P1[::-1]; GR=((150,150,170),(84,84,110)); BU=((60,130,255),(30,60,190))
R=72; cache={}
def ring(L,l,r):
    n=np.array(L).astype('f4'); yy,xx=np.mgrid[:n.shape[0],:n.shape[1]]; c=n.shape[0]/2-.5; q=np.hypot(xx-c,yy-c)/U; t=np.clip(((xx-c)*.94+(yy-c)*.34)/U/24+.5,0,1)[...,None]; k=(np.clip((q-62.4)*U+.5,0,1)*np.clip((66.5-q)*U+.5,0,1))[...,None]; n[...,:3]=n[...,:3]*(1-k)+(np.array(l)*(1-t)+np.array(r)*t)*k; return Image.fromarray(n.clip(0,255).astype('u1'))
def tint(im,l,r,k):
    n=np.array(im).astype('f4'); t=np.linspace(0,1,n.shape[1])[None,:,None]; c=(np.array(l)*(1-t)+np.array(r)*t)/255.; return Image.fromarray((n*(1-k+k*c*1.25)).clip(0,255).astype('u1'))
def portrait(n,fr,low=False,flash=0,pol=None):
    key=(n,fr,low,flash,pol)
    if key not in cache:
        im=FC[n]; im=hurt(im) if low else im
        if flash: im=tint(im,(255,70,70),(255,70,70),flash)
        if pol: im=tint(im,*pol,.42)
        L=Image.new('RGBA',(u(2*R),u(2*R))); real(L,R,R,60,im,*fr); L=ring(L,*pol) if pol else L; cache[key]=L.resize((192,192),Image.LANCZOS)
    return cache[key]
hud.disc=lambda *a,**k:None; BX=(1860,24,2540,384); base={}
def scene(hp,stars,low,money='$1.453.268',night=False):
    k=(round(hp,3),stars,low)
    if k not in base: base[k]=comp('shots/nohud.png',draw('13:30',money,hp,.65 if not low else 0,('30','150'),'ak47',stars,None,low)).crop(BX)
    return base[k].copy()
T=[]; cx,cy=2416-BX[0],136-BX[1]; F=ImageFont.truetype('C:/Windows/Fonts/bahnschrift.ttf',30)
def add(txt,hp,stars,low,n,fr,dx=0,dy=0,flash=0,pol=None,dead=False):
    s=scene(hp,stars,low); p=portrait(n,fr,low and not dead,flash,pol); s.paste(p,(int(cx-96+dx),int(cy-96+dy)),p); o=Image.new('RGB',(680,420),(22,14,36)); o.paste(s,(0,0)); ImageDraw.Draw(o).text((340,390),txt,font=F,fill=(235,228,250),anchor='mm'); T.append(o)
def blink(i,at,n,cl,half='yarim'): return {at:half,at+1:cl,at+2:cl,at+3:half}.get(i,n)
SHK=[(5,-3),(-6,3),(4,2),(-3,-2),(2,1),(-1,0)]
for i in range(62): n=blink(i,14,'normal','kapali'); n=blink(i,56,n,'kapali'); n='sol' if 26<=i<36 else 'sag' if 37<=i<47 else n; add('Normal: göz kırpar, arada etrafa bakar',.80,None,False,n,NRM)
for i in range(34):
    h=.80-.2*min(1,i/4); d=SHK[i] if i<6 else (0,0); add('Hasar alınca: yüzünü buruşturur, portre sarsılır',h,None,False,'aci' if i<15 else 'normal',RED if i<4 else NRM,*d,flash=.7 if i<3 else .35 if i<5 else 0)
for i in range(56): p=P1 if i//5%2==0 else P2; add('Polis peşindeyken: gergin, kırmızı-mavi çerçeve',.6,3,False,blink(i,30,'gergin','gergin_kapali','gergin_kapali'),p,pol=p)
for i in range(30): add('Can azalınca: kırmızı portre (eskisi gibi)',.18,None,True,blink(i,14,'normal','kapali'),RED)
for i in range(34): add('Ölünce: renk gider, gözler kapanır',0,None,True,'yenildi',GR,dead=True)
for i in range(34): add('Yakalanınca: bezgin bakış, mavi çerçeve',.6,None,False,'yakalandi',BU)
pal=Image.new('RGB',(680*3,420*2)); 
for k,i in enumerate((2,63,100,170,200,230)): pal.paste(T[i],(k%3*680,k//3*420))
D='KULLANICI/Desktop/topal/'; pal.save('z.png'); q=pal.quantize(255,method=Image.MEDIANCUT); G=[t.quantize(palette=q,dither=Image.Dither.FLOYDSTEINBERG if False else Image.Dither.NONE) for t in T]; G[0].save(D+'topal_portre_onizleme.gif',save_all=True,append_images=G[1:],duration=50,loop=0,optimize=False)
S=Image.new('RGB',(6*330+30,430),(22,14,36)); d=ImageDraw.Draw(S)
for k,(t,a) in enumerate((('Normal',('normal',NRM)),('Göz kırpma',('kapali',NRM)),('Hasar',('aci',NRM)),('Polis',('gergin',P1,False,0,P1)),('Ölünce',('yenildi',GR)),('Yakalanınca',('yakalandi',BU)))):
    hi=Image.new('RGBA',(u(2*R),u(2*R))); im=FC[a[0]]; im=tint(im,*P1,.42) if k==3 else im; real(hi,R,R,60,im,*a[1]); hi=ring(hi,*P1) if k==3 else hi; hi=hi.resize((330,330),Image.LANCZOS); S.paste(hi,(15+k*330,20),hi); d.text((180+k*330,385),t,font=ImageFont.truetype('C:/Windows/Fonts/bahnschrift.ttf',36),fill=(235,228,250),anchor='mm')
S.save(D+'topal_portre_ifadeler.png'); print(len(T),'frames')
