# -*- coding: utf-8 -*-
"""muzzle flash pictures: left half a side flame, right half the star seen along the barrel"""
import numpy as np; from PIL import Image
n=128; yy,xx=np.mgrid[:n,:n]; X=(xx+.5)/n; Y=(yy+.5)/n*2-1
def noise(seed,k=5):
    r=np.random.default_rng(seed); o=np.zeros((n,n))
    for i in range(k): c=2**(i+2); a=r.random((c+1,c+1)); im=np.array(Image.fromarray((a*255).astype('u1')).resize((n,n),Image.BICUBIC))/255.; o+=(im-.5)/2**i
    return o
def ramp(t,cols):
    t=t.clip(0,1); p=np.linspace(0,1,len(cols)); return np.stack([np.interp(t,p,[c[i] for c in cols]) for i in range(3)],-1)
def flash(name,cols,seed,style='alev',spikes=6,fat=1.):
    R=noise(seed); 
    if style=='alev': w=(.10+.62*np.sin(np.pi*X.clip(0,1)**.62)*(1-X*.35))*fat; d=np.abs(Y+R*.30*X)/w.clip(.02); s=(1-d).clip(0,1)*(1-X**3); s*=(.80+.75*R)
    elif style=='isin': w=(.05+.26*(1-X)**1.5)*fat; d=np.abs(Y)/w; s=np.exp(-d*d*1.4)*(1-X)**.55*1.25; s+=np.exp(-(np.abs(Y)-.42*X)**2*160)*(1-X)**1.3*.55
    elif style=='halka': s=np.exp(-np.abs(Y)**2*9/(.2+X))*(1-X)**.7*(.6+.4*np.cos(X*26))
    else: s=np.zeros((n,n)); r=np.random.default_rng(seed); 
    if style=='kivilcim':
        for i in range(38): a=r.uniform(-.75,.75); l=r.uniform(.35,1.); q=np.abs(Y-a*X)/(.018+.05*(1-X/l).clip(0,1)); s=np.maximum(s,np.exp(-q*q)*(1-X/l).clip(0,1)**.35)
        s=np.maximum(s,np.exp(-(Y*Y*6+X*X*18))*1.3)
    edge=np.minimum(1,(1-np.abs(Y))*8)*np.minimum(1,(1-X)*10); s=(s*edge*1.35).clip(0,1); side=np.dstack([ramp(s,cols),(s**.75*1.25).clip(0,1)])
    x,y=X*2-1,Y; r_=np.hypot(x,y); a=np.arctan2(y,x); R2=noise(seed+50); k=np.abs(np.cos(a*spikes/2+R2*.7))**6; l=(.30+.62*k*(.8+.5*R2))*fat; st=(1-r_/l.clip(.05)).clip(0,1)**.8+np.exp(-r_**2*26); st=(st*np.minimum(1,(1-r_).clip(0)*8)).clip(0,1); star=np.dstack([ramp(st,cols),(st**.8*1.2).clip(0,1)])
    Image.fromarray((np.hstack([side,star])*255).astype('u1'),'RGBA').save(f'tx/fl_{name}.png')
W=(1,1,1)
MOR=[(.18,.03,.5),(.52,.16,1),(.86,.55,1),W]; CYN=[(.0,.2,.45),(.05,.65,.95),(.6,.97,1),W]; ALT=[(.6,.12,.0),(1,.45,.05),(1,.82,.3),(1,1,.92)]; KIR=[(.45,.02,.02),(1,.18,.08),(1,.66,.3),(1,.98,.9)]; BAL=[(.6,.28,0),(1,.66,.05),(1,.9,.35),W]; YES=[(.03,.3,.05),(.25,.9,.2),(.8,1,.5),W]; BAK=[(.35,.08,.02),(.95,.36,.10),(1,.75,.4),W]; TUR=[(0,.25,.35),(.05,.75,.75),(.95,.85,.5),W]
FL=dict(colt45=(MOR,'isin',4,1.),silenced=(CYN,'halka',3,.5),desert_eagle=(BAK,'alev',5,1.2),chromegun=(MOR,'kivilcim',9,1.1),sawnoff=(ALT,'kivilcim',11,1.2),shotgspa=(KIR,'alev',8,1.2),micro_uzi=(BAL,'isin',6,.9),tec9=(YES,'isin',5,.9),mp5lng=(CYN,'alev',6,.8),ak47=(TUR,'alev',8,1.),m4=(MOR,'alev',6,1.),cuntgun=(ALT,'alev',7,1.3),sniper=(CYN,'isin',8,1.5),minigun=(MOR,'kivilcim',10,1.))
if __name__=='__main__':
    for i,(k,(c,s,sp,f)) in enumerate(FL.items()): flash(k,c,i*7+1,s,sp,f)
    o=Image.new('RGB',(4*260,4*132),(40,44,50))
    for i,k in enumerate(FL): im=Image.open(f'tx/fl_{k}.png'); o.paste(im,(i%4*260,i//4*132),im)
    o.save('tx/_flash.png')
