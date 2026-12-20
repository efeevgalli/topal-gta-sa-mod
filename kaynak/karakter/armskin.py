"""Realistic forearm picture: x = along the arm (metres S0..S1), y = once round the arm (0..1, .5 = outer side, larger = thumb side)."""
import numpy as np
from PIL import Image,ImageDraw,ImageFilter
def noise(r,w,h,cx,cy):
    "smooth noise, seamless round the arm, about -1..1"
    g=r.normal(0,1,(cy,cx)); g=np.concatenate([g]*3,0).astype('f4'); im=Image.fromarray(g).resize((w,3*h),Image.BICUBIC); a=np.array(im)[h:2*h]; return a/(a.std()+1e-6)
def blur(a,s):
    "gaussian, wraps round the arm, edge-repeated along it"
    k=max(int(np.ceil(3*s)),1); g=np.exp(-.5*(np.arange(-k,k+1)/s)**2); g/=g.sum(); a=a.astype('f4'); o=sum(np.roll(a,i,0)*c for i,c in zip(range(-k,k+1),g)); w=a.shape[1]; p=np.pad(o,((0,0),(k,k)),'edge'); return sum(p[:,i:i+w]*c for i,c in enumerate(g)).astype('f4')
def arm(w,h,base,S0,S1,EL,WR,q=4,seed=7):
    r=np.random.default_rng(seed); s=S0+(S1-S0)*(np.arange(w)+.5)/w; u=(np.arange(h)+.5)/h; mx=(S1-S0)/w; my=.235/h; Sg,U=np.meshgrid(s,u); an=(U-.5)*2*np.pi
    edge=np.clip((S1-.012-Sg)/.05,0,1)*np.clip((Sg-S0)/.02,0,1)
    outer=.5+.5*np.cos(an-.2)                       # 1 = sun side, 0 = pale inner side
    sk=np.ones((h,w,3))*base
    tint=lambda m,c:sk.__iadd__(m[...,None]*edge[...,None]*np.array(c,float))
    tint(outer-.5,(-12,-13,-13)); tint(noise(r,w,h,9,5),(1.7,-.5,-1.0)); tint(noise(r,w,h,26,13),(1.8,1.2,.8)); tint(noise(r,w,h,90,46),(1.6,1.5,1.5)); tint(noise(r,w,h,w//2,h//2),(1.9,1.9,1.9))
    el=np.exp(-((Sg-EL-.004)/.026)**2)*np.exp(-(np.abs(np.angle(np.exp(1j*(an+1.5))))/.75)**2); tint(el,(-5,-9,-9)); tint(el*np.sin(Sg*620+3.5*noise(r,w,h,14,9)),(-1.6,-2.2,-2.2))      # elbow: redder, wrinkled
    for k,a0,amp in((0,2.75,1.),(1,-2.5,.8),(2,3.3,.6),(3,.9,.45)):                   # veins, mostly inner side
        p=a0+.30*np.interp(s,np.linspace(S0,S1,9),r.normal(0,1,9)); dd=np.abs(np.angle(np.exp(1j*(an-p[None]))))*.036; v=np.exp(-(dd/.0020)**2)*np.interp(s,[EL-.02,EL+.05,WR-.01,WR+.03],[.1,1,1,.2])[None]; tint(blur(v,1.0)*amp,(-9,-3,2)); tint(np.exp(-((dd-.0030)/.0020)**2)*amp*.5*np.interp(s,[EL,WR],[1,1])[None],(3,3,2))
    for c in(WR-.030,WR-.021): tint(np.exp(-((Sg-c-.0012*noise(r,w,h,3,7))/.0011)**2)*(1-outer)**1.5,(-20,-21,-20))     # wrist creases
    # freckles / pores
    for _ in range(34):
        x,y=r.uniform(0,w),r.uniform(0,h); d2=((np.arange(w)-x)**2)[None]+((np.abs(np.arange(h)-y))[:,None])**2; tint(np.exp(-d2/(2*r.uniform(.7,1.2)**2))*r.uniform(.3,.8),(-26,-30,-28))
    # ---- hair
    W,H=w*q,h*q; dens_s=lambda x:np.interp(x,[S0,EL-.05,EL-.01,EL+.04,EL+.10,WR-.08,WR-.045,WR-.022,WR-.010],[.05,.12,.30,.75,1,.92,.66,.40,.28]); ang=lambda y:np.angle(np.exp(1j*((y-.5)*2*np.pi-.15)))
    def dens(x,y): a=abs(ang(y)); return dens_s(x)*(np.exp(-(a/1.45)**4)+.05)
    cl=noise(r,w,h,30,16); fl=noise(r,w,h,8,5); hair=np.zeros((H,W),'f4'); shade=np.zeros((H,W),'f4'); col=np.zeros((H,W,3),'f4'); n=0
    pal=np.array([(38,27,20),(52,37,27),(74,52,36),(30,22,18)],float)
    for lay in range(9):
        L=Image.new('L',(W,H),0); D=ImageDraw.Draw(L)
        for _ in range(1250):
            x0,y0=r.uniform(S0,S1),r.random(); i,j=min(int((x0-S0)/mx),w-1),min(int(y0*h),h-1)
            if r.random()>dens(x0,y0)*np.clip(.80+.28*cl[j,i],.25,1.25): continue
            n+=1; a=ang(y0); ln=r.gamma(9,.0017)*np.interp(x0,[EL-.04,EL+.06,WR-.03,WR+.03],[.65,1,.85,.5]); th=np.radians(26+16*np.cos(a)+11*fl[j,i]+r.normal(0,8)); cv=r.normal(.35,.30); q_=min(dens(x0,y0)*1.5,1); thin=r.random()<.86-.14*q_; pk=(r.uniform(55,110) if thin else r.uniform(105,165))*(.45+.55*q_)
            x,y=(x0-S0)/mx*q,y0*H; m=10; p=[(x,y)]
            for k in range(m): t=th+cv*(k/m-.3); x+=np.cos(t)*ln/m/mx*q; y-=np.sin(t)*ln/m/my*q; p.append((x,y))
            for k in range(m):
                e=int(pk*(1-(k/m)**2*.85)); wd=(2 if thin else 3) if k<m*.6 else (1 if thin else 2)
                for of in(0,H,-H): D.line([(p[k][0],p[k][1]+of),(p[k+1][0],p[k+1][1]+of)],fill=e,width=wd)
        a=np.array(L,'f4')/255; a=blur(a,.75); c=pal[lay%4]; col=col*(1-a[...,None])+c*a[...,None]; hair=1-(1-hair)*(1-a); sh=np.roll(a,(3,2),(0,1)); shade=1-(1-shade)*(1-.55*sh)
    dn=lambda a:np.array(Image.fromarray(a.astype('f4')).resize((w,h),Image.BOX)); A=dn(hair)[...,None]; C=np.dstack([dn(col[...,k]) for k in range(3)]); sh=blur(dn(shade),.8)[...,None]; soft=blur(A[...,0],5)[...,None]
    out=sk*(1-.20*sh-.10*soft); out=out*(1-A)+C; print('arm hairs',n,'mean cover %.3f max %.2f'%(A.mean(),A.max())); return out.clip(0,255)
