# -*- coding: utf-8 -*-
"""new pictures for smoke, fire, sparks, blood, cases, aim marks; everything drawn from noise and formulas"""
import numpy as np,struct,sys,os; from PIL import Image,ImageDraw,ImageFilter
import cv2; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=['CALISMA']
G='D:/SteamLibrary/steamapps/common/Grand Theft Auto San Andreas/models/'; os.makedirs(H+'/kur/fx',exist_ok=True)
def nz(n,seed,b=2.,lo=2,ani=1.):
    r=np.random.default_rng(seed); f=np.fft.fft2(r.normal(size=(n,n))); fx=np.fft.fftfreq(n)[None,:]*n*ani; fy=np.fft.fftfreq(n)[:,None]*n; k=np.hypot(fx,fy); a=np.real(np.fft.ifft2(f*np.where(k>=lo,1/np.maximum(k,1)**(b/1.+.0),0))); return a/a.std()
def grid(n): y,x=np.mgrid[:n,:n]; return (x+.5)/n*2-1,(y+.5)/n*2-1
def warp(a,dx,dy): n=a.shape[0]; y,x=np.mgrid[:n,:n].astype('f4'); return cv2.remap(a.astype('f4'),(x+dx).astype('f4'),(y+dy).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
def ss(x,a,b): t=((x-a)/(b-a)).clip(0,1); return t*t*(3-2*t)
def save(n,rgb,a): im=Image.fromarray((np.dstack([np.broadcast_to(rgb,a.shape+(3,)),a]).clip(0,1)*255+.5).astype('u1')); im.save(f'{H}/tx/e_{n}.png'); T[n]=im
T={}
def puff(n,seed,name,tint=(1,1,1),amb=.55,dens=1.,sx=1.,edge=.95,up=0.):
    # little balls piled up, lit from the upper left
    r=np.random.default_rng(seed); x,y=grid(n); h=np.zeros((n,n)); 
    for i in range(46):
        a=r.random()*6.28; d=.56*np.sqrt(r.random()); cx,cy=np.cos(a)*d*sx,np.sin(a)*d+up; R=r.uniform(.16,.36)*(1-.35*d); q=R*R-(x-cx)**2-(y-cy)**2; h=np.maximum(h,np.sqrt(q.clip(0))*1.0+(q>0)*.16*(1-d))
    w=nz(n,seed+1,2.2,2)*n*.030; h=warp(h,w,nz(n,seed+2,2.2,2)*n*.030); f=h+.050*nz(n,seed+3,1.9,4)*(h>.02); f=cv2.GaussianBlur(f.astype('f4'),(0,0),n/34); g=cv2.GaussianBlur((h+.075*nz(n,seed+6,1.7,5)).astype('f4'),(0,0),n/70)
    gy,gx=np.gradient(f*n*.30); nn=np.sqrt(gx*gx+gy*gy+1); L=(gx*.42+gy*.72+.62)/nn; gy,gx=np.gradient(g*n*.10); L=L+.45*(gx*.42+gy*.72); L=(amb+(1-amb)*L*1.15).clip(.25,1.); rad=np.hypot(x,y+0*up); a=ss(f+.05*nz(n,seed+4,1.9,3),.02,.46)*dens; a*=1-ss(rad,edge-.45,edge); save(name,L[...,None]*np.array(tint),a.clip(0,1))
puff(128,3,'bullethitsmoke',(1,1,1),.55,.92); puff(128,11,'bullethitsmoke1',(1,1,1),.62,.95); puff(128,21,'smokeII_3',(1,1,1),.6,.62); puff(128,31,'smoke',(1,1,1),.66,.55); puff(128,41,'collisionsmoke',(1,.98,.95),.55,.80,1.05)
for n_,s_ in(('smoke5',51),('smoke4',61)):       # these two carry no transparency: dark is empty
    puff(128,s_,n_,(1,1,1),.55,.62); a=np.array(T[n_]).astype('f4')/255; T[n_]=Image.fromarray((np.dstack([a[...,:3]*a[...,3:]*.62,np.ones(a.shape[:2])])*255).astype('u1'))
def fire(n,seed,name):
    x,y=grid(n); r=np.hypot(x,y); w=nz(n,seed,1.6,2)*.13; w2=nz(n,seed+5,1.2,5)*.06; t=(1-(r+w+w2)/.88).clip(0,1); ridge=1-np.abs(nz(n,seed+9,1.5,3))*.55; t=(t*(.72+.5*ridge)).clip(0,1); C=np.array([(.30,.02,.05),(.72,.10,.04),(1,.36,.04),(1,.70,.16),(1,.94,.62),(1,1,.95)]); p=np.array([0,.18,.38,.60,.82,1.]); rgb=np.stack([np.interp(t,p,C[:,i]) for i in range(3)],-1); save(name,rgb,ss(t,.02,.30)*(1-ss(r,.80,.98)))
fire(128,7,'fireball6')
def ring(name,n=128):
    x,y=grid(n); r=np.hypot(x,y); a=np.exp(-((r-.80)/.045)**2)+.45*np.exp(-((r-.68)/.12)**2)*(r<.82); a*=(.86+.16*nz(n,77,1.4,4)); save(name,np.ones((n,n,3)),(a*(1-ss(r,.92,.99))).clip(0,1))
ring('tp_halka')
def streak(name,n=64):
    x,y=grid(n); a=np.exp(-(x/.16)**2)*np.exp(-(np.abs(y)/.72)**3)+.9*np.exp(-(x*x+y*y)/.05); save(name,np.ones((n,n,3)),a.clip(0,1)*(1-ss(np.abs(y),.86,.99))*(1-ss(np.abs(x),.7,.98)))
streak('tp_kivilcim')
def star(name,n=128):
    x,y=grid(n); r=np.hypot(x,y); s=lambda u,v:np.exp(-np.abs(u)/.022)*np.exp(-(np.abs(v)/.55)**1.5); d=.7071; a=s(x,y)+s(y,x)+.55*(np.exp(-np.abs(x*d+y*d)/.016)*np.exp(-(np.abs(x*d-y*d)/.33)**1.5)+np.exp(-np.abs(x*d-y*d)/.016)*np.exp(-(np.abs(x*d+y*d)/.33)**1.5))+np.exp(-(r/.15)**2)*1.2+.25*np.exp(-(r/.38)**2); save(name,np.ones((n,n,3)),(a*(1-ss(r,.8,.98))).clip(0,1))
star('waterspark_16'); star('tp_yildiz')
def drops(name,n=128,seed=5):
    r=np.random.default_rng(seed); x,y=grid(n); h=np.zeros((n,n))
    for i in range(26):
        a=r.random()*6.28; d=.10+.66*r.random()**1.3; R=.15*(1-d)+.028+.02*r.random(); cx,cy=np.cos(a)*d,np.sin(a)*d; u=(x-cx)*np.cos(a)+(y-cy)*np.sin(a); v=-(x-cx)*np.sin(a)+(y-cy)*np.cos(a); h=np.maximum(h,1-np.sqrt((u/(R*1.9))**2+(v/R)**2))
    h=np.maximum(h,1-np.hypot(x,y)/.27); a=ss(h,.0,.22); gy,gx=np.gradient(cv2.GaussianBlur(h.clip(0,1).astype('f4'),(0,0),2)); L=.72-gx*3.2-gy*5; sp=np.exp(-((L-1.02)/.10)**2)*.6; rgb=np.dstack([L.clip(.35,1.1)+sp,L.clip(.35,1)*.95+sp,L.clip(.35,1)*.95+sp]); save(name,rgb,a)
drops('tp_kan')
def shell(name='gunshell',n=64):
    K=8; im=Image.new('RGBA',(n*K,n*K),(0,0,0,0)); a=np.zeros((n*K,n*K,4),'f4'); y,x=np.mgrid[:n*K,:n*K]/(n*K)*2-1
    def seg(x0,x1,r0,r1,c):
        t=((x-x0)/(x1-x0)); r=r0+(r1-r0)*t; m=(x>=x0)&(x<=x1)&(np.abs(y)<=r); q=(y/np.maximum(r,1e-3)); L=.34+.9*np.exp(-((q+.42)/.26)**2)+.32*np.exp(-((q-.62)/.2)**2)*.6; a[m]=np.dstack([L*c[0],L*c[1],L*c[2],np.ones_like(L)])[m]
    seg(-.88,-.78,.36,.36,(.95,.68,.22)); seg(-.78,-.72,.27,.27,(.55,.36,.1)); seg(-.72,-.30,.33,.33,(.98,.72,.26)); seg(-.30,-.10,.335,.335,(.55,.22,.95)); seg(-.10,.52,.33,.33,(.98,.72,.26)); seg(.52,.68,.33,.23,(.90,.62,.2)); seg(.68,.88,.23,.23,(.80,.5,.16)); T[name]=Image.fromarray((a.clip(0,1)*255).astype('u1')).resize((n,n),Image.LANCZOS)
shell()
def shard(name,seed,n=64):
    r=np.random.default_rng(seed); K=6; k=r.integers(5,8); an=np.sort(r.random(k))*6.28; P=[(n*K*(.5+.46*np.cos(a)*r.uniform(.45,1)),n*K*(.5+.46*np.sin(a)*r.uniform(.45,1))) for a in an]; m=Image.new('L',(n*K,)*2); ImageDraw.Draw(m).polygon(P,fill=255); c=np.array(m,'f4')/255; e=cv2.erode(c,np.ones((K*4,K*4))); t=.42+.06*nz(n*K,seed,1.,8); x,y=grid(n*K); L=t+.25*(x*.5-y)*.5+(c-e)*.45; rgb=np.dstack([L*1.02,L*.98,L*1.06]); T[name]=Image.fromarray((np.dstack([rgb,c]).clip(0,1)*255).astype('u1')).resize((n,n),Image.LANCZOS)
for i in range(5): shard(f'cardebris_0{i+1}',90+i)
# aim marks and the pool on the ground
def canvas(n=128,K=6): im=Image.new('RGBA',(n*K,n*K),(255,255,255,0)); return im,ImageDraw.Draw(im),n*K
def tgt():
    im,d,s=canvas(); c=s/2
    for a in range(4): d.arc((s*.06,s*.06,s*.94,s*.94),a*90+20,a*90+70,fill=(255,255,255,255),width=int(s*.055)); 
    for a in range(4): q=np.radians(a*90); u=np.array((np.cos(q),np.sin(q))); v=np.array((-u[1],u[0])); p=lambda r,w:tuple(c+u*r*s+v*w*s); d.polygon([p(.30,-.018),p(.47,-.040),p(.47,.040),p(.30,.018)],fill=(255,255,255,255))
    T['target256']=im.resize((128,128),Image.LANCZOS)
    for nm,c1,c2 in(('lockon',(60,235,255),(176,90,255)),('lockonFire',(255,70,80),(255,190,60))):
        im,d,s=canvas(); c=s/2
        for a in range(4): d.arc((s*.10,s*.10,s*.90,s*.90),a*90+12,a*90+78,fill=(*c1,255),width=int(s*.05)); d.arc((s*.22,s*.22,s*.78,s*.78),a*90+57,a*90+123,fill=(*c2,235),width=int(s*.030))
        for a in range(4): q=np.radians(a*90); u=np.array((np.cos(q),np.sin(q))); v=np.array((-u[1],u[0])); p=lambda r,w:tuple(c+u*r*s+v*w*s); d.polygon([p(.30,0),p(.48,-.06),p(.48,.06)],fill=(*c1,255))
        T[nm]=im.resize((128,128),Image.LANCZOS)
tgt()
def pool(n=128):
    x,y=grid(n); r=np.random.default_rng(12); h=.56-np.hypot(x,y)+.05*nz(n,14,1.8,2)
    for i in range(16): a=r.random()*6.28; d=.60+.28*r.random(); R=.03+.06*r.random(); h=np.maximum(h,R-np.hypot(x-np.cos(a)*d,y-np.sin(a)*d))
    a=ss(h,.0,.035); gy,gx=np.gradient(cv2.GaussianBlur(np.minimum(h,.10).astype('f4'),(0,0),2.2)*30); sp=ss(-(gx+gy*1.4),.18,.55); c=np.array((.40,.02,.03))*(1.1-.5*ss(h,0,.3))[...,None]+sp[...,None]*np.array((.55,.35,.38)); save('bloodpool_64',c,a*.94)
pool()
if __name__=='__main__':
    from txdlib import textures,decode; ck=lambda t,d:struct.pack('<III',t,len(d),0x1803FFFF)+d
    def raw(n,im): a=np.array(im.convert('RGBA')); e=a[...,3]==0; m=a[~e][:,:3].mean(0) if (~e).any() else 0; a[e,:3]=m; d=a[...,[2,1,0,3]].tobytes(); st=struct.pack('<II',9,0x1102)+n.encode().ljust(32,b'\0')+b''.ljust(32,b'\0')+struct.pack('<IIHHBBBB',0x0500,21,*im.size,32,1,4,1)+struct.pack('<I',len(d))+d; return ck(0x15,ck(1,st)+ck(3,b''))
    used=set()
    for f,extra in(('effectsPC.txd',[k for k in T if k.startswith('tp_')]),('particle.txd',[])):
        b=open(G+f,'rb').read(); _,sz,_=struct.unpack_from('<III',b,0); o=12; out=[]; names=[]
        while o<12+sz:
            t,s,v=struct.unpack_from('<III',b,o); c=b[o:o+12+s]
            if t==0x15: n=c[12+12+8:12+12+40].split(b'\0')[0].decode(); names.append(n); k=n if n in T else next((q for q in T if q.lower()==n.lower()),None); out.append(raw(n,T[k]) if k else c); used|={k} if k else set()
            o+=12+s
        out+=[raw(n,T[n]) for n in extra]; used|=set(extra); body=ck(1,struct.pack('<HH',len(out),2))+b''.join(out)+ck(3,b''); d=ck(0x16,body); open(f'{H}/kur/fx/{f}','wb').write(d); L=list(textures(d)); print(f,len(names),'->',len(L),len(d),[t['name'] for t in L][-4:])
    print('unused',set(T)-used); K=list(T); o=Image.new('RGB',(9*134,-(-len(K)//9)*150),(58,66,78)); dr=ImageDraw.Draw(o)
    for i,k in enumerate(K): im=T[k].resize((128,128)); o.paste(im,(i%9*134+3,i//9*150+18),im); dr.text((i%9*134+3,i//9*150+3),k,fill=(255,255,0))
    o.save(H+'/rn/efres.png')
