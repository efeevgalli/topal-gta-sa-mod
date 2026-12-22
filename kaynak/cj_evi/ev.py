# -*- coding: utf-8 -*-
"""the new house of CJ, built in the coordinates of the city (x east, y north, z up). kinds: 0 lit, 1 glows, 5 window with a lit room behind it, 3 see-through glass"""
import sys; sys.path[:0]=['../evf']; import json,numpy as np
import os; from tex import PAL
PK=list(PAL); G3={}; COLB=[]; COLF=[]; CUR='ev'; CAM=json.load(open('cam.json'))
_s=open('../evf/mesh.py',encoding='utf8').read(); exec(_s[_s.index('def add('):_s.index('def sign(')].replace('tev_renk','cje_renk'))
RND=np.random.default_rng(4)
def fq(f,p,a0,a1,z0,z1,tex,tile=2.,rect=None,seg=1.,kind=0,c=None):
    """upright rectangle facing N,S,E,W at plane p, from a0 to a1 along it"""
    A={'N':((a1,p),(a0,p)),'S':((a0,p),(a1,p)),'E':((p,a0),(p,a1)),'W':((p,a1),(p,a0))}[f]; w,h=a1-a0,z1-z0
    if w<1e-4 or h<1e-4: return
    if c: r=uvp(c)*2; tex='cje_renk'
    elif rect: r=rect
    else: s=-1 if f in'NW' else 1; u=(a1 if f in'NW' else a0)*s/tile; r=(u,-z1/tile,u+w/tile,-z0/tile); k=np.floor(r[0]),np.floor(r[1]); r=(r[0]-k[0],r[1]-k[1],r[2]-k[0],r[3]-k[1])
    quad((*A[0],z0),(*A[1],z0),(*A[0],z1),tex,r,max(1,int(np.ceil(w/seg))),max(1,int(np.ceil(h/seg))),kind)
def flat(x0,x1,y0,y1,z,tex,tile=2.,up=1,seg=1.,kind=0,c=None,turn=0):
    if c: tex='cje_renk'; r=uvp(c)*2
    else: r=(0,0,(x1-x0)/tile,(y1-y0)/tile)
    n,m=max(1,int(np.ceil((x1-x0)/seg))),max(1,int(np.ceil((y1-y0)/seg)))
    if turn and not c: r=(0,0,(y1-y0)/tile,(x1-x0)/tile); quad((x1,y0,z),(x1,y1,z),(x0,y0,z),tex,r,m,n,kind) if up else quad((x0,y0,z),(x0,y1,z),(x1,y0,z),tex,r,m,n,kind); return
    quad((x0,y0,z),(x1,y0,z),(x0,y1,z),tex,r,n,m,kind) if up else quad((x0,y1,z),(x1,y1,z),(x0,y0,z),tex,r,n,m,kind)
def bx(x0,x1,y0,y1,z0,z1,tex=None,c=None,tile=2.,skip='',seg=1.,kind=0,top=None,tt=2.):
    for f,p,a,b in(('N',y1,x0,x1),('S',y0,x0,x1),('E',x1,y0,y1),('W',x0,y0,y1)):
        if f not in skip: fq(f,p,a,b,z0,z1,tex,tile,None,seg,kind,c)
    if 'T' not in skip: flat(x0,x1,y0,y1,z1,top or tex,tt if top else tile,1,seg,kind,None if top else c)
    if 'B' not in skip: flat(x0,x1,y0,y1,z0,tex,tile,0,seg,kind,c)
def solid(x0,x1,y0,y1,z0,z1,s=0): COLB.append(((x0,y0,z0),(x1,y1,z1),s))
def ramp(p,s=0): COLF.append((np.array(p,'f8'),s))         # four corners, anticlockwise from above
def wall(f,p,a0,a1,z0,z1,tex,tile=2.,holes=(),seg=1.,c=None):
    A=sorted({a0,a1,*[v for h in holes for v in h[:2]]}); Z=sorted({z0,z1,*[v for h in holes for v in h[2:4]]})
    for a,b in zip(A,A[1:]):
        for u,v in zip(Z,Z[1:]):
            if not any(h[0]<=a+1e-6 and b<=h[1]+1e-6 and h[2]<=u+1e-6 and v<=h[3]+1e-6 for h in holes): fq(f,p,a,b,u,v,tex,tile,None,seg,0,c)
def fb(f,p,a0,a1,z0,z1,d0,d1,**k):
    """box on a wall, from depth d0 to d1 in front of it"""
    q=sorted((p+d0,p+d1)) if f in'NE' else sorted((p-d0,p-d1)); bx(*((a0,a1,*q) if f in'NS' else (*q,a0,a1)),z0,z1,**k)
def win(f,p,a0,a1,z0,z1,room,mull=2,deep=.14,fr='dark',w=.055,part=(0,1),trans=0):
    """window: pane set back in the wall, frame, bars; returns the hole"""
    s=1 if f in'NE' else -1; q=p-s*deep; x,y,W,H_=CAM[room]; u0,u1=(x+1+part[0]*(W-2))/1024,(x+1+part[1]*(W-2))/1024; fq(f,q,a0,a1,z0,z1,'cje_cam',rect=(u0,(y+1)/512,u1,(y+H_-1)/512),seg=1.5,kind=5)
    lo,hi=(q,p) if s>0 else (p,q)
    if f in'NS': quad((a0,lo,z0),(a0,hi,z0),(a0,lo,z1),'cje_renk',uvp(fr)*2,1,2) ; quad((a1,hi,z0),(a1,lo,z0),(a1,hi,z1),'cje_renk',uvp(fr)*2,1,2); flat(a0,a1,lo,hi,z0,None,c=fr,seg=2); flat(a0,a1,lo,hi,z1,None,c=fr,up=0,seg=2)
    else: quad((hi,a0,z0),(lo,a0,z0),(hi,a0,z1),'cje_renk',uvp(fr)*2,1,2) ; quad((lo,a1,z0),(hi,a1,z0),(lo,a1,z1),'cje_renk',uvp(fr)*2,1,2); flat(lo,hi,a0,a1,z0,None,c=fr,seg=2); flat(lo,hi,a0,a1,z1,None,c=fr,up=0,seg=2)
    B=[(a0,a0+w,z0,z1),(a1-w,a1,z0,z1),(a0,a1,z0,z0+w),(a0,a1,z1-w,z1)]+[(a0+(a1-a0)*i/mull-w/2,a0+(a1-a0)*i/mull+w/2,z0,z1) for i in range(1,mull)]+([(a0,a1,z1-trans-w/2,z1-trans+w/2)] if trans else [])
    for b in B: fb(f,p,*b,-deep,-deep+.05,c=fr,seg=3,skip={'N':'S','S':'N','E':'W','W':'E'}[f])
    return (a0,a1,z0,z1)
def glass(P,h=1.0,col=1,post=1.2):
    """railing along a line of points: panes on both sides, posts, rail"""
    global CUR
    P=[np.array(p,'f8') for p in P]; K=CUR
    for a,b in zip(P,P[1:]):
        L=np.linalg.norm((b-a)[:2]); n=max(1,int(round(L/post))); u=(b-a)/n; e=np.array([0,0,1.]); CUR='evcam'; g=e*.10
        quad(a+g,b+g,a+e*(h-.06),'cje_renk',uvp('cbright')*2,n,1,3); quad(b+g,a+g,b+e*(h-.06),'cje_renk',uvp('cbright')*2,n,1,3); CUR=K
        d=(b-a)/np.linalg.norm(b-a); s=np.array([-d[1],d[0],0])*.03; t=e*.05; q=e*(h-.05)                        # rail
        for o,v in((q+t+s,-2*s),(q+s,None),(q-s,None)):
            if v is not None: quad(a+o,b+o,a+o+v,'cje_renk',uvp('dark')*2,n,1)
        quad(b+q+s,a+q+s,b+q+s+t,'cje_renk',uvp('dark')*2,n,1); quad(a+q-s,b+q-s,a+q-s+t,'cje_renk',uvp('dark')*2,n,1)
        for i in range(n+1): p=a+u*i; bx(p[0]-.02,p[0]+.02,p[1]-.02,p[1]+.02,p[2],p[2]+h-.05,c='dark',skip='TB',seg=3)
        if col:
            if abs(a[2]-b[2])<.01: lo,hi=np.minimum(a,b),np.maximum(a,b); solid(lo[0]-.04,hi[0]+.04,lo[1]-.04,hi[1]+.04,lo[2],lo[2]+h,45)
            else: ramp((a,b,b+e*h,a+e*h),45); ramp((b,a,a+e*h,b+e*h),45)
def led(f,p,a0,a1,z,c='vbright',h=.045): fq(f,p,a0,a1,z,z+h,None,c=c,seg=1.5,kind=1)
def spot(x,y,z,r=.09): lathe((x,y,z),[(r+.03,0),(r+.03,-.02),(r,-.02)],'grey',10); d=[(x+r*np.cos(-t),y+r*np.sin(-t),z-.021) for t in np.linspace(0,2*np.pi,11)]; add('cje_renk',[[(x,y,z-.021),d[i],d[i+1]] for i in range(10)],[[uvp('gbright')]*3]*10,1)
def sgn(f,p,a0,a1,z0,z1,x,y,w,h,kind=1): fq(f,p,a0,a1,z0,z1,'cje_tabela',rect=((x+1)/512,(y+1)/256,(x+w-1)/512,(y+h-1)/256),seg=1.,kind=kind)
W0,WS,E0,F0,B0=2486.85,2489.30,2502.40,-1689.90,-1713.40; Z0,Z1,Z2,Z3,Z4=12.25,13.76,16.90,17.25,20.20; ZR=20.50
FX0,FX1=2493.20,2493.90
# ---- base, porch, steps
wall('N',F0,W0,2494.0,Z0,Z1,'cje_tas'); wall('N',F0,2496.7,E0,Z0,Z1,'cje_tas'); wall('W',W0,B0,F0,Z0,Z1,'cje_tas'); wall('E',E0,B0,F0,Z0,Z1,'cje_tas'); wall('S',B0,W0,E0,Z0,Z1,'cje_tas')
flat(W0,FX0,-1693.6,F0,Z1,'cje_deck',2.4); flat(W0,WS,B0,-1693.6,Z1,'cje_deck',2.4); flat(FX1,2496.6,-1691.5,F0,Z1,'cje_beton',1.35); flat(2496.6,E0,-1690.4,F0,Z1,'cje_beton'); solid(W0,E0,B0,F0,Z0,Z1,0)
for k in range(6): y=-1687.80-.35*k; z=12.55+.2017*(k+1); bx(2494.0,2496.7,F0-.01,y,Z0,z,tex='cje_beton',skip='SB',seg=1.4); led('N',y+.004,2494.05,2496.65,z-.075,'gbright',.02)
ramp(((2494.0,-1687.8,12.5),(2494.0,F0,Z1),(2496.7,F0,Z1),(2496.7,-1687.8,12.5)),0)
for a,b in((2493.6,2494.0),(2496.7,2497.1)): bx(a,b,-1689.9,-1687.8,Z0,13.95,tex='cje_tas',top='cje_beton',skip='SB'); solid(a,b,-1689.9,-1687.8,Z0,13.95)
# ---- garden wall, hedge, grass
for a,b in((2485.15,2493.6),(2497.1,2501.25)):
    bx(a,b,-1688.35,-1687.95,Z0,13.12,tex='cje_tas',skip='TB'); bx(a-.04,b,-1688.39,-1687.91,13.12,13.20,tex='cje_beton'); solid(a,b,-1688.39,-1687.91,Z0,13.20); led('N',-1687.945,a+.1,b-.1,13.075,'gbright',.025)
    x0=max(a,W0); bx(x0,b,-1688.95,-1688.40,12.4,13.72,tex='cje_cit',tile=1.6,skip='B',seg=.8); solid(x0,b,-1688.95,-1688.40,12.4,13.65,20); flat(x0,b,F0,-1688.9,12.575,'cje_cit',2.6)
sgn('N',-1687.94,2497.35,2498.55,12.56,13.06,256,128,256,128,0)
# ---- stone fin with the number
bx(FX0,FX1,-1693.7,-1689.0,Z0,21.95,tex='cje_tas',skip='B',top='cje_beton'); solid(FX0,FX1,-1693.7,-1689.0,Z0,21.95); sgn('N',-1688.99,2493.27,2493.83,15.55,16.05,0,128,256,128); led('N',-1688.995,2493.23,2493.265,17.4,'vbright',4.3); led('N',-1688.995,2493.835,2493.87,17.4,'vbright',4.3)
# ---- ground floor
h=win('N',-1693.6,2489.55,2492.95,13.80,16.62,'salon',3); wall('N',-1693.6,WS,FX0,Z1,Z2,'cje_siva',3,[h]); solid(WS,FX0,-1693.8,-1693.45,Z1,Z2,45)
DR=(2494.62,2496.19,Z1,16.30); wall('N',-1691.5,FX1,2496.6,Z1,Z2,'cje_ahsap',2.6,[DR]); solid(FX1,DR[0],-1691.9,-1691.5,Z1,Z2); solid(DR[1],2496.6,-1691.9,-1691.5,Z1,Z2); solid(DR[0],DR[1],-1691.9,-1691.5,16.30,Z2)
for a,b in((DR[0]-.07,DR[0]),(DR[1],DR[1]+.07)): fb('N',-1691.5,a,b,Z1,16.37,0,.05,c='dark',seg=2)
fb('N',-1691.5,DR[0]-.07,DR[1]+.07,16.30,16.37,0,.05,c='dark',seg=2); led('N',-1691.44,DR[0]-.07,DR[1]+.07,16.42,'vbright',.04)
VX0,VX1,VY=2494.2,2496.55,-1694.1; flat(VX0,VX1,VY,-1691.5,Z1+.002,'cje_deck',2.); solid(VX0,VX1,VY,-1691.5,Z1-.2,Z1); fq('N',VY,VX0,VX1,Z1,16.5,'cje_cam',rect=((CAM['koridor'][0]+1)/1024,1/512,(CAM['koridor'][0]+CAM['koridor'][2]-1)/1024,(CAM['koridor'][3]-1)/512),kind=5); wall('E',VX0,VY,-1691.5,Z1,16.5,'cje_siva',3); wall('W',VX1,VY,-1691.5,Z1,16.5,'cje_siva',3); flat(VX0,VX1,VY,-1691.5,16.5,'cje_siva',3,up=0); wall('S',-1691.5,VX0,VX1,Z1,16.5,'cje_siva',3,[DR]); solid(VX0,VX1,VY-.3,VY,Z1,16.5); solid(VX0-.2,VX0,VY,-1691.5,Z1,16.5); solid(VX1,VX1+.05,VY,-1691.5,Z1,16.5)
wall('W',2496.6,-1691.5,-1690.4,Z1,Z2,'cje_ahsap',2.6); h=win('N',-1690.4,2498.75,2501.85,14.65,16.35,'mutfak',3); wall('N',-1690.4,2496.6,E0,Z1,Z2,'cje_ahsap',2.6,[h]); solid(2496.6,E0,-1698.,-1690.4,Z1,Z2,0)
fb('N',-1690.4,2496.82,2498.52,15.45,15.95,0,.03,c='dark'); sgn('N',-1690.365,2496.84,2498.50,15.48,15.92,40,0,432,128)
H=[win('W',WS,-1705.6,-1702.4,14.5,16.3,'salon2',2),win('W',WS,-1711.8,-1708.6,14.5,16.3,'mutfak',2)]; wall('W',WS,B0,-1693.6,Z1,Z2,'cje_siva',3,H); H=[win('E',E0,-1707.5,-1704.0,14.4,16.3,'mutfak',3)]; wall('E',E0,B0,-1699.6,Z1,Z2,'cje_siva',3,H); H=[win('S',B0,2491,2494,14.5,16.3,'salon2',2),win('S',B0,2497.5,2500.5,14.5,16.3,'mutfak',2)]; wall('S',B0,WS,E0,Z1,Z2,'cje_siva',3,H); solid(WS,E0,B0,-1694.3,Z1,Z2)
for x in(2487.05,2490.3): bx(x-.09,x+.09,-1690.2,-1690.02,Z1,Z2,c='dark',skip='TB'); solid(x-.09,x+.09,-1690.2,-1690.02,Z1,Z2)
# ---- slab between the floors, balcony over the porch
bx(W0,FX0,-1693.6,-1689.2,Z2,Z3,tex='cje_siva',tile=3,skip='TBS'); fq('S',-1693.6,W0,WS,Z2,Z3,'cje_siva',3.); flat(W0,FX0,-1693.6,-1689.2,Z2,'cje_ahsap',2.6,up=0); flat(W0,FX0,-1693.6,-1689.2,Z3,'cje_deck',2.4); solid(W0,FX0,-1693.6,-1689.2,Z2,Z3); solid(FX1,E0,B0,-1689.2,Z2,Z3); solid(WS,FX1,B0,-1692.2,Z2,Z3)
fq('N',-1689.2,FX1,E0+.1,Z2,Z3,'cje_siva',3.); flat(FX1,E0+.1,-1691.5,-1689.2,Z2,'cje_ahsap',2.6,up=0); fq('E',E0+.1,-1690.84,-1689.2,Z2,Z3,'cje_siva',3.); flat(FX1,E0+.1,-1689.6,-1689.2,Z3,'cje_beton'); flat(E0,E0+.1,-1690.84,-1689.6,Z3,'cje_beton'); flat(E0,E0+.1,-1690.84,-1689.6,Z2,'cje_ahsap',2.6,up=0)
for a,b in((W0,FX0),(FX1,E0+.1)): led('N',-1689.195,a+.02,b-.02,Z2+.02,'vbright',.04)
fq('W',W0-.002,-1693.55,-1689.2,Z2+.02,Z2+.06,None,c='vbright',kind=1)
for x,y in((2488,-1691.4),(2491.4,-1691.4),(2495.4,-1690.3),(2498,-1689.75),(2500.6,-1689.75)): spot(x,y,Z2-.001)
glass([(W0+.05,-1693.5,Z3),(W0+.05,-1689.27,Z3),(FX0,-1689.27,Z3)])
# ---- upper floor
FR=(2495.2,2501.5,17.78,19.85); h=win('N',-1689.6,*FR,'oda',4,deep=.05,trans=.55); wall('N',-1689.6,FX1,E0,Z3,Z4,'cje_siva',3,[h]); fq('E',E0,-1690.84,-1689.6,Z3,Z4,'cje_siva',3.)
for a in((FR[0]-.16,FR[0],FR[2]-.16,FR[3]+.16),(FR[1],FR[1]+.16,FR[2]-.16,FR[3]+.16),(FR[0],FR[1],FR[2]-.16,FR[2]),(FR[0],FR[1],FR[3],FR[3]+.16)): fb('N',-1689.6,*a,-.05,.34,c='dark')
flat(FR[0],FR[1],-1689.60,-1689.30,FR[3]-.005,None,c='gbright',up=0,kind=1,seg=2); solid(FX1,E0,B0,-1689.6,Z3,Z4)
h=win('N',-1692.2,2489.7,2492.9,17.3,19.75,'salon2',2,part=(.28,.98)); wall('N',-1692.2,WS,FX0,Z3,Z4,'cje_ahsap',2.6,[h]); solid(WS,FX0,B0,-1692.2,Z3,Z4)
H=[win('W',WS,-1711.6,-1708.4,17.9,19.6,'oda',2,part=(.2,.8)),win('W',WS,-1705.4,-1702.2,17.9,19.6,'salon2',2)]; wall('W',WS,B0,-1700.6,Z2,Z4,'cje_siva',3,H); wall('W',WS,-1700.6,-1692.2,Z2,Z4,'cje_ahsap',2.6)
H=[win('E',E0,-1696.6,-1694.4,17.05,19.5,'koridor',2),win('E',E0,-1708.2,-1703.4,17.9,19.6,'oda',3)]; wall('E',E0,B0,-1701.0,Z2,Z4,'cje_siva',3,H[1:]); wall('E',E0,-1701.0,-1690.84,Z2,Z4,'cje_ahsap',2.6,H[:1])
H=[win('S',B0,2490.5,2494.5,17.9,19.6,'oda',3,part=(.1,.9)),win('S',B0,2497,2501,17.9,19.6,'salon2',3)]; wall('S',B0,WS,E0,Z2,Z4,'cje_siva',3,H)
# ---- roof
RN=-1689.05; bx(WS,E0+.35,B0-.3,RN,Z4,ZR,c='dark',skip='TB'); flat(WS,E0+.35,B0-.3,RN,Z4,'cje_ahsap',2.6,up=0); solid(WS,E0+.35,B0-.3,RN,Z4,ZR); led('N',RN+.004,WS+.02,FX0,Z4+.02,'vbright',.045); led('N',RN+.004,FX1,E0+.33,Z4+.02,'vbright',.045); led('E',E0+.354,B0,RN-.02,Z4+.02,'vbright',.045)
flat(WS,E0+.35,-1699.2,RN,ZR,'cje_deck',2.4); flat(WS,E0+.35,B0-.3,-1699.2,ZR,'cje_beton',2.)
glass([(WS+.06,-1691.25,ZR),(WS+.06,RN-.06,ZR),(E0+.29,RN-.06,ZR),(E0+.29,B0-.24,ZR),(WS+.06,B0-.24,ZR),(WS+.06,-1692.55,ZR)])
for x,y in((2496.6,-1689.35),(2500.1,-1689.35),(2491.3,-1690.6)): spot(x,y,Z4-.001)
# ---- outside stairs: porch -> landing -> roof
SX,YA,YL=2488.05,-1692.0,-1698.5; n=17
for k in range(n): y1=YA+(YL-YA)*k/n; y0=YL; z0=Z1+(Z3-Z1)*k/n; z1=Z1+(Z3-Z1)*(k+1)/n; fq('N',y1,W0,SX,z0,z1,'cje_beton',seg=1.3); flat(W0,SX,YA+(YL-YA)*(k+1)/n,y1,z1,'cje_beton',seg=1.3); [fq(f,p,YA+(YL-YA)*(k+1)/n,y1,Z1,z1,'cje_siva',3.,seg=1.4) for f,p in(('W',W0),('E',SX))]; led('N',y1+.004,W0+.05,SX-.05,z1-.07,'gbright',.02) if k%2 else 0
ramp(((W0,YA+.2,Z1),(W0,YL,Z3),(SX,YL,Z3),(SX,YA+.2,Z1))); ramp(((W0,YA,Z1),(W0,YL,Z1),(W0,YL,Z3),(W0,YL,Z3))); ramp(((SX,YL,Z1),(SX,YA,Z1),(SX,YL,Z3),(SX,YL,Z3)))
YB_=-1700.15; bx(W0,WS,YB_,YL,Z1,Z3,tex='cje_siva',tile=3,skip='TBE',top=None); flat(W0,WS,YB_,YL,Z3,'cje_beton'); solid(W0,WS,YB_,YL,Z1,Z3)
n=16; X2,YT=2488.12,-1692.5
for k in range(n): y0=YL+(YT-YL)*k/n; y1=YL+(YT-YL)*(k+1)/n; z=Z3+(ZR-Z3)*(k+1)/n; bx(X2,WS,y0,y1+.03,z-.09,z,tex='cje_beton',skip='E',seg=1.3)
for x in(X2+.02,WS-.05):
    a,b=np.array((x,YL,Z3-.02)),np.array((x,YT,ZR-.12)); e=np.array((0,0,.22)); w_=np.array((.05,0,0)); quad(b-e,a-e,b,'cje_renk',uvp('dark')*2,6,1); quad(a-e+w_,b-e+w_,a+w_,'cje_renk',uvp('dark')*2,6,1); quad(a-e,b-e,a-e+w_,'cje_renk',uvp('dark')*2,6,1)
ramp(((X2,YL,Z3),(WS,YL,Z3),(WS,YT-.05,ZR),(X2,YT-.05,ZR))); ramp(((X2,YL,Z3-.2),(X2,YT,ZR-.2),(WS,YT,ZR-.2),(WS,YL,Z3-.2)))
bx(X2,WS,YT,-1691.2,ZR-.16,ZR,tex='cje_beton',skip='E'); solid(X2,WS,YT,-1691.2,ZR-.16,ZR)
glass([(W0+.05,YA,Z1),(W0+.05,YL,Z3)]); glass([(W0+.05,YL,Z3),(W0+.05,YB_+.05,Z3),(WS-.03,YB_+.05,Z3)]); glass([(X2+.04,YL+.05,Z3+.03),(X2+.04,YT,ZR)]); glass([(X2+.04,YT,ZR),(X2+.04,-1691.25,ZR),(WS+.06,-1691.25,ZR)])
bx(W0+.12,W0+.75,B0+.2,YB_-.3,Z1,14.75,tex='cje_cit',tile=1.6,skip='B',seg=.8); solid(W0+.1,W0+.78,B0+.2,YB_-.3,Z1,14.7,20)
# ---- garage
GX0,GX1,GY0,GY1,GZ=2502.40,2509.11,-1699.74,-1690.84,17.00; D0,D1,DZ=2502.44,2508.60,16.12
wall('N',GY1,GX0,GX1,Z0,GZ,'cje_ahsap',2.6,[(GX0,D1+.02,Z0,DZ),(D1+.02,GX1,Z0,GZ)]); bx(D1+.02,GX1+.06,GY1-.3,GY1+.10,Z0,GZ+.12,tex='cje_tas',skip='B'); fb('N',GY1,GX0+.0,D1+.02,DZ,DZ+.10,0,.10,c='dark'); led('N',GY1+.104,GX0+.02,D1,DZ+.03,'vbright',.04)
wall('E',GX1,GY0,GY1,Z0,GZ,'cje_siva',3.); wall('S',GY0,GX0,GX1,Z0,GZ,'cje_siva',3.); fb('N',GY1,GX0,D1+.02,GZ-.02,GZ+.12,-.1,.12,c='dark'); fb('E',GX1,GY0,GY1-.3,GZ-.02,GZ+.12,-.1,.05,c='dark'); fb('S',GY0,GX0,GX1+.05,GZ-.02,GZ+.12,-.1,.05,c='dark'); flat(GX0,GX1,GY0,GY1,GZ,'cje_deck',2.4)
glass([(GX0+.1,GY1-.06,GZ+.05),(GX1-.08,GY1-.06,GZ+.05),(GX1-.08,GY0+.08,GZ+.05),(GX0+.05,GY0+.08,GZ+.05)])
IX0,IX1,IY=2502.46,2508.62,-1698.97; flat(IX0-.05,GX1,GY0,GY1+.05,12.53,'cje_beton',3.); wall('E',IX0,IY,GY1,Z0,DZ+.02,'cje_beton',3.); wall('W',IX1,IY,GY1,Z0,DZ+.02,'cje_beton',3.); wall('N',IY,IX0,IX1,Z0,DZ+.02,'cje_ahsap',2.6); flat(IX0,IX1,IY,GY1,DZ+.02,'cje_siva',3.,up=0); sgn('N',IY+.03,2504.2,2506.9,14.5,15.3,0,0,512,128)
for x in(2503.9,2507.1): flat(x-.07,x+.07,IY+.5,GY1-.6,DZ+.01,None,c='white',up=0,kind=1,seg=2)
for x,f in((IX0+.004,'E'),(IX1-.004,'W')): fq(f,x,IY,GY1-.1,13.2,13.26,None,c='vbright',seg=2,kind=1)
solid(2501.86,2502.44,GY0,GY1,12.4,GZ); solid(2508.62,GX1,GY0,GY1,12.4,GZ); solid(2502.33,2509.09,GY0,GY1,DZ,GZ); solid(2501.95,GX1,GY0,-1698.96,12.4,GZ); solid(2502.0,2509.0,GY0,GY1,12.2,12.53)
fq('E',E0,-1690.90,-1690.4,Z1,Z2,'cje_ahsap',2.6); fq('N',GY1,E0,2502.47,Z0,DZ,None,c='dark',seg=2)
# ---- garage door (a moving thing of its own)
CUR='kapi'; dy0,dy1=-1691.05,-1690.93
bx(2502.44,2508.60,dy0,dy1,12.56,16.12,c='dark',seg=.8)
for i in range(6):
    z0=12.60+i*.583; z1=z0+.545
    for j in range(4):
        x0=2502.50+j*1.52; x1=x0+1.48; g=i==4; bx(x0,x1,dy1,dy1+.025,z0,z1,c='lgrey' if g else 'wood',skip='S',seg=.6); fq('N',dy1+.027,x0+.07,x1-.07,z0+.07,z1-.07,None,c='cream' if g else 'wood',seg=.6,kind=5 if g else 0)
fb('N',dy1+.02,2505.3,2505.74,13.02,13.07,0,.05,c='steel'); CUR='ev'
# ---- roof garden: pergola with a corner sofa, jacuzzi, loungers, parasol, bar
PX0,PX1,PY0,PY1,PZ=2496.6,2501.9,-1705.2,-1699.8,23.0
for x in(PX0,PX1):
    for y in(PY0,PY1): bx(x-.08,x+.08,y-.08,y+.08,ZR,PZ,tex='cje_ahsap',tile=2.6,skip='TB'); solid(x-.08,x+.08,y-.08,y+.08,ZR,PZ)
for y in(PY0,PY1): bx(PX0-.35,PX1+.35,y-.06,y+.06,PZ,PZ+.2,tex='cje_ahsap',tile=2.6,seg=2)
for i in range(13): x=PX0-.2+(PX1-PX0+.4)*i/12; bx(x-.035,x+.035,PY0-.35,PY1+.35,PZ+.2,PZ+.32,tex='cje_ahsap',tile=2.6,seg=2.2)
solid(PX0-.3,PX1+.3,PY0-.3,PY1+.3,PZ+.1,PZ+.32); led('N',PY1+.064,PX0-.3,PX1+.3,PZ+.08,'vbright',.04)
for i in range(1,12): x=PX0+(PX1-PX0)*i/12; z=PZ-.12-.22*np.sin(np.pi*i/12); lathe((x,PY1,z),[(0,-.05),(.05,0),(0,.05)],'gbright',6,kind=1); bx(x-.004,x+.004,PY1-.004,PY1+.004,z+.05,PZ,c='black',skip='TB')
flat(PX0-.1,PX1+.1,PY0-.1,PY1+.1,ZR+.012,'cje_deck',2.4)
def sofa(x0,x1,y0,y1,b):
    bx(x0,x1,y0,y1,ZR+.02,ZR+.26,tex='cje_ahsap',tile=2.6,skip='B'); bx(x0+.03,x1-.03,y0+.03,y1-.03,ZR+.26,ZR+.45,tex='cje_kumas',tile=.9,skip='B'); q=.2; r=dict(E=(x1-q,x1,y0,y1),S=(x0,x1,y0,y0+q),W=(x0,x0+q,y0,y1))[b]; bx(*r,ZR+.45,ZR+.86,tex='cje_kumas',tile=.9,skip='B'); solid(x0,x1,y0,y1,ZR,ZR+.45); solid(*r,ZR+.45,ZR+.86)
sofa(2500.75,2501.7,-1705.0,-1700.6,'E'); sofa(2497.0,2500.75,-1705.0,-1704.05,'S')
for x,y,c in((2497.6,-1704.6,'violet'),(2499.9,-1704.6,'cyan'),(2501.3,-1701.2,'violet'),(2501.3,-1703.4,'gold')): bx(x-.2,x+.2,y-.1,y+.1,ZR+.46,ZR+.82,c=c)
bx(2498.3,2499.8,-1702.8,-1701.6,ZR+.02,ZR+.36,tex='cje_tas',skip='B',top='cje_beton'); solid(2498.3,2499.8,-1702.8,-1701.6,ZR,ZR+.36); flat(2498.65,2499.45,-1702.4,-1702.0,ZR+.365,None,c='orange',kind=1)
for i in range(7): x=2498.7+.11*i; hh=.10+.09*RND.random(); [quad((x,-1702.2,ZR+.36),(x+.12,-1702.2,ZR+.36),(x+.03,-1702.2,ZR+.36+hh),'cje_renk',uvp('yellow' if i%2 else 'orange')*2,kind=1)]
JX0,JX1,JY0,JY1=2490.2,2493.0,-1711.9,-1709.1; bx(JX0,JX1,JY0,JY1,ZR,ZR+.82,tex='cje_ahsap',tile=2.6,skip='TB')
for a in((JX0-.04,JX1+.04,JY0-.04,JY0+.28),(JX0-.04,JX1+.04,JY1-.28,JY1+.04),(JX0-.04,JX0+.28,JY0+.28,JY1-.28),(JX1-.28,JX1+.04,JY0+.28,JY1-.28)): bx(*a,ZR+.82,ZR+.90,c='white')
flat(JX0+.28,JX1-.28,JY0+.28,JY1-.28,ZR+.74,'cje_su',2.2,kind=5); solid(JX0,JX1,JY0,JY1,ZR,ZR+.6)
for a in((JX0,JX1,JY0,JY0+.28),(JX0,JX1,JY1-.28,JY1),(JX0,JX0+.28,JY0,JY1),(JX1-.28,JX1,JY0,JY1)): solid(*a,ZR,ZR+.9)
for i,z in enumerate((.3,.6)): bx(JX1,JX1+.7-.35*i,JY0+.7,JY1-.7,ZR+.3*i,ZR+z,tex='cje_deck',skip='WB'); solid(JX1,JX1+.7-.35*i,JY0+.7,JY1-.7,ZR,ZR+z)
led('E',JX1+.004,JY0+.05,JY1-.05,ZR+.76,'cbright',.03); led('N',JY1+.004,JX0+.05,JX1-.05,ZR+.76,'cbright',.03)
for x in(2491.0,2493.6):
    y0,y1=-1697.6,-1695.8; bx(x-.36,x+.36,y0,y1,ZR+.22,ZR+.30,tex='cje_ahsap',tile=2.6,skip=''); [bx(x+a-.03,x+a+.03,y+-.03,y+.03,ZR,ZR+.22,tex='cje_ahsap',skip='TB') for a in(-.3,.3) for y in(y0+.1,y1-.1)]; bx(x-.33,x+.33,y0+.02,y1,ZR+.30,ZR+.40,tex='cje_tente',tile=.66,skip='B')
    a,b=np.array((x-.33,y0+.02,ZR+.36)),np.array((x+.33,y0+.02,ZR+.36)); u=np.array((0,-.50,.55)); quad(b+u*0,a,b+u,'cje_ahsap',(0,0,.25,.3)); quad(a,b,a+u,'cje_tente',(0,0,1,1)); quad(b,a,b+u,'cje_ahsap',(0,0,.25,.3)); solid(x-.36,x+.36,y0-.4,y1,ZR,ZR+.42)
px,py=2492.3,-1696.9; lathe((px,py,ZR),[(.28,0),(.28,.08),(.035,.10),(.03,2.55)],'steel',10); solid(px-.06,px+.06,py-.06,py+.06,ZR,ZR+2.4)
A=[(px+1.45*np.cos(t),py+1.45*np.sin(t),ZR+2.15) for t in np.linspace(0,2*np.pi,9)]; T_=(px,py,ZR+2.65)
for i in range(8): c=(.02,.98) if i%2 else (.52,.6); u=(.06 if i%2 else .19); add('cje_tente',[[T_,A[i],A[i+1]],[T_,A[i+1],A[i]]],[[(u,.1),(u-.03,.9),(u+.03,.9)],[(u,.1),(u+.03,.9),(u-.03,.9)]])
bx(2495.2,2501.9,-1713.3,-1712.6,ZR,ZR+.95,tex='cje_tas',skip='B',top='cje_beton'); solid(2495.2,2501.9,-1713.3,-1712.6,ZR,ZR+.95); bx(2498.6,2499.9,-1713.15,-1712.7,ZR+.95,ZR+1.25,c='dark'); bx(2495.5,2496.3,-1713.2,-1712.75,ZR+.95,ZR+.97,c='steel')
for x in(2496.8,2497.4,2498.0): bx(x-.16,x+.16,-1712.2,-1711.88,ZR+.62,ZR+.68,c='violet'); lathe((x,-1712.04,ZR),[(.17,0),(.17,.03),(.03,.05),(.03,.62)],'steel',8)
for a in((2489.6,2490.2,-1690.0,-1689.4),(2494.4,2498.4,-1689.95,-1689.4),(2489.55,2490.05,-1707.5,-1701.5),(2502.0,2502.5,-1711.5,-1706.2)): bx(*a,ZR,ZR+.45,tex='cje_beton',skip='B'); bx(a[0]+.05,a[1]-.05,a[2]+.05,a[3]-.05,ZR+.45,ZR+.95,tex='cje_cit',tile=1.6,skip='B',seg=.8); solid(*a,ZR,ZR+.9,20)
for x0 in(2494.4,): pass
# dish + machines at the back
bx(2494.0,2494.9,-1713.2,-1712.4,ZR,ZR+.8,c='lgrey',skip='B'); solid(2494.0,2494.9,-1713.2,-1712.4,ZR,ZR+.8)
# garden lights
for x in(2487.6,2490.2,2492.8,2499.2,2500.9): bx(x-.05,x+.05,-1689.35,-1689.25,12.5,13.0,c='dark',skip='B'); bx(x-.052,x+.052,-1689.352,-1689.248,12.86,12.95,c='gbright',kind=1,skip='TB')
for x in(2494.25,2496.48): fb('N',-1691.5,x-.05,x+.05,15.3,15.75,0,.07,c='gbright',kind=1)
fb('N',-1693.6,2489.38,2489.46,15.2,15.6,0,.07,c='gbright',kind=1)
# ---- the far view
CUR='evlod'
def L(x0,x1,y0,y1,z0,z1,t,top='cje_beton',skip='B',tile=3.): bx(x0,x1,y0,y1,z0,z1,tex=t,tile=tile,skip=skip+'T',seg=12); flat(x0,x1,y0,y1,z1,top,3.,seg=12)
L(W0,E0,B0,F0,Z0,Z1,'cje_tas'); L(WS,E0,B0,-1693.6,Z1,Z4,'cje_siva'); L(2496.6,E0,-1693.6,-1690.4,Z1,Z2,'cje_ahsap',skip='BS'); L(2493.9,E0,-1693.6,-1689.4,Z2,Z4,'cje_siva',skip='S'); L(W0,2493.2,-1693.6,-1689.2,Z2,Z3,'cje_siva',skip=''); L(FX0,FX1,-1693.7,-1689.0,Z0,21.95,'cje_tas'); L(WS,E0+.35,B0-.3,RN,Z4,ZR,'cje_tas',skip=''); L(2502.3,GX1,GY0,GY1,Z0,GZ,'cje_siva',top='cje_deck'); L(W0,WS,-1700.15,-1695.5,Z1,16.6,'cje_siva'); L(PX0,PX1,PY0,PY1,PZ,PZ+.3,'cje_ahsap',top='cje_ahsap',skip='')
fq('N',GY1+.03,D0,D1,12.5,DZ,'cje_ahsap',2.6,seg=12); fq('N',-1693.56,2489.5,2493.,13.8,16.6,None,rect=None,c='gold',seg=12) if 0 else None
for f,p,a0,a1,z0,z1,r in(('N',-1689.37,2495.2,2501.5,17.78,19.85,'oda'),('N',-1693.56,2489.55,2492.95,13.8,16.6,'salon'),('N',-1692.0,2489.7,2492.9,17.3,19.7,'salon2'),('N',-1690.36,2498.75,2501.85,14.65,16.35,'mutfak'),('E',E0+.03,-1708.2,-1703.4,17.9,19.6,'oda'),('W',WS-.03,-1711.6,-1708.4,17.9,19.6,'oda'),('W',WS-.03,-1705.4,-1702.2,17.9,19.6,'salon2'),('S',B0-.03,2490.5,2494.5,17.9,19.6,'oda'),('S',B0-.03,2497,2501,17.9,19.6,'salon2')): x,y,w,h_=CAM[r]; fq(f,p,a0,a1,z0,z1,'cje_cam',rect=((x+1)/1024,(y+1)/512,(x+w-1)/1024,(y+h_-1)/512),seg=12,kind=5)
fq('N',-1691.4,2494.62,2496.19,Z1,16.3,None,c='wood',seg=12)
# ================================================ out
o={}; K=[]; tot={}
for i,((m,t,k),L_) in enumerate(G3.items()):
    P=np.concatenate([a for a,_ in L_]); U=np.concatenate([b for _,b in L_]); a=np.linalg.norm(np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]),axis=1); s=a>1e-7; o[f'P{len(K)}'],o[f'U{len(K)}']=P[s],U[s]; K.append(f'{m}|{t}|{k}'); tot[m]=tot.get(m,0)+int(s.sum())
o['keys']=np.array(K); np.savez('ev.npz',**o); json.dump(dict(box=[[list(a),list(b),s] for a,b,s in COLB],face=[[p.tolist(),s] for p,s in COLF]),open('evcol.json','w')); print('triangles',tot,'boxes',len(COLB),'faces',len(COLF)*2)
