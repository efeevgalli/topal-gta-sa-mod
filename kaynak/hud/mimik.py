# -*- coding: utf-8 -*-
"""Topal portrait expressions, painted over pv/face.png in the same ink style. Coordinates: 4x zoom of crop (200,310)-(580,660)."""
import numpy as np, cv2, sys
from PIL import Image, ImageDraw, ImageFilter
X0,Y0,K=200,310,4; WZ,HZ=380*K,350*K; INK=(18,8,26)
FACE=Image.open('pv/face.png').convert('RGB')
def cr(P,n=14,closed=False):
    P=np.array(P,float); Q=np.vstack([P[-1],P,P[:2]]) if closed else np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]); o=[]
    for i in range(1,len(Q)-2):
        for t in np.linspace(0,1,n,endpoint=False): a,b,c,d=Q[i-1:i+3]; o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    if not closed: o.append(P[-1])
    return np.array(o)
def mask(pts,blur=1.6,n=1):
    m=Image.new('L',(WZ,HZ)); ImageDraw.Draw(m).polygon([tuple(p) for p in pts],fill=255); return np.array(m.filter(ImageFilter.GaussianBlur(blur))).astype('f4')/255
def stroke(P,w,blur=1.6):
    """tapered line through P, w = widths at those points"""
    C=cr(P); W=np.interp(np.linspace(0,1,len(C)),np.linspace(0,1,len(w)),w); T=np.gradient(C,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-6; N=np.stack([-T[:,1],T[:,0]],1); return mask(np.vstack([C+N*W[:,None]/2,(C-N*W[:,None]/2)[::-1]]),blur)
def on(a,m,c): m=m[...,None]; a[:]=a*(1-m)+np.array(c,'f4')*m
LA=[(160,428),(350,397),(535,371),(532,450),(520,525),(490,545),(250,572),(212,555),(183,490)]
LB=[(732,330),(950,292),(1166,256),(1150,340),(1128,425),(1090,448),(840,490),(800,478),(765,400)]
OUTER=[(78,340),(230,306),(545,281),(610,318),(660,318),(705,262),(1180,180),(1225,212),(1330,158),(1338,238),(1235,298),(1208,400),(1150,492),(820,554),(765,520),(690,398),(612,398),(590,520),(520,592),(230,636),(150,596),(96,430)]
big=np.array(FACE.crop((X0,Y0,X0+380,Y0+350)).resize((WZ,HZ),Image.BICUBIC)).astype('f4')
rim=np.clip(mask(OUTER,2)-np.maximum(mask(LA,1.6),mask(LB,1.6)),0,1)*np.clip((95-big.mean(2))/45,0,1)
def plate():
    """face without glasses, brows and eyes"""
    s=cv2.resize(big,(WZ//4,HZ//4),interpolation=cv2.INTER_AREA).astype('u1'); P=[OUTER,[(140,300),(165,205),(300,185),(540,195),(560,300)],[(700,270),(700,160),(900,75),(1100,75),(1180,120),(1190,200)]]
    m=np.zeros(s.shape[:2],'u1')
    for p in P: cv2.fillPoly(m,[np.array(p)//4],255)
    m=cv2.dilate(m,np.ones((5,5),'u1')); m[:, :24]=0; m[:60,308:]=0; r=cv2.inpaint(s,m,6,cv2.INPAINT_TELEA); r2=cv2.GaussianBlur(r,(0,0),5); k=cv2.GaussianBlur(m,(0,0),2)[...,None]/255.; r=r*(1-k)+r2*k; return cv2.resize(r.astype('f4'),(WZ,HZ),interpolation=cv2.INTER_CUBIC)
PL=plate()
SK,SH,DK=(240,170,122),(150,100,92),(112,68,78)
def eye(a,L,cx,cy,w,up,lo,gx=0,gy=0,tilt=-.16,iris=.30,slant=0,lit=1.):
    """up/lo: how far the lids are open, in units of w; slant>0: lid falls towards the nose (angry)"""
    s=1 if cx<700 else -1                                   # side of the nose
    f=lambda x,y:(cx+x*w,cy+x*w*tilt+y*w)
    U=[f(-.5,0),f(-.28,-up*.80+slant*(-.28*s)*.9),f(0,-up+0),f(.28,-up*.80+slant*(.28*s)*.9),f(.5,0)]; D=[f(-.5,0),f(-.25,lo*.8),f(0,lo),f(.25,lo*.8),f(.5,0)]
    clip=mask(L,1.6)
    if up+lo>.06:
        m=mask(np.vstack([cr(U),cr(D)[::-1]]),1.6)*clip; on(a,m,np.array((246,242,250))*lit)
        r=iris*w*.5; ix,iy=f(gx,gy-.02); c=lambda q,ox=0,oy=0:mask([(ix+ox+q*np.cos(t),iy+oy+q*np.sin(t)) for t in np.linspace(0,6.28,40)],1.6)*m
        on(a,c(r*1.12),INK); on(a,c(r*.86),(92,54,36)); on(a,c(r*.48),INK); on(a,c(r*.26,-r*.35,-r*.38),(255,255,255)); on(a,m*stroke([(x,y+w*.05) for x,y in U],[w*.05,w*.10,w*.12,w*.10,w*.05],4)*.45,DK)
        on(a,stroke(U,[w*.03,w*.10,w*.125,w*.11,w*.04])*clip,INK); on(a,stroke(D,[w*.02,w*.035,w*.04,w*.035,w*.02])*clip*.75,(70,34,44))
        on(a,stroke([(x,y-w*.15) for x,y in U[1:4]],[3,w*.04,3],2)*clip*.55,DK)
    else: return f
    return f
def shut(a,L,cx,cy,w,bend,tilt=-.16,crease=0):
    """closed eye: bend>0 relaxed (curves down), <0 squeezed"""
    f=lambda x,y:(cx+x*w,cy+x*w*tilt+y*w); clip=mask(L,1.6); s=1 if cx<700 else -1
    on(a,stroke([f(-.5,0),f(-.25,bend*.75),f(0,bend),f(.25,bend*.75),f(.5,0)],[w*.05,w*.11,w*.13,w*.11,w*.05])*clip,INK)
    if crease:
        for k in(-.16,.16): on(a,stroke([f(-.5*s,0),f(-.66*s,k*.5),f(-.82*s,k*1.2)],[w*.07,w*.06,4])*clip*.9,INK)
        on(a,stroke([f(-.36,-.17+bend),f(0,-.22+bend),f(.36,-.17+bend)],[4,w*.05,4],2.5)*clip*.6,DK)
BA=[(168,268),(250,222),(350,220),(440,228),(508,246)]; BB=[(735,206),(830,168),(930,128),(1040,118),(1146,140)]
def brows(a,din=0,dout=0,arch=0,w=58):
    """din/dout: how far the inner/outer ends drop"""
    for P,inner in((BA,1),(BB,0)):
        n=len(P); Q=[]
        for i,(x,y) in enumerate(P): t=i/(n-1); t=t if inner else 1-t; Q.append((x+(10 if inner else -10)*(din>20)*t,y+dout*(1-t)+din*t-arch*np.sin(np.pi*t)))
        W=[16,w*.85,w,w*.95,w*.62] if inner else [w*.62,w,w*1.05,w*.85,16]; on(a,stroke([(x+4,y+14) for x,y in Q],[v*1.05 for v in W],7)*.35,(96,62,48)); on(a,stroke(Q,W,2),INK)
def skin_mouth(a):
    p=[(508,985),(560,935),(640,905),(760,882),(880,888),(968,912),(1012,960),(1010,1040),(960,1078),(850,1084),(735,1084),(650,1092),(560,1070),(520,1030)]; m=mask(cr(p,8,True),9); xx=np.arange(WZ)[None,:,None]; g=np.clip((xx-560)/160,0,1); c=np.array((146,92,86),'f4')*(1-g)+np.array((226,150,108),'f4')*g; a[:]=a*(1-m[...,None])+c*m[...,None]
def mouth_pain(a):
    skin_mouth(a); f=lambda x,y:(768+x*212,982+x*212*-.13+y*100)
    O=[f(-1,-.18),f(-.55,-.52),f(0,-.42),f(.55,-.58),f(1,-.30),f(.93,.22),f(.5,.62),f(0,.60),f(-.5,.66),f(-.93,.28)]; C=cr(O,10,True); c=C.mean(0)
    on(a,mask(c+(C-c)*np.array((1.13,1.34)),3),(176,92,96)); on(a,mask(c+(C-c)*np.array((1.05,1.12)),2),INK); t=mask(c+(C-c)*np.array((.95,.84)),1.6); on(a,t,(246,240,246))
    for x in(-.66,-.33,0,.33,.66): on(a,stroke([f(x,-.8),f(x*1.02,.8)],[7,7])*t*.75,(90,66,96))
    on(a,stroke([f(-1,.02),f(-.5,.06),f(0,.07),f(.5,.02),f(1,-.04)],[9,11,12,11,9])*t,INK)
    on(a,t*stroke([f(-.95,-.45),f(0,-.5),f(.95,-.55)],[26,26,26],6)*.4,(120,90,130))
    for s in(-1,1): on(a,stroke([f(s*1.10,-.95),f(s*1.26,-.45),f(s*1.24,.12)],[4,13,4],2)*.75,(92,48,56))
def mouth_line(a,bend,w=.95,open_=0,lip=1.,dx=0,skew=0):
    skin_mouth(a); f=lambda x,y:(768+dx+x*190,975+x*190*-.13+y*100)
    on(a,mask(cr([f(-.62*w,bend*.55+.12),f(0,.10),f(.62*w,bend*.55+.12),f(.36,.52),f(0,.62),f(-.36,.52)],8,True),5),(206,120,112)); on(a,mask(cr([f(-.70*w,bend*.6-.04),f(-.3,-.30),f(0,-.24),f(.3,-.30),f(.70*w,bend*.6-.04),f(0,.06)],8,True),5),(160,88,92))
    P=[f(-1*w,bend-skew),f(-.5*w,bend*.28-skew*.4),f(0,0),f(.5*w,bend*.28+skew*.4),f(1*w,bend+skew)]
    if open_: on(a,mask(np.vstack([cr(P),cr([(x,y+open_*100*(1-((x-768-dx)/190/w)**2)) for x,y in P])[::-1]]),2),(54,18,34))
    on(a,stroke(P,[9,17,20,17,9],1.8),INK); on(a,stroke([f(-.3,.72),f(0,.78),f(.3,.72)],[3,10,3],3)*.5,(96,50,56))
def forehead(a,k=1.):                                       # frown lines between the brows
    on(a,stroke([(590,190),(602,232),(596,276)],[4,13,4],2)*.8*k,(120,62,58)); on(a,stroke([(660,176),(650,220),(660,262)],[4,13,4],2)*.8*k,(120,62,58))
EA,EB=(372,452,236),(948,386,262)
def face(name):
    a=PL.copy(); tA=[(80,300),(250,300),(335,420),(318,640),(80,640)]; on(a,mask(LA,2),SK); on(a,mask(LA,2)*mask(tA,9),SH); on(a,mask(LB,2),SK); rot=0; gray=0
    for L in(LA,LB): q=np.array(L[:3]); on(a,mask(L,2)*stroke([(x,y+12) for x,y in q],[34,38,34],7)*.55,(150,92,82))   # shadow of the rim
    if name in('normal','sol','sag','yarim','kapali'):
        brows(a)
        if name=='kapali': shut(a,LA,EA[0],EA[1]+14,EA[2],.12); shut(a,LB,EB[0],EB[1]+14,EB[2],.12)
        else:
            up,lo=(.17,.15) if name!='yarim' else (.02,.15); g=dict(sol=-.19,sag=.19).get(name,0); eye(a,LA,*EA,up,lo,g); eye(a,LB,*EB,up,lo,g)
    elif name=='aci':
        brows(a,din=34,dout=-16); forehead(a); shut(a,LA,EA[0]+6,EA[1]+12,EA[2]*.9,-.12,crease=1); shut(a,LB,EB[0]-6,EB[1]+12,EB[2]*.9,-.12,crease=1); mouth_pain(a)
    elif name in('gergin','gergin_kapali'):
        brows(a,din=32,dout=-22); forehead(a,.8)
        if name=='gergin': eye(a,LA,*EA,.13,.12,.20,0,iris=.26,slant=-.16); eye(a,LB,*EB,.13,.12,.20,0,iris=.26,slant=-.16)
        else: shut(a,LA,EA[0],EA[1]+8,EA[2],.04); shut(a,LB,EB[0],EB[1]+8,EB[2],.04)
        mouth_line(a,.20,.9)
    elif name=='yenildi':
        brows(a,din=-34,dout=18); shut(a,LA,EA[0],EA[1]+10,EA[2],.14); shut(a,LB,EB[0],EB[1]+10,EB[2],.14); mouth_line(a,.26,.72,.30); rot=-11; gray=1
    elif name=='yakalandi':
        brows(a,din=-8,dout=14,arch=-6); eye(a,LA,*EA,.03,.14,-.22,.03); eye(a,LB,*EB,.03,.14,-.22,.03); mouth_line(a,.10,.85,skew=.16)
    on(a,rim,INK)
    for L,q in((LA,((205,470),(262,410))),(LB,((800,398),(858,322)))): (x,y),(x2,y2)=q; on(a,mask(L,2)*stroke([(x,y+60),(x2,y2+14)],[10,16],2)*(0 if name=='aci' else .30),(255,255,255))
    o=FACE.copy(); z=Image.fromarray(a.clip(0,255).astype('u1')).resize((380,350),Image.LANCZOS); e=np.zeros((350,380),'f4'); e[8:-8,26:-26]=1; e=cv2.GaussianBlur(e,(0,0),3); o.paste(z,(X0,Y0),Image.fromarray((e*255).astype('u1')))
    if rot: o=o.rotate(rot,Image.BICUBIC,center=(385,560),fillcolor=(96,96,190))
    o=o.crop((62,38,702,678)).resize((770,770),Image.LANCZOS)
    if gray: n=np.array(o).astype('f4'); g=n.mean(2,keepdims=True); o=Image.fromarray(((n*.18+g*.82)*np.array((.80,.80,.94))).clip(0,255).astype('u1'))
    return o
NAMES='normal yarim kapali sol sag aci gergin gergin_kapali yenildi yakalandi'.split()
if __name__=='__main__':
    S=Image.new('RGB',(5*390,2*390+2*170),(34,28,44))
    for i,n in enumerate(NAMES): p=face(n); p.save(f'pv/mimik/{n}.png'); S.paste(p.resize((384,384),Image.LANCZOS),(i%5*390,i//5*560)); S.paste(p.resize((160,160),Image.LANCZOS),(i%5*390+110,i//5*560+390))
    S.save('pv/mimik/sheet.png')
