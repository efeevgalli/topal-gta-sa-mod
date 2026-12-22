# -*- coding: utf-8 -*-
"""the rooms of the house: same floor plan and seats (scenes of the story play here), new surfaces, new furniture, new light"""
import sahne as SA,numpy as np,io,contextlib
_e=open('ev.py',encoding='utf8').read(); exec(_e[:_e.index('W0,WS,E0,F0')]); from sahne import model,rot,YER
from kes import *
PLACE={m:[a for a in YER if a[2]==m][0] for m in(14471,14472,14476,14477,14478,14489,14490,14491)}
NM={14476:'kabuk',14471:'mutk',14472:'mutf',14477:'esya',14490:'koltuk',14491:'kanepe',14489:'resim'}
def split(P,U,L=.85):
    """cut long edges in halves; a shared edge is always cut on both sides, so no gaps"""
    for _ in range(8):
        E=np.linalg.norm(P-np.roll(P,-1,1),axis=2)>L
        if not E.any(): break
        nP,nU=[],[]
        for p,u,e in zip(P,U,E):
            n=e.sum()
            if n==0: nP.append(p); nU.append(u); continue
            v=np.c_[p,u]; m=[(v[i]+v[(i+1)%3])/2 for i in range(3)]
            if n==3: T=[(v[0],m[0],m[2]),(m[0],v[1],m[1]),(m[2],m[1],v[2]),(m[0],m[1],m[2])]
            elif n==1: i=int(np.argmax(e)); T=[(v[i],m[i],v[(i+2)%3]),(m[i],v[(i+1)%3],v[(i+2)%3])]
            else: i=int(np.argmin(e)); a,b,c=v[i],v[(i+1)%3],v[(i+2)%3]; ab,bc,ca=m[i],m[(i+1)%3],m[(i+2)%3]; T=[(ca,bc,c),(a,b,bc),(a,bc,ca)]
            for t in T: t=np.array(t); nP.append(t[:,:3]); nU.append(t[:,3:])
        P,U=np.array(nP),np.array(nU)
    return P,U
def comps(P):
    q=np.round(P.reshape(-1,3),2); _,inv=np.unique(q,axis=0,return_inverse=True); T=inv.reshape(-1,3); p=list(range(T.max()+1))
    def f(x):
        while p[x]!=x: p[x]=p[p[x]]; x=p[x]
        return x
    for u,v,w in T: p[f(u)]=f(v); p[f(v)]=f(w)
    return np.array([f(x) for x in T[:,0]])
def boxuv(P,s,rotu=0):
    n=np.abs(np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0])); k=n.argmax(1); U=np.zeros((len(P),3,2)); B=np.array([2486.,-1713.,1013.75])
    for a,(i,j,g) in enumerate(((1,2,-1),(0,2,-1),(0,1,1))): q=k==a; U[q]=np.stack([(P[q][...,i]-B[i])/s,g*(P[q][...,j]-B[j])/s],-1)
    U-=np.floor(U.min(1,keepdims=True)); return U[...,::-1] if rotu else U
def flatc(P,c): r=uvp(c); return np.full((len(P),3,2),0.)+np.array(r[:2])
MAP={'ah_blu_paper':('cji_duvar',2.4),'ah_blu_paper2':('cje_ahsap',2.6),'ah_utilbor1':('cji_tavan',2.),'ah_plnskirting':'dark','ah_grepaper2':('cji_mor',2.4),'burglry_wall3':('cji_duvar',2.4),'wallpapkb1':('cji_duvar',2.4),'breezewallbse':'black','la_carp3':('cji_tavan',2.),'mp_diner_wood':'cji_ceviz','mp_diner_woodwall':('cji_parke',2.4),'kit_windo_12':'cji_pencere','kit_door1':'cji_kapi','burg_curt_1':'cji_perde','ah_barpole1':'dark','ah_cheapredcarpet':('cji_hali',1.5),'ah_bantisto':'cji_kilim',
     'wall6':('cji_duvar',2.4),'wall7':('cje_ahsap',2.6),'wall1':('cji_fayans',1.6),'wall3':('cji_fayans',1.6),'barbersflr1':('cji_mermer',1.8),'kit_table':'cji_ceviz','gragedoorkb1':'cji_kapi'}
LED_=set()
for mid in(14476,14471):
    a=PLACE[mid]; CUR=NM[mid]
    for t,tx,c,P,U,K in model(mid):
        P=(P@rot(a[5]).T+a[4]).astype('f8'); n=np.linalg.norm(np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]),axis=1); P,U=P[n>1e-6],U[n>1e-6].astype('f8'); m=MAP[tx]; kind=0
        if tx in('burg_curt_1','ah_barpole1','kit_windo_12','ah_bantisto'): continue
        c_=P.mean(1)
        if tx=='mp_diner_wood':          # old rails, dado strips, window and door trims go; the sides of the stairs stay
            r_=comps(P); keep=np.ones(len(P),bool)
            for k in np.unique(r_):
                q=P[r_==k].reshape(-1,3); a_,b_=q.min(0),q.max(0); n_=(r_==k).sum()
                if a_[0]>2497.45 and b_[0]<2498.5 and a_[2]>1014.1 and n_ in(18,24,34,156): keep[r_==k]=False
            st=(c_[:,0]>2497.4)&(c_[:,1]<-1699.6)&(c_[:,1]>-1706.3); keep&=(st&~((c_[:,1]<-1704.8)&(c_[:,0]<2498.27)))|(c_[:,2]>1017.3); P,U=P[keep],U[keep]
        if tx=='mp_diner_woodwall': k=c_[:,2]<1013.9; P,U=P[k],U[k]
        if tx=='kit_door1': k=c_[:,0]>2490.3; P,U=P[k],U[k]
        if tx in('ah_blu_paper','ah_blu_paper2','ah_utilbor1','ah_plnskirting','mp_diner_wood','mp_diner_woodwall','wall1','wall3','wall6','wall7','ah_grepaper2'):
            V=np.concatenate([P,U],2)
            for q in(GEC,SRV,KUZEY,YATAK,MUT): V,_=cut(V,q)
            P,U=V[...,:3],V[...,3:]
        if not len(P): continue
        if tx=='kit_windo_12': U=U.copy(); U[...,0]/=2; kind=5
        if tx=='ah_bantisto': P[...,2]=1013.772; A_,B_,D_=[np.array(v) for v in((2491.83,-1697.01),(2495.81,-1696.65),(2492.27,-1701.91))]; M_=np.linalg.inv(np.c_[B_-A_,D_-A_]); U=((P[...,:2]-A_)@M_.T)*.96+.02
        P0=P; P,U=split(P,U,.45)
        if tx in('wall1','wall3'):
            N=np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]); N/=np.linalg.norm(N,axis=1).clip(1e-9)[:,None]; k=abs(N[:,2])>.25; add('cji_duvar',P[k],boxuv(P[k],2.4)); P,U=P[~k],U[~k]
            if not len(P): continue
        if tx=='ah_cheapredcarpet':      # stairs: wooden steps, white fronts with a line of light
            c_=P.mean(1); st=(c_[:,0]>2497.4)&(c_[:,2]<1017.335); N=np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]); N/=np.linalg.norm(N,axis=1)[:,None]; up=st&(N[:,2]>.6); fr=st&~up; add('cji_ceviz',P[up],boxuv(P[up],1.6)); add('cji_tavan',P[fr],boxuv(P[fr],2.))
            N0=np.cross(P0[:,1]-P0[:,0],P0[:,2]-P0[:,0]); N0/=np.linalg.norm(N0,axis=1)[:,None]; c0=P0.mean(1); f0=(c0[:,0]>2497.4)&(c0[:,2]<1017.335)&(N0[:,2]<=.6)
            for q,n_ in zip(P0[f0],N0[f0]):
                if abs(n_[2])>.3: continue
                for i in range(3):
                    u,v=q[i],q[(i+1)%3]
                    if abs(u[2]-v[2])<.004 and q[(i+2)%3][2]<u[2]-.05 and np.linalg.norm(u-v)>.05: LED_.add((tuple((u-(0,0,.03)).round(3)),tuple((v-(0,0,.03)).round(3)),tuple(n_.round(3)),'s'))
            P,U=P[~st],U[~st]
        if tx in('ah_blu_paper','ah_blu_paper2','ah_utilbor1','ah_grepaper2'):
            c_=P.mean(1); N=np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]); N/=np.linalg.norm(N,axis=1)[:,None]; bed=(c_[:,2]>1017.3)&(c_[:,1]>-1705.95)&(c_[:,0]<2496.9)
            k=((N[:,0]<-.9)&(c_[:,0]>2498.3)&(c_[:,0]<2498.5)&(c_[:,1]>-1699.8)&(c_[:,2]<1017.3))|(bed&(N[:,1]<-.9)&(c_[:,1]>-1699.95)); add('cje_ahsap',P[k],boxuv(P[k],2.6)); z_=bed&~k; add('cji_mor',P[z_],boxuv(P[z_],2.4)); P=P[~k&~z_]; m=('cji_duvar',2.4)
        if isinstance(m,tuple):
            if tx=='wall6':
                k=np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]); k=k[:,2]/np.linalg.norm(k,axis=1)<-.3; add('cji_tavan',P[k],boxuv(P[k],2.),0); P=P[~k]
            add(m[0],P,boxuv(P,m[1]),kind)
        elif m in PAL: add('cje_renk',P,flatc(P,m),kind)
        else: add(m,P,U,kind)
CUR='kabuk'
for u,v,N,_ in LED_: u,v,N=map(np.array,(u,v,N)); o=N*.015; w=v-u; s=np.cross(w,(0,0,1)); u,v=(u,v) if s@N>0 else (v,u); quad(u+o-(0,0,.01),v+o-(0,0,.01),u+o+(0,0,.012),'cje_renk',uvp('gbright')*2,max(1,int(np.linalg.norm(w)/1.2)),1,1)
class part:
    """things built around 0,0,0 and then turned and put in their place"""
    def __init__(s,m,at,deg=0): s.m,s.at,s.d=m,np.array(at,'f8'),np.radians(deg)
    def __enter__(s): global G3,CUR; s.o,s.c=G3,CUR; G3={}; CUR=s.m
    def __exit__(s,*_):
        global G3,CUR; c,q=np.cos(s.d),np.sin(s.d); M=np.array([[c,-q,0],[q,c,0],[0,0,1]]); n=G3; G3,CUR=s.o,s.c
        for k,L_ in n.items(): G3.setdefault(k,[]).extend([(np.asarray(P,'f8')@M.T+s.at,U) for P,U in L_])
import json; MAN=json.load(open('man.json'))
def mrect(v): x,y,w,h=MAN[v]; return ((x+1)/1024,(y+1)/1024,(x+w-1)/1024,(y+h-1)/1024)
def bars(f,q,a0,a1,z0,z1,n,w=.055):
    for b in [(a0,a0+w,z0,z1),(a1-w,a1,z0,z1),(a0+w,a1-w,z0,z0+w),(a0+w,a1-w,z1-w,z1)]+[(a0+(a1-a0)*i/n-w/2,a0+(a1-a0)*i/n+w/2,z0+w,z1-w) for i in range(1,n)]: fb(f,q,*b,.002,.05,c='dark',seg=3)
def bigwin(f,p,q,a0,a1,z0,z1,v,n=3):                                  # windows
    fq(f,q,a0,a1,z0,z1,'cji_manzara',rect=mrect(v),kind=5); bars(f,q,a0,a1,z0,z1,n); n_=n; lo,hi=sorted((p,q))
    if f in'NS': fq('E',a0,lo,hi,z0,z1,'cji_duvar',2.4); fq('W',a1,lo,hi,z0,z1,'cji_duvar',2.4); flat(a0,a1,lo,hi,z0,None,c='white'); flat(a0,a1,lo,hi,z1,None,c='white',up=0)
    else: fq('N',a0,lo,hi,z0,z1,'cji_duvar',2.4); fq('S',a1,lo,hi,z0,z1,'cji_duvar',2.4); flat(lo,hi,a0,a1,z0,None,c='white'); flat(lo,hi,a0,a1,z1,None,c='white',up=0)
    s=1 if f in'NE' else -1; pc=p+s*.05
    fb(f,p,a0-.1,a1+.1,z1+.03,z1+.05,.04,.06,c='dark')                                    # rod
    for a,b in((a0-.05,a0+.55),(a1-.55,a1+.05)):
        n=12; X_=np.linspace(a,b,n+1); D_=pc+.025*np.sin(np.linspace(0,8*np.pi,n+1)+.8)
        for i in range(n):
            g=lambda k,z:np.array((X_[k],D_[k],z) if f in'NS' else (D_[k],X_[k],z)); A,B,C_,D2=g(i,z0-.06),g(i+1,z0-.06),g(i+1,z1+.04),g(i,z1+.04); r=(i/n*.5,0,(i+1)/n*.5,1); quad(A,B,D2,'cji_perde',r,1,2); quad(B,A,C_,'cji_perde',r,1,2)
F=1013.75; CV='cji_ceviz'
def cushion(x0,x1,y0,y1,z0,z1,tex='cje_kumas',c=None,r=.05):
    """soft block: bevelled top and sides"""
    lo=[(x0,x1,y0,y1,z0),(x0,x1,y0,y1,z1-r),(x0+r,x1-r,y0+r,y1-r,z1)]; R_=[np.array([(a,c_,z),(b,c_,z),(b,d,z),(a,d,z)]) for a,b,c_,d,z in lo]; uv=lambda p,q,h,k:(0,0,max(.2,np.linalg.norm(q-p)/.9),max(.06,h/.9))
    for A,B in zip(R_,R_[1:]):
        for i in range(4): p,q=A[i],A[(i+1)%4]; h=np.linalg.norm(B[i]-A[i]); u=uvp(c) if c else uv(p,q,h,0); u=u*2 if c else u; T=[[p,q,B[(i+1)%4]],[p,B[(i+1)%4],B[i]]]; add('cje_renk' if c else tex,T,[[(u[0],u[3]),(u[2],u[3]),(u[2],u[1])],[(u[0],u[3]),(u[2],u[1]),(u[0],u[1])]],0)
    t=R_[2]; u=uvp(c)*2 if c else (0,0,(x1-x0)/.9,(y1-y0)/.9); add('cje_renk' if c else tex,[[t[0],t[1],t[2]],[t[0],t[2],t[3]]],[[(u[0],u[1]),(u[2],u[1]),(u[2],u[3])],[(u[0],u[1]),(u[2],u[3]),(u[0],u[3])]],0)
def legs(x0,x1,y0,y1,h,r=.02,c='dark',z=0):
    for x in(x0,x1):
        for y in(y0,y1): bx(x-r,x+r,y-r,y+r,z,z+h,c=c,skip='TB',seg=3)
def sofa(w,d,n):         # front looks to +y
    w/=2; d/=2; legs(-w+.12,w-.12,-d+.12,d-.12,.13); bx(-w,w,-d,d,.12,.24,tex=CV,skip='',seg=1.)
    a=.17; s=(2*w-2*a)/n
    for i in range(n): cushion(-w+a+i*s+.008,-w+a+(i+1)*s-.008,-d+.20,d-.02,.24,.45); cushion(-w+a+i*s+.012,-w+a+(i+1)*s-.012,-d+.14,-d+.36,.44,.88,r=.07)
    cushion(-w,w,-d,-d+.16,.24,.82); cushion(-w,-w+a,-d+.10,d,.24,.62); cushion(w-a,w,-d+.10,d,.24,.62)
def pillow(x,y,z,c,s=.2): cushion(x-s,x+s,y-.06,y+.06,z,z+2*s,c=c,r=.05)
with part('kanepe',(2493.40,-1699.45,F),5): sofa(2.86,1.02,3); pillow(-1.05,-.10,.45,'violet'); pillow(-.72,-.05,.45,'gold',.17); pillow(1.05,-.10,.45,'violet'); cushion(.35,.95,-.52,-.32,.80,.90,c='vdark'); cushion(.35,.95,-.36,-.30,.46,.86,c='vdark')
def armchair(): sofa(.98,.98,1); pillow(.12,-.06,.45,'cyan',.17)
with part('kanepe',(2494.87,-1696.28,F),102): armchair()
with part('koltuk',(2495.00,-1697.71,F),90): armchair()
with part('kanepe',(2493.115,-1697.22,F),5):       # coffee table with a shelf
    bx(-.56,.56,-.98,.98,.47,.53,tex='cji_tezgah',tile=1.3); bx(-.50,.50,-.92,.92,.17,.20,tex=CV); legs(-.52,.52,-.94,.94,.47); bx(-.30,-.02,.45,.80,.20,.24,c='violet'); bx(-.28,-.03,.47,.78,.24,.27,c='gold'); bx(.12,.40,-.7,-.3,.20,.235,c='steel')
with part('esya',(2491.10,-1694.43,F),45):        # television in the corner, looks into the room
    bx(-.60,.60,-.21,.21,.06,.44,tex=CV); bx(-.57,.57,-.216,-.21,.09,.41,c='dark',skip='TBNEW'); fq('S',-.217,-.02,.02,.10,.40,None,c='steel'); legs(-.5,.5,-.15,.15,.06); bx(-.16,.16,.0,.12,.44,.46,c='dark'); bx(-.03,.03,.05,.08,.46,.60,c='dark',skip='TB')
    bx(-.63,.63,.035,.075,.54,1.27,c='black'); fq('S',.033,-.61,.61,.565,1.25,'cji_pano',rect=(514/1024,386/512,1022/1024,510/512),kind=5,seg=.6); bx(-.42,.42,-.10,-.04,.44,.50,c='black'); bx(.22,.50,-.19,-.12,.13,.24,c='white')
with part('esya',(0,0,0)):
    x0,x1,y0,y1=2497.44,2498.37,-1697.83,-1695.24; bx(x0,x1,y0,y1,F+.14,F+.90,tex=CV,seg=.8); bx(x0-.02,x1,y0-.02,y1+.02,F+.90,F+.93,tex='cji_tezgah',tile=1.3,seg=.8); legs(x0+.06,x1-.06,y0+.08,y1-.08,.14,z=F)
    for i in range(4): a=y0+.03+i*(y1-y0-.03)/4; b=a+(y1-y0-.03)/4-.03; fb('W',x0,a,b,F+.17,F+.87,0,.016,c='white' if i in(1,2) else 'violet',seg=.7); fb('W',x0,b-.05 if i%2==0 else a+.03,b-.03 if i%2==0 else a+.05,F+.44,F+.62,.016,.03,c='gold')
    lathe((2497.95,-1695.55,F+.93),[(.10,0),(.10,.02),(.05,.05),(.07,.16),(.02,.26),(.015,.34)],'gold',12); lathe((2497.95,-1695.55,F+1.20),[(.17,0),(.12,.24)],'cream',14,kind=1); fq('W',x0+.62,-1696.8,-1696.0,F+.93,F+1.33,'cji_mutfak',rect=(1/256,193/256,127/256,1),kind=0) if 0 else None
    # ring lamp over the sofa
    lx,ly=2494.44,-1699.19; lathe((lx,ly,1017.09),[(.10,0),(.10,-.03),(0,-.03)],'dark',12)
    for t in np.linspace(0,2*np.pi,4)[:3]: p=np.array((lx+.42*np.cos(t),ly+.42*np.sin(t),1016.80)); q=np.array((lx,ly,1017.06)); s=np.array((-np.sin(t),np.cos(t),0))*.005; quad(p-s,p+s,q-s,'cje_renk',uvp('dark')*2); quad(p+s,p-s,q+s,'cje_renk',uvp('dark')*2)
    for r0,r1,z0,z1,c,k in((.47,.47,1016.74,1016.80,'dark',0),(.37,.37,1016.80,1016.74,'dark',0),(.47,.37,1016.80,1016.80,'dark',0),(.37,.47,1016.74,1016.74,'gbright',1)): lathe((lx,ly,0),[(r0,z0),(r1,z1)],c,28,kind=k)
def chair():         # looks to +y
    legs(-.19,.19,-.19,.19,.44,.014); cushion(-.23,.23,-.22,.24,.43,.50,c='violet',r=.03); cushion(-.22,.22,-.25,-.19,.52,.90,c='violet',r=.025); [bx(x-.014,x+.014,-.235,-.205,.44,.60,c='dark') for x in(-.17,.17)]
with part('esya',(2492.675,-1703.03,F),6): bx(-1.14,1.14,-.66,.66,.77,.82,tex=CV); [bx(x-.03,x+.03,-.5,.5,0,.04,c='dark') for x in(-.85,.85)]; [bx(x-.03,x+.03,y-.03,y+.03,.04,.77,c='dark',skip='TB') for x in(-.85,.85) for y in(-.4,.4)]; bx(-.45,.45,-.12,.12,.82,.825,c='vdark'); lathe((.12,0,.825),[(.05,0),(.09,.07),(.05,.20),(.06,.24)],'cyan',12)
for x,y,a in SAN:
    with part('esya',(x,y,F),a): chair()
rp=np.random.default_rng(3)
def plant(h,n,r):
    lathe((0,0,0),[(.15,0),(.20,.04),(.23,.40),(.21,.42),(.20,.36)],'white',16); lathe((0,0,0),[(.20,.37),(0,.38)],'wdark',16)
    for i in range(n):
        t=i*2.4+rp.random()*.4; H_=h*(.55+.45*rp.random()); R_=r*(.6+.4*rp.random()); w=.055+.03*rp.random(); d=np.array((np.cos(t),np.sin(t),0)); s=np.array((-np.sin(t),np.cos(t),0)); c='green' if i%3==0 else 'gleaf'; pt=[(.02,.38,.2),(.18*R_,.38+.55*H_,.8),(.55*R_,.38+.95*H_,1.),(R_,.38+.92*H_,.12)]
        for (a,za,wa),(b,zb,wb) in zip(pt,pt[1:]):
            A=d*a+(0,0,za); B=d*b+(0,0,zb); V=[A-s*w*wa,A+s*w*wa,B+s*w*wb,B-s*w*wb]; u=[uvp('green' if c=='green' else 'gdk')[:2]]*3
            for T in((V[0],V[1],V[2]),(V[0],V[2],V[3]),(V[1],V[0],V[2]),(V[2],V[0],V[3])): add('cje_renk',[T],[u],0)
if 'gdk' not in PAL: _u=uvp; uvp=lambda c:_u('green') if c=='gdk' else _u(c)
with part('esya',(2497.65,-1704.35,F)): plant(1.35,20,.52)
with part('esya',(2493.05,-1712.02,F)): plant(1.25,18,.48)
# ---- pictures on the walls
CUR='resim'
def pic(f,p,a0,a1,z0,z1,x,y,w,h,fr='dark',k=0): fb(f,p,a0-.03,a1+.03,z0-.03,z1+.03,-.02,.02,c=fr); fq(f,p+(.022 if f in'NE' else -.022),a0,a1,z0,z1,'cji_pano',rect=((x+1)/1024,(y+1)/512,(x+w-1)/1024,(y+h-1)/512),kind=k,seg=.6)
Wx,Ex,Sy=2490.42,2498.43,-1704.97
pic('E',Wx,-1697.42,-1696.72,1015.10,1016.15,0,0,256,384); pic('E',Wx,-1695.86,-1695.16,1015.10,1016.15,512,0,256,384); pic('E',Wx,-1703.35,-1702.15,1015.30,1015.90,256,384,256,128)
pic('W',Ex,-1696.88,-1696.30,1015.30,1015.88,0,384,128,128,'gold'); pic('N',Sy,2490.95,2491.53,1015.42,1016.0,128,384,128,128,'gold'); pic('N',Sy,2493.75,2495.55,1016.72,1017.10,512,384,512,128,'dark',1); pic('W',Ex,-1699.35,-1698.65,1015.10,1016.15,768,0,256,384)
# ---- kitchen
CUR='mutf'; T0,T1=F+1.07,F+1.11; LO='grey'
def run(f,p,back,a0,a1,n,c='white',draw=()):
    """row of cupboards with doors on the front plane p"""
    r=(a0,a1,*sorted((p,back))) if f in'NS' else (*sorted((p,back)),a0,a1); s=1 if f in'NE' else -1; q=list(r); g=.07*s
    if f in'NS': k=[r[0],r[1],*sorted((p-g,back))]
    else: k=[*sorted((p-g,back)),r[2],r[3]]
    bx(*k,F,F+.10,c='black',skip='TB'); bx(*r,F+.10,T0,c='dark',skip='B',seg=.8)
    for i in range(n):
        a=a0+(a1-a0)*i/n+.008; b=a0+(a1-a0)*(i+1)/n-.008; Z=[(F+.12,F+.44),(F+.455,F+.75),(F+.765,T0-.02)] if i in draw else [(F+.12,T0-.02)]
        for u,v in Z: fb(f,p,a,b,u,v,0,.018,c=c,seg=.7); fb(f,p,(a+b)/2-.09,(a+b)/2+.09,v-.06,v-.045,.018,.034,c='gold')
fx,bk=2500.45,2501.34; run('W',fx,bk,-1711.80,-1708.01,4,'violet',(0,)); run('W',fx,bk,-1708.01,-1706.14,2,'violet',(1,)); run('S',-1706.19,-1705.24,2499.62,2500.45,1,'violet',(0,)); bx(2500.45,bk,-1706.14,-1705.24,F,T0,c='dark',skip='TBEN'); run('N',-1711.74,-1712.69,2498.77,2500.45,2,'violet',(0,)); bx(2500.45,bk,-1712.69,-1711.74,F,T0,c='dark',skip='TBES')
sy0,sy1=-1709.55,-1708.35; sx0,sx1=2500.60,2501.10; M='cji_tezgah'
for a in((fx-.03,sx0,-1712.69,-1705.24),(sx1,bk,-1712.69,-1705.24),(sx0,sx1,-1712.69,sy0),(sx0,sx1,sy1,-1705.24)): flat(*a,T1,M,1.4,seg=.8)
flat(2499.61,fx-.03,-1706.22,-1705.24,T1,M,1.4,seg=.8); flat(2498.75,fx-.03,-1712.69,-1711.71,T1,M,1.4,seg=.8)
fq('W',fx-.03,-1711.71,-1706.22,T0,T1,M,1.4,seg=.8); fq('S',-1706.22,2499.61,fx-.03,T0,T1,M,1.4,seg=.8); fq('N',-1711.71,2498.75,fx-.03,T0,T1,M,1.4,seg=.8); fq('W',2498.75,-1712.69,-1711.71,T0,T1,M,1.4)
ym=(sy0+sy1)/2                                                     # two bowls and a tap
for a,b in((sy0,ym-.02),(ym+.02,sy1)):
    z=T1-.20; flat(sx0,sx1,a,b,z,None,c='steel'); fq('E',sx0,a,b,z,T1,None,c='steel'); fq('W',sx1,a,b,z,T1,None,c='steel'); fq('N',a,sx0,sx1,z,T1,None,c='steel'); fq('S',b,sx0,sx1,z,T1,None,c='steel')
flat(sx0,sx1,ym-.02,ym+.02,T1,None,c='lgrey'); lathe((2501.19,ym,T1),[(.03,0),(.03,.02),(.014,.03),(.014,.34)],'lgrey',8); bx(2500.90,2501.20,ym-.012,ym+.012,T1+.33,T1+.355,c='lgrey'); bx(2500.90,2500.924,ym-.012,ym+.012,T1+.24,T1+.33,c='lgrey')
X=lambda x,y,w,h:((x+1)/256,(y+1)/256,(x+w-1)/256,(y+h-1)/256)           # cooker
bx(2498.73,2499.62,-1706.16,-1705.24,F-.01,T1,c='dark',skip='BT'); fq('S',-1706.165,2498.79,2499.57,F+.32,F+1.05,'cji_mutfak',rect=X(128,0,128,128),seg=.8); bx(2498.79,2499.57,-1706.17,-1706.16,F+.08,F+.29,c='grey',skip='N'); quad((2498.76,-1706.16,T1),(2499.60,-1706.16,T1),(2498.76,-1705.24,T1),'cji_mutfak',X(0,0,128,128),2,2); bx(2498.80,2499.56,-1706.21,-1706.19,F+.93,F+.955,c='lgrey')
lathe((2499.0,-1705.50,T1),[(.11,0),(.12,.12),(.12,.13),(0,.135)],'rdark',14); lathe((2499.0,-1705.50,T1+.13),[(.015,0),(.02,.03),(0,.04)],'black',8)
fx0,fx1=2497.82,2498.74; bx(fx0,fx1,-1712.68,-1711.82,F-.01,F+1.93,c='steel',seg=.7)                                  # fridge with two doors
for a,b in((fx0+.004,2498.275),(2498.285,fx1-.004)): fb('N',-1711.82,a,b,F+.62,F+1.92,0,.07,c='lgrey',seg=.7)
fb('N',-1711.82,fx0+.004,fx1-.004,F+.05,F+.61,0,.07,c='lgrey',seg=.7); [fb('N',-1711.75,x-.012,x+.012,F+.85,F+1.55,.0,.04,c='dark') for x in(2498.24,2498.32)]; fb('N',-1711.75,2498.0,2498.56,F+.53,F+.555,0,.04,c='dark'); fq('N',-1711.748,2497.93,2498.13,F+1.20,F+1.60,'cji_mutfak',rect=X(128,128,64,128),kind=5)
bx(2500.78,2501.32,-1711.90,-1711.12,T1+.004,T1+.45,c='dark'); fq('W',2500.778,-1711.89,-1711.13,T1+.01,T1+.44,'cji_mutfak',rect=X(0,128,128,64))         # microwave
def upper(f,p,back,a0,a1,z0,z1,n):
    r=(a0,a1,*sorted((p,back))) if f in'NS' else (*sorted((p,back)),a0,a1); bx(*r,z0,z1,c='dark',seg=.8); s=1 if f in'NE' else -1
    for i in range(n): a=a0+(a1-a0)*i/n+.006; b=a0+(a1-a0)*(i+1)/n-.006; fb(f,p,a,b,z0+.01,z1-.01,0,.018,c='white',seg=.7); fb(f,p,(a+b)/2-.08,(a+b)/2+.08,z0+.04,z0+.055,.018,.032,c='gold')
    m=(p+back)/2; flat(*( (a0+.05,a1-.05,m-.02,m+.02) if f in'NS' else (m-.02,m+.02,a0+.05,a1-.05)),z0-.003,None,c='gbright',up=0,kind=1,seg=2)
upper('N',-1712.33,-1712.69,2499.22,2500.96,1015.48,1016.62,3); upper('W',2500.98,2501.34,-1707.44,-1706.41,1015.48,1016.62,2)
for w_ in(('W',2501.34,2501.50,-1710.83,-1708.03,1015.41,1016.59,'mutE',3),('N',-1712.69,-1712.86,2493.75,2497.45,1014.40,1016.75,'mutS',3)): bigwin(*w_)
for y in(-1708.3,-1706.8):                                          # two small lamps over the table
    lathe((2493.22,y,1016.02),[(.17,0),(.05,.20),(.02,.24)],'violet',14); lathe((2493.22,y,1016.025),[(0,0),(.165,0)],'gbright',14,kind=1); lathe((2493.22,y,1016.02),[(.02,.24),(.0,.24)],'violet',6); bx(2493.216,2493.224,y-.004,y+.004,1016.26,1017.25,c='dark',skip='TB',seg=3)
# the floor is open under the old rug: the new one is a little bigger and has closed edges
CUR='kabuk'; A_,B_,C_,D_=[np.array((*v,1013.775)) for v in((2491.83,-1697.01),(2495.81,-1696.65),(2496.25,-1701.55),(2492.27,-1701.91))]; m_=(A_+C_)/2; A_,B_,C_,D_=[m_+(v-m_)*1.025 for v in(A_,B_,C_,D_)]
quad(D_,C_,A_,'cji_kilim',(.004,.004,.996,.996),7,8)
for u,v in((D_,C_),(C_,B_),(B_,A_),(A_,D_)): e=np.array((0,0,.05)); quad(u-e,v-e,u,'cje_renk',uvp('dark')*2,6,1)
# ---- new architecture: wall openings, lowered ceiling with hidden light, glass rails, big windows
CUR='kabuk'; bigwin('S',-1693.76,-1693.58,KUZEY[0][0],KUZEY[1][0],KUZEY[0][2],KUZEY[1][2],'kuzey',2); bigwin('E',2490.43,2490.32,YATAK[0][1],YATAK[1][1],YATAK[0][2],YATAK[1][2],'yatak',3); bigwin('E',2490.26,2490.225,-1700.70,-1699.14,F,1016.25) if 0 else None
fq('E',2490.226,-1700.71,-1699.13,F,1016.25,'cji_manzara',rect=mrect('kapi'),kind=5); bars('E',2490.226,-1700.71,-1699.13,F,1016.25,2); fb('E',2490.226,-1700.0,-1699.95,F+.95,F+1.25,0,.05,c='lgrey')
y0,y1=-1705.24,-1704.97; ZT=1016.60
flat(2494.60,2496.98,y0,y1+.06,F+.004,'cji_parke',2.4); flat(2492.05,2496.97,y0,y1,ZT,'cji_ceviz',2.,up=0); fq('W',2496.97,y0,y1,F,ZT,'cji_ceviz',2.); fq('E',2492.05,y0,y1,1014.80,ZT,'cji_ceviz',2.); fq('E',2494.60,y0,y1,F,1014.80,'cji_ceviz',2.)
bx(2491.98,2494.66,y0-.16,y1+.12,1014.80,1014.86,tex='cji_tezgah',tile=1.4,seg=.8)
for p,f in((y1,'N'),(y0,'S')): fb(f,p,2492.0,2497.02,ZT-.0,ZT+.05,0,.02,c='dark',seg=.8); fb(f,p,2492.0,2492.05,1014.86,ZT,0,.02,c='dark'); fb(f,p,2496.97,2497.16,F,ZT+.05,0,.02,c='dark')
bx(2494.56,2494.64,(y0+y1)/2-.04,(y0+y1)/2+.04,1014.86,ZT,c='dark',skip='TB',seg=.8); flat(2492.1,2496.9,(y0+y1)/2-.03,(y0+y1)/2+.03,ZT-.004,None,c='gbright',up=0,kind=1,seg=1.2)
def tavan(x0,x1,y0,y1,zc,h,tex='cji_tavan',c='gbright'):
    bx(x0,x1,y0,y1,zc-h,zc-h+.06,tex=tex,seg=.8,skip=''); d=.10; [fb(f,p,a,b,zc-h+.075,zc-h+.105,-d,-d+.004,c=c,kind=1,seg=1.2) for f,p,a,b in(('N',y1,x0+d,x1-d),('S',y0,x0+d,x1-d),('E',x1,y0+d,y1-d),('W',x0,y0+d,y1-d))]
tavan(2491.2,2497.6,-1703.9,-1694.6,1017.25,.16); tavan(2492.3,2499.0,-1711.7,-1706.3,1017.25,.14)
for x,y in((2492.0,-1695.3),(2494.4,-1695.3),(2496.8,-1695.3),(2492.0,-1703.2),(2494.4,-1703.2),(2496.8,-1703.2),(2496.8,-1699.2),(2492.0,-1699.2)): spot(x,y,1017.088,.06)
for x,y in((2495.2,-1711.0),(2498.3,-1711.0),(2498.3,-1707.0),(2495.2,-1707.0)): spot(x,y,1017.108,.06)
spot(2495.98,-1692.6,1017.248,.07)
def rail(P,h=.90):
    P=[np.array(p,'f8') for p in P]
    for a,b in zip(P,P[1:]):
        L=np.linalg.norm(b-a); n=max(1,int(round(L/1.1))); u=(b-a)/n; e=np.array([0,0,1.]); quad(a+e*.06,b+e*.06,a+e*(h-.04),'cje_renk',uvp('cbright')*2,n,1,3); quad(b+e*.06,a+e*.06,b+e*(h-.04),'cje_renk',uvp('cbright')*2,n,1,3); d=(b-a)/L; s_=np.cross(d,e); s_=s_/np.linalg.norm(s_)*.022; t=e*.04; q=e*(h-.04)
        quad(a+q+t+s_,b+q+t+s_,a+q+t-s_,'cji_ceviz',(0,0,1,.1),n,1); quad(b+q+s_,a+q+s_,b+q-s_,'cji_ceviz',(0,0,1,.1),n,1); quad(a+q+s_,b+q+s_,a+q+t+s_,'cji_ceviz',(0,0,1,.1),n,1); quad(b+q-s_,a+q-s_,b+q+t-s_,'cji_ceviz',(0,0,1,.1),n,1)
        for i in range(n+1): p=a+u*i; bx(p[0]-.018,p[0]+.018,p[1]-.018,p[1]+.018,p[2]-.02,p[2]+h-.03,c='dark',skip='TB')
for a_,b_,y_ in((2497.52,2498.30,-1701.80),(2498.30,2497.52,-1701.86)):
    zt=lambda x:1014.03+(x-2497.52)*.62; T_=[(a_,y_,F),(b_,y_,F),(b_,y_,zt(b_)),(a_,y_,zt(a_))]; T_=T_ if y_<-1701.83 else [(b_,y_,F),(a_,y_,F),(a_,y_,zt(a_)),(b_,y_,zt(b_))]
    if y_<-1701.83: T_=T_[1::-1]+T_[:1:-1]
    V_=np.array([[T_[0],T_[1],T_[2]],[T_[0],T_[2],T_[3]]]); add('cji_ceviz',V_,boxuv(V_,1.6)); add('cji_ceviz',V_[:,::-1],boxuv(V_[:,::-1],1.6))
bx(2498.20,2498.42,-1701.93,-1701.71,F,1014.82,tex='cji_ceviz',seg=.6)
rail([(2497.55,-1701.83,1014.13),(2498.33,-1701.83,1014.62)]); rail([(2498.33,-1701.87,1014.66),(2498.33,-1706.06,1017.53)]); rail([(2497.55,-1699.75,1014.13),(2498.30,-1699.75,1014.60)])
o={}; K=[]; tot={}
for i,((m,t,k),L_) in enumerate(G3.items()):
    P=np.concatenate([np.asarray(a,'f8').reshape(-1,3,3) for a,_ in L_]); U=np.concatenate([np.asarray(b,'f8').reshape(-1,3,2) for _,b in L_]); a=np.linalg.norm(np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]),axis=1); s=a>1e-7; o[f'P{len(K)}'],o[f'U{len(K)}']=P[s],U[s]; K.append(f'{m}|{t}|{k}'); tot[m]=tot.get(m,0)+int(s.sum())
o['keys']=np.array(K); np.savez('icev.npz',**o); print('triangles',tot,'led',len(LED_))
