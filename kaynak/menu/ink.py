import sys,ast,numpy as np,cv2; from PIL import Image; from art import *; from concurrent.futures import ProcessPoolExecutor
def rd(n,p): a=cv2.imread(f'{H}/rn/{n}_{p}.png',-1); return cv2.cvtColor(a,cv2.COLOR_BGRA2RGBA).astype('f4')/(65535 if a.dtype==np.uint16 else 255)
ss=lambda x,a,b:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
ell=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1))
INK=np.array((20,10,28),'f4')
def ink(n,s,lw=1.0,lo=True):
    alb,lit,nor,dep,ide=[rd(n,p) for p in('alb','lit','nor','dep','id')]; h,w=alb.shape[:2]; g=np.round(ide[...,0]*32).astype(int); pid=np.round(ide[...,1]*255).astype(int); kd=np.round(ide[...,2]*10).astype(int); gnd=kd==10; obj=(alb[...,3]>.5)&~gnd
    # flatten textures into painted areas
    a8=(alb[...,:3]*255).astype('u1'); sm=cv2.resize(a8,(w//2,h//2),interpolation=cv2.INTER_AREA); sm=cv2.pyrMeanShiftFiltering(sm,9,16); sm=cv2.bilateralFilter(sm,9,22,7); fl=cv2.resize(sm,(w,h),interpolation=cv2.INTER_CUBIC).astype('f4')
    hsv=cv2.cvtColor((fl/255).astype('f4'),cv2.COLOR_RGB2HSV); hsv[...,1]=np.clip(hsv[...,1]*1.22,0,1); hsv[...,2]=np.clip(hsv[...,2]**.80*1.08,0,1); fl=cv2.cvtColor(hsv,cv2.COLOR_HSV2RGB)*255
    L=lit[...,0]; m=obj.astype('f4'); B=lambda a,k:cv2.GaussianBlur(a*m,(0,0),k)/np.maximum(cv2.GaussianBlur(m,(0,0),k),1e-3); L=np.where(obj,cv2.medianBlur((B(L,4)*255).astype('u1'),15).astype('f4')/255,L)
    mid=ss(L,.20,.235)[...,None]; hi=ss(L,.60,.64)[...,None]; top=ss(L,.93,.95)[...,None]; tint=np.array(s.get('shade',(.40,.34,.56)),'f4'); warm=np.array(s.get('warm',(1.10,1.04,.96)),'f4')
    c=fl*tint*(1-mid)+mid*((1-hi)*fl*(tint*.42+.46)+hi*fl*warm); car=((kd==6)|(kd==7)|(kd==8))[...,None]; c=c+car*top*28+(~car)*top*9
    # sky sheen bands on car paint from the view normal
    ny=nor[...,1]*2-1; sheen=(ss(ny,.52,.55)-ss(ny,.74,.77))[...,None]*(kd==6)[...,None]; c=c*(1-.30*sheen)+np.array(s['sky'][0],'f4')*.30*sheen; gl=(kd==9)[...,None]; c=np.where(gl,np.array(s['sky'][0],'f4')*.62+np.array(s['sky'][1],'f4')*.22,c)
    # lines
    D=np.where(obj,dep[...,0],0)
    def sh(a,d,ax):
        b=np.roll(a,d,ax); b[(slice(0,d),slice(None))[::1 if ax==0 else -1]]=a[(slice(0,d),slice(None))[::1 if ax==0 else -1]]; return b
    def jump(a,d): return np.maximum(np.abs(a-sh(a,d,0)),np.abs(a-sh(a,d,1)))
    sil=(obj!=sh(obj,2,0))|(obj!=sh(obj,2,1)); grp=(jump(g,2)>0)&(obj|sh(obj,2,0)|sh(obj,2,1)); rel=jump(D,2)/np.maximum(D,.02); hair=obj&(fl.mean(2)<62)&(kd==2); dis=(rel>s.get('dz',.020))&obj&~hair
    N=nor[...,:3]*2-1; nd=1-np.minimum((N*sh(N,2,0)).sum(2),(N*sh(N,2,1)).sum(2)); cre=(nd>.55)&obj&(kd!=2); part=(jump(pid,2)>0)&obj&(kd==2)
    k=lw; dil=lambda e,r:cv2.GaussianBlur(cv2.dilate(e.astype('u1')*255,ell(max(1,int(round(r*k))))),(0,0),1.6).astype('f4')/255; dark=np.clip(1.25-B(L,30),.45,1.25); dark=np.where(obj,dark,.9)
    thin=np.maximum.reduce([dil(sil|grp,8),dil(dis|part,4),dil(cre,2)*.9]); thick=np.maximum(dil(sil|grp,15),dil(dis|part,8)); ln=thin*(1-ss(dark,.6,1.1))+thick*ss(dark,.6,1.1)
    gr=cv2.cvtColor((alb[...,:3]).astype('f4'),cv2.COLOR_RGB2GRAY); d=cv2.GaussianBlur(gr,(0,0),4.5)-cv2.GaussianBlur(gr,(0,0),11); tx=ss(-d,.030,.050)*(kd==2)*cv2.erode(obj.astype('u1'),ell(9))*.75; ln=np.maximum(ln,tx); ln=ln[...,None]
    bg=np.array(backdrop(s['bg'],*s['sky'],seed=s.get('seed',3),hor=s.get('hor',1380))).astype('f4')
    if s['ground'] is not None:
        gc=np.array(s['ground'],'f4'); G2=gc*(.55+.45*ss(cv2.GaussianBlur(np.where(gnd,L,.65),(0,0),3),.25,.45))[...,None]; bg=np.where(gnd[...,None],G2,bg); e=cv2.GaussianBlur(gnd.astype('f4'),(0,0),2)
    o=np.where(obj[...,None],c,bg); o=o*(1-ln)+INK*ln; o=Image.fromarray(o.clip(0,255).astype('u1')).resize((1920,1080),Image.LANCZOS)
    if lo: o=Image.fromarray(np.array(o)); lg=logo(s.get('lw',430)); x,y=s.get('lp',(120,1080-lg.height-138)); o.paste(lg,(x,y),lg)
    o.save(f'{H}/pv/{n}.png'); return n
def specs():
    t=open(H+'/scenes.py').read(); i=t.index('SC={'); j=t.index('def build('); j=t.index('def boxg('); ns=dict(T=lambda *a,**k:0,C=lambda *a,**k:0); pre=t[t.index('PUR='):t.index('def rz')]; exec(pre+t[t.index('def B('):j],ns); return ns['SC']
if __name__=='__main__':
    SC=specs(); ns=sys.argv[1:] or list(SC)
    with ProcessPoolExecutor(min(4,len(ns))) as ex: print(list(ex.map(ink,ns,[SC[n] for n in ns])))
