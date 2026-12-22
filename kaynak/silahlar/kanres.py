# -*- coding: utf-8 -*-
"""blood pictures of the add-on: one 512x512 sheet (tkan) + asi/kanfont.h. Drawn from noise and formulas; the colour is in the picture, the add-on only darkens it at night"""
import numpy as np,cv2,sys; from PIL import Image,ImageDraw
def nz(h,w,seed,b=2.,lo=2):
    n=max(h,w); r=np.random.default_rng(seed); f=np.fft.fft2(r.normal(size=(n,n))); k=np.hypot(np.fft.fftfreq(n)[None,:]*n,np.fft.fftfreq(n)[:,None]*n); a=np.real(np.fft.ifft2(f*np.where(k>=lo,1/np.maximum(k,1)**b,0))); return (a/a.std())[:h,:w]
def ss(x,a,b): t=((x-a)/(b-a)).clip(0,1); return t*t*(3-2*t)
def grid(h,w): y,x=np.mgrid[:h,:w].astype('f4'); return x+.5,y+.5
K=3; W=512; A=np.zeros((W,W,4),'f4'); IC=[]
def put(n,x,y,rgb,a):
    h,w=a.shape[0]//K,a.shape[1]//K; p=np.dstack([rgb*a[...,None],a]); p=cv2.resize(p.astype('f4'),(w,h),interpolation=cv2.INTER_AREA); q=p[...,:3]/np.maximum(p[...,3:],1e-3); A[y:y+h,x:x+w,:3]=q.clip(0,1); A[y:y+h,x:x+w,3]=p[...,3]; IC.append((n,x,y,w,h))
def wet(h,seed,deep=1.,thick=10):
    """height field -> colour and cover: thick blood is dark and has a shine on its rim"""
    H_,W_=h.shape; a=ss(h,0,1.4*K); f=cv2.GaussianBlur(np.minimum(h,thick*K).astype('f4'),(0,0),1.5*K); gy,gx=np.gradient(f); L=-(gx*.5+gy*.85); t=ss(h,0,thick*K); base=np.array((.50,.025,.03))*(1-t[...,None])+np.array((.27,.008,.016))*t[...,None]; base=base*(1+.10*nz(H_,W_,seed+9,1.4,3))[...,None]; sp=ss(L,.55,1.05)*(1-ss(L,1.05,1.5)*.6); return (base*(1+.16*L[...,None].clip(-1,1))+sp[...,None]*np.array((.24,.11,.12))*deep).clip(0,1),a
def blobs(h,w,seed,n,core,reach,drip=0,squash=1.,cx=.5,cy=.5,rays=9):
    """distance-like field (in pixels, inside > 0) of a splash: a core, rays with drops at the end, small dots"""
    r=np.random.default_rng(seed); h*=K; w*=K; x,y=grid(h,w); X=cx*w; Y=cy*h; S=min(h,w)/2; d=np.full((h,w),-99.,'f4')
    def disc(px,py,R): nonlocal d; d=np.maximum(d,R-np.hypot(x-px,(y-py)/squash))
    def rod(ax,ay,bx,by,r0,r1):
        nonlocal d; ux,uy=bx-ax,by-ay; L=max(ux*ux+uy*uy,1e-3); t=(((x-ax)*ux+(y-ay)*uy)/L).clip(0,1); d=np.maximum(d,(r0+(r1-r0)*t)-np.hypot(x-ax-ux*t,y-ay-uy*t))
    for i in range(7): a=r.random()*6.283; q=core*S*.55*r.random(); disc(X+np.cos(a)*q,Y+np.sin(a)*q,core*S*r.uniform(.35,.75))
    for i in range(rays): a=(i+r.random()*.8)*6.283/rays; q=S*r.uniform(core*1.1,reach); c_,s_=np.cos(a),np.sin(a)*squash; rod(X+c_*core*S*.5,Y+s_*core*S*.5,X+c_*q,Y+s_*q,core*S*r.uniform(.10,.22),S*.006); disc(X+c_*q,Y+s_*q,S*r.uniform(.020,.05))
    for i in range(n): a=r.random()*6.283; q=S*(core+(reach*1.0-core)*r.random()**.8); disc(X+np.cos(a)*q,Y+np.sin(a)*q*squash,S*r.uniform(.006,.035)*(1.3-q/S*.8))
    for i in range(drip): px=X+S*r.uniform(-.55,.55)*core*1.7; L=S*r.uniform(.5,1.55); e=min(Y+L,h-6*K); R=S*r.uniform(.016,.034); rod(px,Y,px+S*r.uniform(-.02,.02),e,R*1.2,R*.7); disc(px,e,R*1.5)
    w1=nz(h,w,seed+1,1.6,5)*1.1*K; return d+w1*np.exp(-((d/(6*K))**2)),x,y
def splat(nm,x,y,w,h,seed,**k): d,_,_=blobs(h,w,seed,**k); c,a=wet(d,seed); X,Y=grid(h*K,w*K); e=np.minimum.reduce([X,Y,w*K-X,h*K-Y]); put(nm,x,y,c,a*ss(e,1*K,4*K))
splat('S0',0,0,160,160,3,n=70,core=.36,reach=.93,rays=13); splat('S1',160,0,160,160,14,n=90,core=.25,reach=.93,rays=17); splat('S2',320,0,160,160,29,n=110,core=.15,reach=.94,rays=9)
splat('W0',0,160,160,224,41,n=80,core=.34,reach=.92,rays=14,drip=9,cy=.36); splat('W1',160,160,160,224,57,n=100,core=.24,reach=.92,rays=15,drip=7,cy=.36)
# a throw in one direction: starts at the left, thins out to the right
def cast(n,x0,y0,w,h,seed):
    r=np.random.default_rng(seed); x,y=grid(h*K,w*K); d=np.full((h*K,w*K),-99.,'f4')
    for i in range(120):
        t=r.random()**1.25; px=(20+t*(w-34))*K; py=(h/2+(r.normal()*.17*h*(.35+t)))*K; R=(1.2+5.8*(1-t)**1.6*r.random()+.8*r.random())*K; L=R*(1.4+3.2*r.random()*(.4+t)); d=np.maximum(d,R*(1-np.sqrt(((x-px)/L)**2+((y-py)/R)**2)))
    d+=nz(h*K,w*K,seed+1,1.6,5)*.6*K*np.exp(-((d/(5*K))**2)); c,a=wet(d,seed,thick=6); e=np.minimum.reduce([x,y,w*K-x,h*K-y]); put(n,x0,y0,c,a*ss(e,K,3*K))
cast('AT0',320,160,192,72,71); cast('AT1',320,232,192,72,88)
def pool(n,x0,y0,w,seed):
    x,y=grid(w*K,w*K); S=w*K/2; r=np.random.default_rng(seed); q=np.hypot(x-S,y-S); an=np.arctan2(y-S,x-S); d=S*(.74+.07*np.sin(3*an+1)+.05*np.sin(5*an+2.4))-q+nz(w*K,w*K,seed,1.9,2)*S*.05
    for i in range(12): a=r.random()*6.28; k=S*r.uniform(.80,.93); d=np.maximum(d,S*r.uniform(.015,.05)-np.hypot(x-S-np.cos(a)*k,y-S-np.sin(a)*k))
    c,a=wet(d,seed,.9,14); g=ss(np.sin((x*.7+y)/S*2.2+nz(w*K,w*K,seed+4,2.2,1)*.7),.86,1.)*ss(d,6*K,18*K); put(n,x0,y0,(c+g[...,None]*np.array((.22,.16,.17))).clip(0,1),a*.96)
pool('GOL',320,304,160,12)
def wound(n,x0,y0,w,seed,holes,spread,soak):
    """soaked cloth with torn holes: goes onto the body"""
    r=np.random.default_rng(seed); x,y=grid(w*K,w*K); S=w*K/2; q=np.hypot(x-S,y-S); s=(soak*S-q)/S+nz(w*K,w*K,seed,1.7,2)*.10; a=ss(s,0,.22)*.90; c=np.array((.36,.012,.02))*(1.1-.45*ss(s,.1,.6))[...,None]; h=np.full((w*K,w*K),-9.,'f4')
    for i in range(holes): t=r.random()*6.28; k=spread*S*np.sqrt(r.random())*(i>0); R=S*r.uniform(.075,.13)*(1.2 if i==0 else 1); h=np.maximum(h,(R-np.hypot(x-S-np.cos(t)*k,y-S-np.sin(t)*k)))
    h=h+nz(w*K,w*K,seed+2,1.2,6)*S*.022; hole=ss(h,-.02*S,.03*S); rim=ss(h,-.09*S,-.01*S)*(1-hole); gy,gx=np.gradient(cv2.GaussianBlur(hole.astype('f4'),(0,0),1.5*K)); c=c*(1-rim[...,None])+np.array((.62,.09,.08))*rim[...,None]; c=c*(1-hole[...,None])+np.array((.10,.0,.006))*hole[...,None]; c+=((gy*.8+gx*.4)*K*3).clip(0,1)[...,None]*np.array((.5,.2,.2)); a=np.maximum(a,np.maximum(hole,rim*.95))*(1-ss(q/S,.86,.98)); put(n,x0,y0,c.clip(0,1),a)
wound('Y0',0,384,64,5,1,0,.66); wound('Y1',64,384,64,8,1,0,.80); wound('Y2',128,384,96,21,9,.55,.90)
def cap(n,x0,y0,w,seed):
    """a limb seen from the cut: skin, fat, muscle in bundles, bone with marrow"""
    x,y=grid(w*K,w*K); S=w*K/2; an=np.arctan2(y-S,x-S); q=np.hypot(x-S,y-S)/S+nz(w*K,w*K,seed,1.6,2)*.018; rag=.90+.05*np.sin(an*7+1)+.035*np.sin(an*13+2); a=1-ss(q,rag-.02,rag+.02)
    m=nz(w*K,w*K,seed+1,1.0,6); u=(x-S)/S; v=(y-S)/S; cell=np.full_like(u,9.); r=np.random.default_rng(seed+3); P=[(np.cos(t)*k,np.sin(t)*k) for t,k in zip(np.linspace(0,6.28,8)[:-1]+r.random(7)*.4,r.uniform(.42,.62,7))]; D=np.sort(np.stack([np.hypot(u-a_,v-b_) for a_,b_ in P]),0); seam=ss(D[1]-D[0],.0,.05)
    c=np.array((.50,.035,.045))*(.80+.20*seam+.10*m)[...,None]; fat=ss(q,.76,.80)*(1-ss(q,.85,.88)); c=c*(1-fat[...,None]*.55)+np.array((.80,.52,.30))*fat[...,None]*.55; sk=ss(q,.86,.90); c=c*(1-sk[...,None])+np.array((.33,.02,.03))*sk[...,None]
    b=np.hypot(u+.05,v-.04); bone=1-ss(b,.24,.265); mar=1-ss(b,.11,.15); L=.86+.18*(-(u+.05)*.6-(v-.04)*.9)/.25; c=c*(1-bone[...,None])+(np.array((.92,.86,.74))*L[...,None])*bone[...,None]; c=c*(1-mar[...,None])+np.array((.45,.10,.08))*mar[...,None]; ed=np.exp(-((b-.275)/.03)**2); c*=1-.5*ed[...,None]
    sp=ss(nz(w*K,w*K,seed+7,1.3,5),1.5,2.2)*(q<.82); c+=sp[...,None]*np.array((.4,.28,.28)); put(n,x0,y0,c.clip(0,1),a)
cap('KES',224,384,96,33)
def drop(n,x0,y0,w,h):
    x,y=grid(h*K,w*K); S=w*K/2; t=y/(h*K); R=S*.86*np.where(t<.5,np.sqrt((t/.5).clip(0,1))*(.35+.65*(t/.5)),1) if h>w else S*.80; cy=h*K-S; d=np.where(y>cy,S*.80-np.hypot(x-S,y-cy),S*.80*(y/cy).clip(0,1)**1.3-np.abs(x-S)); c,a=wet(d,3,1.1,6); put(n,x0,y0,c*1.12,a)
drop('DAM',480,0,24,24); drop('IZI',480,32,24,80)
def mist(n,x0,y0,w,seed):
    x,y=grid(w*K,w*K); S=w*K/2; q=np.hypot(x-S,y-S)/S; f=nz(w*K,w*K,seed,1.7,2); a=(1-ss(q+.16*f,.10,.92))*.62*(1-ss(q,.80,.98)); r=np.random.default_rng(seed); 
    for i in range(110): t=r.random()*6.28; k=S*.88*r.random()**.7; R=S*r.uniform(.008,.030); a=np.maximum(a,.95*ss(R-np.hypot(x-S-np.cos(t)*k,y-S-np.sin(t)*k),-1,K))
    put(n,x0,y0,np.array((.46,.03,.04))*(1+.10*f)[...,None].clip(.6,1.3),a)
mist('BUG',0,416+32,64,61)
def chunk(n,x0,y0,w,seed):
    r=np.random.default_rng(seed); x,y=grid(w*K,w*K); S=w*K/2; an=np.arctan2(y-S,x-S); R=S*(.62+sum(r.uniform(.05,.13)*np.sin(k*an+r.random()*6) for k in(2,3,5))); d=R-np.hypot(x-S,(y-S)*r.uniform(1,1.35)); h=np.sqrt(d.clip(0)/S)*S*.9+nz(w*K,w*K,seed+2,1.3,4)*K*.9; gy,gx=np.gradient(cv2.GaussianBlur(h.astype('f4'),(0,0),1.2*K)); L=.70-(gx*.35+gy*.6); c=np.array((.60,.07,.075))*L[...,None].clip(.25,1.4)+ss(L,1.05,1.4)[...,None]*np.array((.5,.35,.35)); put(n,x0,y0,c.clip(0,1),ss(d,0,1.5*K))
for i in range(3): chunk(f'PAR{i}',320+48*i,468,40,70+i)
im=(A.clip(0,1)*255+.5).astype('u1'); m=im[...,3]==0; im[m,:3]=(70,4,6); T=Image.fromarray(im)
if __name__=='__main__':
    T.save('rn/tkan.png'); open('asi/kanfont.h','w').write('/* made by kanres.py */\nenum{'+','.join('K_'+n for n,*_ in IC)+'};\nstatic const short kp[][4]={'+','.join('{%d,%d,%d,%d}'%v[1:] for v in IC)+'};\n')
    o=Image.new('RGBA',(1024,512),(150,150,146,255)); o.alpha_composite(T,(0,0)); o.paste((60,66,80,255),(512,0,1024,512)); o.alpha_composite(T,(512,0)); o.convert('RGB').save('rn/tkan_on.png'); print(len(IC),IC)
