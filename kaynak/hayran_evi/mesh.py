# -*- coding: utf-8 -*-
"""the fan room, built from simple shapes and the game's own props. x east, y north, z up; the door is in the south wall.
   kind: 0 lit by the room, 1 glows by itself, 2 see-through and glowing, 3 see-through glass"""
import sys; sys.argv=['x']
from plook import *; import json; from PIL import Image
from tex import PAL
SG=json.load(open('signs.json')); PK=list(PAL); G3={}; COLB=[]       # collision boxes: lo, hi, surface
CUR='oda'
def add(tex,P,U,kind=0,N=None):
    P=np.asarray(P,'f8').reshape(-1,3,3); U=np.asarray(U,'f8').reshape(-1,3,2); G3.setdefault((CUR,tex,kind),[]).append((P,U))
def uvp(c): i=PK.index(c); return ((i%8)*16+8)/128,((i//8)*16+8)/128
def quad(a,b,d,tex,r=(0,0,1,1),n=1,m=1,kind=0):
    """a bottom left, b bottom right, d top left, seen from the front"""
    a,b,d=[np.array(v,'f8') for v in(a,b,d)]; u,v=b-a,d-a; P=[];U=[]
    for j in range(m):
        for i in range(n):
            q=[a+u*(i+x)/n+v*(j+y)/m for x,y in((0,0),(1,0),(1,1),(0,1))]; t=[(r[0]+(r[2]-r[0])*(i+x)/n,r[3]+(r[1]-r[3])*(j+y)/m) for x,y in((0,0),(1,0),(1,1),(0,1))]
            P+=[[q[0],q[1],q[2]],[q[0],q[2],q[3]]]; U+=[[t[0],t[1],t[2]],[t[0],t[2],t[3]]]
    add(tex,P,U,kind)
def box(lo,hi,c,tex=None,kind=0,skip='',seg=.8,tile=None):
    """plain coloured box, or a textured one with `tile` metres per picture; skip faces by letter (xXyYzZ, capital = far side)"""
    lo,hi=np.array(lo,'f8'),np.array(hi,'f8'); F={'x':((0,1,0),(0,0,0),(0,1,1)),'X':((1,0,0),(1,1,0),(1,0,1)),'y':((0,0,0),(1,0,0),(0,0,1)),'Y':((1,1,0),(0,1,0),(1,1,1)),'z':((0,1,0),(1,1,0),(0,0,0)),'Z':((0,0,1),(1,0,1),(0,1,1))}
    for k,(a,b,d) in F.items():
        if k in skip: continue
        a,b,d=[lo+(hi-lo)*np.array(v) for v in(a,b,d)]; w,h=np.linalg.norm(b-a),np.linalg.norm(d-a); n,m=max(1,int(np.ceil(w/seg))),max(1,int(np.ceil(h/seg)))
        if tex: quad(a,b,d,tex,(0,0,w/tile,h/tile),n,m,kind)
        else: u,v=uvp(c); quad(a,b,d,'tev_renk',(u,v,u,v),n,m,kind)
def lathe(c,prof,col,seg=20,tex=None,kind=0,ax='z',a0=0,a1=2*np.pi,vr=(0,1)):
    """turned shape: prof = [(radius,height)...]; ax the axis it is turned around"""
    c=np.array(c,'f8'); P=[];U=[]; A=np.linspace(a0,a1,seg+1); R={'z':lambda r,a,h:(r*np.cos(a),r*np.sin(a),h),'x':lambda r,a,h:(h,r*np.cos(a),r*np.sin(a)),'y':lambda r,a,h:(r*np.sin(a),h,r*np.cos(a))}[ax]; L=len(prof)-1
    for j in range(L):
        (r0,h0),(r1,h1)=prof[j],prof[j+1]
        for i in range(seg):
            q=[c+R(r0,A[i],h0),c+R(r0,A[i+1],h0),c+R(r1,A[i+1],h1),c+R(r1,A[i],h1)]
            if tex: t=[(i/seg,vr[1]+(vr[0]-vr[1])*j/L),((i+1)/seg,vr[1]+(vr[0]-vr[1])*j/L),((i+1)/seg,vr[1]+(vr[0]-vr[1])*(j+1)/L),(i/seg,vr[1]+(vr[0]-vr[1])*(j+1)/L)]
            else: t=[uvp(col)]*4
            if r0>1e-6: P.append([q[0],q[1],q[2]]); U.append([t[0],t[1],t[2]])
            if r1>1e-6: P.append([q[0],q[2],q[3]]); U.append([t[0],t[2],t[3]])
    add(tex or 'tev_renk',P,U,kind)
def disc(c,r,tex,kind=0,seg=40,ax='z',rings=1,ru=.5):
    """flat round picture facing +ax (or -x for 'mx')"""
    c=np.array(c,'f8'); P=[];U=[]
    f={'z':lambda a,q:(q*np.cos(a),q*np.sin(a),0),'mx':lambda a,q:(0,-q*np.cos(a),q*np.sin(a)),'my':lambda a,q:(q*np.cos(a),0,q*np.sin(a)),'x':lambda a,q:(0,q*np.cos(a),q*np.sin(a))}[ax]
    for j in range(rings):
        q0,q1=r*j/rings,r*(j+1)/rings
        for i in range(seg):
            a,b=2*np.pi*i/seg,2*np.pi*(i+1)/seg; pt=lambda an,q:(c+f(an,q),(.5+ru*q/r*np.cos(an),.5-ru*q/r*np.sin(an))); p=[pt(a,q0),pt(a,q1),pt(b,q1),pt(b,q0)]
            P.append([p[0][0],p[1][0],p[2][0]]); U.append([p[0][1],p[1][1],p[2][1]])
            if j: P.append([p[0][0],p[2][0],p[3][0]]); U.append([p[0][1],p[2][1],p[3][1]])
    add(tex,P,U,kind)
def sign(n,a,b,d,kind=1): x,y,w,h=SG[n]; quad(a,b,d,'tev_tabela',((x+1)/1024,(y+1)/1024,(x+w-1)/1024,(y+h-1)/1024),kind=kind)
def rz(a): a=np.radians(a); return np.array([[np.cos(a),-np.sin(a),0],[np.sin(a),np.cos(a),0],[0,0,1]])
TEXOUT={}
TINT={'cj-couchl1':(112,58,190),'cj_brown_wool':(120,60,200),'cj_red_fabric':(150,70,220),'blak_speaker':(46,40,60)}        # our colours on the sofa, bean bag and stool
def place(n,at,yaw=0,s=1.,R=None,kind=0,swap=None):
    """one of the game's own props"""
    o,T,(m,t)=prop(n); Q=rz(yaw) if R is None else R
    for V,g in o:
        W=V@Q.T*s+np.array(at)
        for i,(col,tn) in enumerate(g['mats']):
            q=g['tri'][g['mat']==i]
            if not len(q): continue
            k=tn.lower()
            if swap and k in swap: k2=swap[k]; add(k2,W[q],g['uv'][q],kind); continue
            if not tn or k not in T:
                c=np.array(col[:3],'f4'); c=min(PAL,key=lambda z:np.abs(np.array(PAL[z])-c).sum()); add('tev_renk',W[q],np.tile(uvp(c),(len(q),3,1)),kind); continue
            nm=('k_'+k.replace('(','').replace(')',''))[:24]; nm=k if k[:3]=='tp_' else nm
            if nm not in TEXOUT:
                im=decode_(T[k]); TEXOUT[nm]=1
                if k in TINT: a=np.array(im).astype('f4'); l=a[...,:3].mean(2); l=l/max(l.mean(),1); a[...,:3]=np.clip(np.array(TINT[k])*l[...,None],0,255); im=Image.fromarray(a.astype('u1'),'RGBA')
                if k=='tp_jetpack': im=im.resize((512,512),Image.LANCZOS)
                if max(im.size)>128 and k[:3]!='tp_': im=im.resize((im.width*128//max(im.size),im.height*128//max(im.size)),Image.LANCZOS)
                al=np.array(im)[...,3].min()<250; (im if al else im.convert('RGB')).save(f'tx/{nm}.png')
            if n=='jetpack': gc=next(c for v,_,_,_,c,_ in JC if len(v)==len(g['V']) and abs(v-g['V']).max()<1e-4); gl=gc[q][...,0].min(1)>250; add(nm,W[q][gl],g['uv'][q][gl],1); q=q[~gl]       # the lit rings shine by themselves
            add(nm,W[q],g['uv'][q],kind)
def decode_(t):
    for f in(rd(_txd(t)),): pass
def _noop(): pass
from txdlib import decode
import plook
_o=plook.textures
YENI='D:/GTASA_Yedek/Topal_silah_kaynak/out/'; JC=__import__('jetoku').rd(YENI+'jetpack.dff')[0]
def prop(n):
    n=n.lower(); y=__import__('os').path.exists(YENI+n+'.dff'); fr,P=C.dff(open(YENI+n+'.dff','rb').read() if y else rd(n+'.dff')); t=BY[n][1] if n in BY else n; b=open(YENI+n+'.txd','rb').read() if y else rd(t+'.txd'); T={x['name'].lower():(b,x) for x in _o(b)}; out=[]
    for f,g in P:
        if 'flash' in fr[f][0].lower(): continue
        M=fr[f][1] if fr[f][2]>=0 else np.eye(4); out.append(((np.c_[g['V'],np.ones(len(g['V']))]@M)[:,:3],g))
    return out,T,(n,t)
def decode_(bx): return decode(*bx).convert('RGBA')
def solid(lo,hi,s=0): COLB.append((tuple(lo),tuple(hi),s))
def frame(a,b,d,w=.05,t=.045,c='gold'):
    """picture frame around the rectangle a,b,d (bars stand out of the wall)"""
    a,b,d=[np.array(v,'f8') for v in(a,b,d)]; u=(b-a)/np.linalg.norm(b-a); v=(d-a)/np.linalg.norm(d-a); n=np.cross(u,v); W,Hh=np.linalg.norm(b-a),np.linalg.norm(d-a); x=uvp(c)
    def bar(p,q,r,s):       # outer p q, inner s r: front, and the outer side
        f=n*t; add('tev_renk',[[p+f,q+f,r+f],[p+f,r+f,s+f],[p,q,q+f],[p,q+f,p+f]],np.tile(x,(4,3,1)))
        g=n*.004; add('tev_renk',[[s+f,r+f,r+g],[s+f,r+g,s+g]],np.tile(uvp('gdark'),(2,3,1)))
    O=[a-u*w-v*w,b+u*w-v*w,b+u*w+v*(Hh+w),a-u*w+v*(Hh+w)]; I_=[a,b,b+v*Hh,d]
    for i in range(4): j=(i+1)%4; bar(O[i],O[j],I_[j],I_[i])
# ================================================ the shell
X,Y,Z=7.,5.5,4.
nx,ny=28,22
quad((-X,-Y,0),(X,-Y,0),(-X,Y,0),'tev_zemin',(0,0,2*X/2.6,2*Y/2.6),nx,ny); solid((-X-.4,-Y-.4,-.5),(X+.4,Y+.4,0),72)
quad((-X,Y,Z),(X,Y,Z),(-X,-Y,Z),'tev_tavan',(0,0,X,Y),14,11); solid((-X-.4,-Y-.4,Z),(X+.4,Y+.4,Z+.4))
W_=[((-X,Y),(X,Y)),((X,Y),(X,-Y)),((X,-Y),(-X,-Y)),((-X,-Y),(-X,Y))]
GX,GW=5.32,.60      # the way into the wardrobe room (north wall)
DW=.62      # half width of the door opening
for k,(a,b) in enumerate(W_):
    L=np.hypot(b[0]-a[0],b[1]-a[1]); n=int(round(L/.5)); parts=[(0,L)] if k in(1,3) else [(0,X-DW),(X+DW,L)] if k==2 else [(0,X+GX-GW),(X+GX+GW,L)]; dr=np.array([(b[0]-a[0])/L,(b[1]-a[1])/L])
    for s,e in parts:
        p=np.array(a)+dr*s; q=np.array(a)+dr*e; n=max(1,int(round((e-s)/.5)))
        quad((*p,0),(*q,0),(*p,1.05),'tev_lambri',(s/1.5,0,e/1.5,1),n,2); quad((*p,1.05),(*q,1.05),(*p,Z),'tev_duvar',(s/2.9,0,e/2.9,2.95/2.9),n,6)
    nrm=np.array([dr[1],-dr[0]]); p,q=np.array(a),np.array(b)       # glowing strip below the ceiling, with a small ledge
    for z0,z1,o_,tx,kd in((3.66,3.74,.10,'tev_serit',1),):
        quad((*(p+nrm*o_),z0),(*(q+nrm*o_),z0),(*(p+nrm*o_),z1),tx,(0,0,L/4,1),int(L),1,kd)
    quad((*(p+nrm*.12),3.56),(*(q+nrm*.12),3.56),(*(p+nrm*.12),3.66),'tev_renk',uvp('vdark')*2,int(L),1); quad((*p,3.56),(*q,3.56),(*(p+nrm*.12),3.56),'tev_renk',uvp('vdark')*2,int(L),1)   # the second one faces down
    quad((*(p+nrm*.12),3.66),(*(q+nrm*.12),3.66),(*p,3.66),'tev_renk',uvp('vdark')*2,int(L),1)
solid((-X-.4,Y,0),(GX-GW,Y+.2,Z)); solid((GX+GW,Y,0),(X+.4,Y+.2,Z)); solid((GX-GW,Y,2.2),(GX+GW,Y+.2,Z)); solid((-X-.4,-Y-.4,0),(X+.4,-Y,Z)); solid((-X-.4,-Y,0),(-X,Y,Z)); solid((X,-Y,0),(X+.4,Y,Z))
# door
quad((DW,-Y,2.15),(-DW,-Y,2.15),(DW,-Y,Z),'tev_duvar',((X-DW)/2.9,0,(X+DW)/2.9,1.85/2.9),2,4); quad((DW,-Y-.08,0),(-DW,-Y-.08,0),(DW,-Y-.08,2.15),'tev_kapi',(1,0,0,1),2,4)
for s in(-1,1): box((min(s*DW,s*(DW+.12)),-Y-.08,0),(max(s*DW,s*(DW+.12)),-Y+.06,2.27),'wood',skip='yz')
box((-DW,-Y-.08,2.15),(DW,-Y+.06,2.27),'wood',skip='y'); sign('cikis',(.45,-Y+.07,2.42),(-.45,-Y+.07,2.42),(.45,-Y+.07,2.74)); box((-.48,-Y,2.39),(.48,-Y+.065,2.77),'black',skip='y')
quad((-.62,-5.15,.012),(.62,-5.15,.012),(-.62,-4.42,.012),'tev_tabela',(514/1024,648/1024,1022/1024,844/1024),2,2)
# lamps in the ceiling
for x in(-4.4,0,4.4):
    for y in(-2.6,2.2): box((x-.62,y-.32,Z-.05),(x+.62,y+.32,Z),'dark',skip='Z'); quad((x-.55,y+.25,Z-.055),(x+.55,y+.25,Z-.055),(x-.55,y-.25,Z-.055),'tev_renk',uvp('white')*2,2,1,1)
# ================================================ the middle: rug and the pedestal of the golden statue
disc((0,-.9,.010),2.25,'tev_hali',seg=40,rings=5)
P0=(0,-.9,0); lathe(P0,[(.98,0),(.98,.16),(.90,.18),(.80,.18),(.80,.50),(.84,.53),(.84,.60),(0,.60)],'wdark',32); lathe(P0,[(.985,.05),(.985,.11)],'cbright',32,kind=1); lathe(P0,[(.845,.545),(.845,.585)],'vbright',32,kind=1)
sign('plaket',(-.36,-.9-.815,.21),(.36,-.9-.815,.21),(-.36,-.9-.815,.49),0); solid((-.72,-1.62,0),(.72,-.18,.60)); solid((-.98,-1.2,0),(.98,-.6,.18)); solid((-.35,-1.25,.6),(.35,-.55,2.4))
# ================================================ the points shop on the north wall
cy0,cy1=3.10,3.80; hw=3.0
box((-hw,cy0,0),(hw,cy1,1.0),'vdark',skip='zZ',seg=.5); box((-hw-.06,cy0-.07,1.0),(hw+.06,cy1+.04,1.07),'black',seg=.5); box((-hw-.02,cy0-.02,.0),(hw+.02,cy1,.10),'black',skip='zY')
for k in range(12): x=-hw+.04+k*.5; box((x,cy0-.028,.16),(x+.42,cy0,.93),'violet' if k%2 else 'vdark',skip='Yz',seg=.45)
quad((-hw,cy0-.072,.955),(hw,cy0-.072,.955),(-hw,cy0-.072,.995),'tev_serit',(0,0,2,1),6,1,1); sign('dukkan',(-1.35,cy0-.045,.30),(1.35,cy0-.045,.30),(-1.35,cy0-.045,.70)); box((-1.4,cy0-.04,.26),(1.4,cy0,.74),'black',skip='Y'); solid((-hw,cy0-.05,0),(hw,cy1,1.07),43)
place('cj_till' if 'cj_till' in BY else 'shop_till',(2.5,3.45,1.07),180)
# things on the counter: hearts, pills, armour
for k,x,n,s in((4,-2.45,'health',1.6),(3,-1.72,'bodyarmour',1.4),(5,1.72,'AMMO',1.)):
    q=SG['f%d'%k]; quad((x-.31,cy0-.05,.70),(x+.31,cy0-.05,.70),(x-.31,cy0-.05,.916),'tev_tabela',((q[0]+1)/1024,(q[1]+1)/1024,(q[0]+255)/1024,(q[1]+88)/1024),kind=1)
    if n=='AMMO': [box((x-.2+a,3.32,1.07+b),(x-.02+a,3.54,1.21+b),c,seg=.3) for a,b,c in((0,0,'gold'),(.2,0,'green'),(.1,.14,'red'))]; [quad((x-.2+a,3.318,1.07+b),(x-.02+a,3.318,1.07+b),(x-.2+a,3.318,1.21+b),'tp_mermi',(0,i*170/512+.002,1,(i+1)*170/512-.004)) for i,(a,b) in enumerate(((0,0),(.2,0),(.1,.14)))]; continue
    place(n,(x,3.42,1.07+.17*s+.06),180,s); lathe((x,3.42,1.07),[(.17,0),(.17,.04),(0,.04)],'gold',16)
# wall with the goods
yb=Y-.06; box((-3.3,yb-.06,1.15),(3.3,Y,2.84),'dark',skip='Y',seg=.5)
for s in(-1,1): box((min(s*3.3,s*3.42),yb-.16,0),(max(s*3.3,s*3.42),Y,2.84),'wood',skip='Yz',seg=.5)
box((-3.42,yb-.16,2.84),(3.42,Y,2.94),'wood',skip='Y',seg=.5); box((-3.3,yb-.20,0),(3.3,Y,.95),'wood',skip='Yz',seg=.6); box((-3.34,yb-.24,.95),(3.34,Y,1.0),'wdark',skip='Y',seg=.6); solid((-3.42,yb-.2,0),(3.42,Y,1.0),43)
wy=yb-.085; e=np.eye(3)
def hang(n,x,z,s,flip=0,tilt=0):      # a gun on the wall, seen from the side: barrel to the left or right
    o,_,_=prop(n); V=np.concatenate([v for v,_ in o]); c=(V.min(0)+V.max(0))/2*[1,1,1]; R=rz(180) if flip else e; q=np.radians(tilt); R=R@np.array([[np.cos(q),0,np.sin(q)],[0,1,0],[-np.sin(q),0,np.cos(q)]]); W=V@R.T; c=(W.min(0)+W.max(0))/2; d=(V[:,1].max()-V[:,1].min())/2*s; place(n,(x-c[0]*s,wy-d-.03-c[1]*s,z-c[2]*s),0,s,R)
hang('minigun',-2.15,2.22,1.3,0,20.9); hang('rocketla',0.0,2.48,1.35); hang('heatseek',0.0,1.95,1.3,1); hang('m4',2.2,2.54,1.3); hang('chnsaw',2.25,1.98,1.15,1); hang('katana',-.0,1.45,1.0) if 0 else None
for k,(i,x,z) in enumerate(((0,-2.15,1.56),(1,0.,1.56),(7,2.2,1.50))):
    X0=x-.36; q=SG['f%d'%i]; quad((X0,wy-.006,z-.125),(X0+.72,wy-.006,z-.125),(X0,wy-.006,z+.125),'tev_tabela',((q[0]+1)/1024,(q[1]+1)/1024,(q[0]+255)/1024,(q[1]+88)/1024),kind=1)
# big neon name
CUR='cam'; quad((-2.6,Y-.10,3.06),(2.6,Y-.10,3.06),(-2.6,Y-.10,3.06+1.3*.0+.62),'tev_neon',(0,.08,1,.92),8,1,2) if 0 else None; CUR='oda'
# jet pack in the north-west corner: turned so that its back, the side with the name, looks into the room
jx,jy=-5.75,4.35; lathe((jx,jy,0),[(.67,0),(.67,.34),(.61,.38),(0,.38)],'dark',24); lathe((jx,jy,0),[(.675,.10),(.675,.16)],'cbright',24,kind=1); lathe((jx,jy,2.35),[(0,.0),(.63,0),(.67,.04),(.67,.30),(0,.30)][1:],'dark',24); lathe((jx,jy,2.35),[(0,.001),(.54,.001)][::-1],'cbright',24,kind=1)
R=rz(38); c=np.array((jx,jy,0)); q=c+R@np.array((0,.059,1.42)); place('jetpack',tuple(q),38,1.0); q=c+R@np.array((0,-.22,.38)); lathe(tuple(q),[(.045,0),(.045,.78)],'steel',8); lathe(tuple(q),[(.12,0),(.12,.03),(.05,.05)],'steel',12); q=SG['f2']; f=lambda x,z:c+R@np.array((x,-.695,z)); quad(f(-.3,.43-.36),f(.3,.43-.36),f(-.3,.64-.36),'tev_tabela',((q[0]+1)/1024,(q[1]+1)/1024,(q[0]+255)/1024,(q[1]+88)/1024),kind=1); solid((jx-.55,jy-.55,0),(jx+.55,jy+.55,2.65),45)
CUR='cam'; lathe((jx,jy,.38),[(.62,0),(.62,1.97)],'cbright',24,kind=3); CUR='oda'
# ================================================ dance floor, west
dx0,dx1,dy0,dy1=-6.2,-2.6,-4.3,-.7; DZ=.12; box((dx0-.12,dy0-.12,0),(dx1+.12,dy1+.12,DZ-.02),'black',skip='z',seg=.6); n=6; st=(dx1-dx0)/n; solid((dx0-.12,dy0-.12,0),(dx1+.12,dy1+.12,DZ),45)
for a,b in(((dx0-.125,dy0-.125),(dx1+.125,dy0-.125)),((dx1+.125,dy0-.125),(dx1+.125,dy1+.125)),((dx1+.125,dy1+.125),(dx0-.125,dy1+.125)),((dx0-.125,dy1+.125),(dx0-.125,dy0-.125))): quad((*a,.025),(*b,.025),(*a,.065),'tev_serit',(0,0,1,1),4,1,1)
TC={}; rg=np.random.default_rng(11); CC=[(255,70,160),(72,214,240),(176,66,232),(255,196,70),(90,255,130),(80,120,255)]
def tiles(which,z,kind):
    for j in range(n):
        for i in range(n):
            if which is not None and (i+j+(which==1))%2: continue
            x,y=dx0+i*st,dy0+j*st; g=.012; COLT.setdefault(CUR,[]).append(CC[(i*2+j*3+(which or 0))%6]); quad((x+g,y+g,z),(x+st-g,y+g,z),(x+g,y+st-g,z),'tev_karo',kind=kind)
COLT={}; tiles(None,DZ-.005,4); CUR='pist1'; tiles(0,DZ+.004,5); CUR='pist2'; tiles(1,DZ+.004,5); CUR='oda'
# the DJ's desk and the speakers
ex,ey=-4.4,.35; box((ex-1.0,ey-.36,0),(ex+1.0,ey+.36,.92),'vdark',skip='z',seg=.5); box((ex-1.05,ey-.41,.92),(ex+1.05,ey+.41,.97),'black',seg=.6); sign('dans',(ex-.8,ey-.37,.36),(ex+.8,ey-.37,.36),(ex-.8,ey-.37,.74)); box((ex-.85,ey-.365,.32),(ex+.85,ey-.36,.78),'black',skip='Y'); solid((ex-1.05,ey-.41,0),(ex+1.05,ey+.41,1.15),43)
place('turn_tablel',(ex-.55,ey,1.08),180,1.05); place('turn_table_r',(ex+.55,ey,1.08),180,1.05); box((ex-.14,ey-.22,.97),(ex+.14,ey+.22,1.04),'dark')
for a in range(4):
    for b_ in range(2): box((ex-.10+a*.055,ey-.15+b_*.16,1.04),(ex-.07+a*.055,ey-.05+b_*.16,1.065),['red','yellow','green','cyan'][a],skip='z')
for sx in(-1.62,1.62):
    place('speaker_1',(ex+sx,ey,0),90,2.3); place('speaker_2',(ex+sx,ey,1.09),90,1.75); solid((ex+sx-.38,ey-.38,0),(ex+sx+.38,ey+.38,1.9),43)
# music box on the west wall
jx,jy=-X+.36,2.35; hw_=.46
quad((jx+.33,jy-hw_,.0),(jx+.33,jy+hw_,.0),(jx+.33,jy-hw_,1.2),'tev_kutu',(0,.25,1,1),2,3,0)
A=np.linspace(0,np.pi,13)
for i in range(12):
    p=[np.array((jx+.33,jy,1.2)),np.array((jx+.33,jy+hw_*np.cos(A[i]),1.2+hw_*np.sin(A[i]))),np.array((jx+.33,jy+hw_*np.cos(A[i+1]),1.2+hw_*np.sin(A[i+1])))]; uv=lambda a:(.5+.5*np.cos(a),.25-.25*np.sin(a)); add('tev_kutu',[p],[[(.5,.25),uv(A[i]),uv(A[i+1])]],1)
    o0,o1=p[1],p[2]; b0,b1=o0-[.6,0,0],o1-[.6,0,0]; add('tev_renk',[[o0,b0,b1],[o0,b1,o1]],np.tile(uvp('gold'),(2,3,1)))
for s in(-1,1): a,b=(jx+.33,jy+s*hw_),(jx-.3,jy+s*hw_); quad((*(a if s>0 else b),0),(*(b if s>0 else a),0),(*(a if s>0 else b),1.2),'tev_renk',uvp('violet')*2,2,3)
quad((jx+.335,jy-.36,.62),(jx+.335,jy+.36,.62),(jx+.335,jy-.36,1.2),'tev_kutu',(.11,.25,.89,.53),1,1,1); sign('muzik',(jx-.30,jy-.62,2.02),(jx-.30,jy+.62,2.02),(jx-.30,jy-.62,2.32)); box((-X,jy-.66,1.98),(jx-.305,jy+.66,2.36),'black',skip='x'); solid((-X,jy-.48,0),(jx+.34,jy+.48,1.65),43)
# ================================================ east side: television, sofa, games
ty=-2.15; quad((X-.10,ty+1.25,1.15),(X-.10,ty-1.25,1.15),(X-.10,ty+1.25,2.56),'tev_ekran',(.002,.002,.998,.560),4,3,1); box((X-.095,ty-1.32,1.08),(X,ty+1.32,2.63),'black',skip='X',seg=.7)
box((X-.50,ty-1.2,.0),(X-.02,ty+1.2,.5),'wood',skip='Xz',seg=.5); box((X-.53,ty-1.24,.5),(X-.01,ty+1.24,.54),'wdark',skip='X',seg=.5); place('swank_console',(X-.28,ty+.55,.62),-90); place('low_console',(X-.28,ty-.6,.60),-90); solid((X-.53,ty-1.24,0),(X,ty+1.24,.56),43)
for s in(-1,1): place('speaker_2',(X-.28,ty+s*1.5,0),0,1.9); solid((X-.6,ty+s*1.5-.3,0),(X,ty+s*1.5+.3,.9),43)
place('swk_couch_1',(4.05,ty-1.0,.0),90); solid((3.55,ty-1.5,0),(4.55,ty+1.5,.45),71); solid((3.55,ty-1.5,.45),(3.85,ty+1.5,.94),71)
box((5.15,ty-.5,.34),(5.65,ty+.5,.39),'black'); [box((x,y,0),(x+.05,y+.05,.34),'steel',skip='zZ') for x in(5.17,5.58) for y in(ty-.48,ty+.43)]; solid((5.15,ty-.5,0),(5.65,ty+.5,.39),43)
place('cj_beanbag',(5.2,-.55,0),150); place('cj_beanbag',(5.35,-3.75,0),30); solid((4.85,-.9,0),(5.55,-.2,.4),71); solid((5.0,-4.1,0),(5.7,-3.4,.4),71)
# arcade machines on the south wall (they face north)
def arcade(x):
    pr=[(0,0),(.78,0),(.78,.78),(.98,.92),(.98,1.0),(.62,1.08),(.52,1.62),(.74,1.78),(.74,2.02),(0,2.02)]; w=.36; y0=-Y+.03       # (distance from the wall, height)
    uvq={1:(.5,.766,1,1),3:None,4:(.5,.53,1,.766),5:(.5,0,1,.375),7:(.5,.375,1,.531)}
    for i in range(len(pr)-1):
        (a0,z0),(a1,z1)=pr[i],pr[i+1]
        if i==0: continue
        r=uvq.get(i); P_=((x+w,y0+a0,z0),(x-w,y0+a0,z0),(x+w,y0+a1,z1))
        if r: quad(*P_,'tev_atari',(r[0]+.002,r[1]+.002,r[2]-.002,r[3]-.002),2,2,1 if i in(5,7) else 0)
        else: quad(*P_,'tev_renk',uvp('black')*2)
    from itertools import combinations
    tri=[(0,1,2),(0,2,5),(2,3,4),(2,4,5),(0,5,6),(0,6,9),(6,7,8),(6,8,9)]
    for s in(-1,1):
        for t in tri:
            p=[np.array((x+s*w,y0+pr[k][0],pr[k][1])) for k in t]; u=[(.01+.48*(1-pr[k][0]/.98 if s>0 else pr[k][0]/.98),1-.99*pr[k][1]/2.02) for k in t]
            if s<0: p,u=p[::-1],u[::-1]
            add('tev_atari',[p],[u])
    solid((x-w,-Y,0),(x+w,-Y+.85,2.02),43); 
for x in(4.55,5.45,6.35): arcade(x)
for x in(4.55,5.45): place('cj_barstool_2',(x,-3.95-.12,.38),0); solid((x-.2,-4.27,0),(x+.2,-3.87,.72))
# job board, right of the door
quad((3.25,-Y+.035,1.15),(1.25,-Y+.035,1.15),(3.25,-Y+.035,2.05),'tev_ekran',(.002,.565,.998,.998),4,2); frame((3.25,-Y+.02,1.15),(1.25,-Y+.02,1.15),(3.25,-Y+.02,2.05),.06,.05,'wood'); sign('pano',(2.95,-Y+.06,2.2),(1.55,-Y+.06,2.2),(2.95,-Y+.06,2.52)); box((1.5,-Y,2.16),(3.0,-Y+.055,2.56),'black',skip='y')
# punch machine, east wall
px,py=6.35,.75; box((px-.42,py-.40,0),(X-.02,py+.40,.16),'dark',skip='z'); box((px+.22,py-.40,.16),(X-.02,py+.40,2.55),'rdark',skip='Xz',seg=.6); box((px-.38,py-.45,2.2),(X-.02,py+.45,2.62),'red',skip='X',seg=.5); sign('yumruk',(px-.385,py+.43,2.24),(px-.385,py-.43,2.24),(px-.385,py+.43,2.58))
lathe((px-.12,py,1.28),[(0,0),(.13,.04),(.19,.18),(.21,.40),(.17,.62),(.06,.74),(.03,.80),(.03,.94)],'red',16); lathe((px-.12,py,1.28),[(.2105,.30),(.2145,.36),(.2105,.42)],'white',16)
box((px+.205,py-.30,1.45),(px+.22,py+.30,1.95),'black',skip='X'); [quad((px+.20,py+.24-k*.17,1.56),(px+.20,py+.10-k*.17,1.56),(px+.20,py+.24-k*.17,1.84),'tev_renk',uvp('orange')*2,kind=1) for k in range(3)]; solid((px-.1,py-.42,0),(X,py+.42,2.62),51); solid((px-.42,py-.4,0),(px-.1,py+.4,.16),51)
# wheel of fortune, east wall: the wheel itself is a separate thing that turns
wx,wy_,wz=6.62,3.05,1.85; box((X-.16,wy_-.12,0),(X-.02,wy_+.12,1.95),'gdark',skip='X',seg=.5); box((wx-.38,wy_-.75,0),(X-.02,wy_+.75,.22),'vdark',skip='Xz',seg=.6); box((wx-.40,wy_-.77,.22),(X-.02,wy_+.77,.26),'gold',skip='X',seg=.6)
lathe((wx+.06,wy_,wz),[(1.22,0),(1.22,.10),(1.10,.10)],'gdark',40,ax='x'); sign('cark',(X-.04,wy_+.85,3.16),(X-.04,wy_-.85,3.16),(X-.04,wy_+.85,3.50)); box((X-.035,wy_-.89,3.12),(X,wy_+.89,3.54),'black',skip='X')
for k in range(20):      # bulbs around the wheel
    a=k*np.pi/10; c=np.array((wx+.04,wy_+1.16*np.cos(a),wz+1.16*np.sin(a))); s=.035; box(c-s,c+s,'gbright' if k&1 else 'cbright',kind=1,skip='X')
add('tev_renk',[[(wx-.11,wy_+.11,wz+1.24),(wx-.11,wy_-.11,wz+1.24),(wx-.11,wy_,wz+.97)],[(wx-.11,wy_+.11,wz+1.24),(wx-.11,wy_,wz+.97),(wx+.03,wy_+.11,wz+1.24)],[(wx-.11,wy_-.11,wz+1.24),(wx+.03,wy_-.11,wz+1.24),(wx-.11,wy_,wz+.97)],[(wx-.11,wy_+.11,wz+1.24),(wx+.03,wy_+.11,wz+1.24),(wx-.11,wy_-.11,wz+1.24)],[(wx+.03,wy_+.11,wz+1.24),(wx+.03,wy_-.11,wz+1.24),(wx-.11,wy_-.11,wz+1.24)]],np.tile(uvp('red'),(5,3,1)),1); solid((wx-.40,wy_-1.1,0),(X,wy_+1.1,3.0),51)
CUR='cark'; disc((0,0,0),1.06,'tev_cark',6,40,'mx',4); lathe((0,0,0),[(1.06,.06),(1.10,.03),(1.10,-.02),(1.06,0)][::-1] if 0 else [(1.06,0),(1.06,.06)],'gold',40,ax='x',kind=6); lathe((0,0,0),[(0,-.10),(.07,-.09),(.10,0)],'gbright',14,ax='x',kind=6)
for k in range(10): a=np.pi/2+(k+.5)*np.pi/5; c=np.array((-.03,1.0*np.cos(a),1.0*np.sin(a))); box(c-[.04,.018,.018],c+[.03,.018,.018],'gbright',kind=6,skip='X')
CUR='oda'
# ================================================ walls: posters, figures, records
def poster(k,a,b,d): quad(a,b,d,'tev_poster',((k%4)/4+.001,(k//4)/2+.001,(k%4+1)/4-.001,(k//4+1)/2-.001),2,3); frame(a,b,d,.045,.05)
pw,ph=.86,1.72
# the shelf of the hidden figures: five rows (one series each), ten places a row; the figures themselves are put there by the mission add-on (figur.src.c knows FY0,FDY,FZ)
FY0,FDY,FX,FD=-4.86,.472,-X+.17,.33; FZ=(3.02,2.46,1.90,1.34,.78); SC=('green','orange','cyan','gold','vbright')
ya,yb_=FY0-.30,FY0+9*FDY+.30; box((-X,ya,.10),(-X+.02,yb_,3.52),'vdark',skip='xzZ',seg=.5)
for y0,y1 in((ya-.07,ya),(yb_,yb_+.07)): box((-X,y0,0),(-X+FD+.03,y1,3.58),'wdark',skip='x',seg=.5)
box((-X,ya,3.50),(-X+FD+.03,yb_,3.58),'wdark',skip='xyY',seg=.5); box((-X,ya,0),(-X+FD+.01,yb_,.70),'wood',skip='xyYzZ',seg=.5)
for r_,z in enumerate(FZ):
    box((-X,ya,z-.045),(-X+FD,yb_,z),'wood',skip='xyY',seg=.48); quad((-X+FD+.002,ya,z-.040),(-X+FD+.002,yb_,z-.040),(-X+FD+.002,ya,z-.010),'tev_renk',uvp(SC[r_])*2,10,1,1)
    quad((-X+.03,ya,z+.505),(-X+.03,yb_,z+.505),(-X+.03,ya,z+.515),'tev_renk',uvp('white')*2,10,1,1) if z+.515<3.5 else None
    for c_ in range(10): lathe((FX,FY0+c_*FDY,z),[(.112,0),(.112,.012),(.095,.013)],SC[r_],14); lathe((FX,FY0+c_*FDY,z),[(.095,.013),(0,.013)],'black',14)
box((-X,ya+.55,3.60),(-X+.10,yb_-.55,3.99),'black',skip='xz',seg=.5); quad((-X+.105,ya+.60,3.625),(-X+.105,yb_-.60,3.625),(-X+.105,ya+.60,3.965),'tev_raf',(.002,.01,.998,.99),8,1,1)
for i in range(5): y=ya+.35+i*(yb_-ya-.7)/4; quad((-X+.24,y-.10,3.495),(-X+.24,y+.10,3.495),(-X+.12,y-.10,3.495),'tev_renk',uvp('white')*2,1,1,1) if 0 else None
solid((-X,ya-.07,0),(-X+FD+.03,yb_+.07,3.58),43)
for k,x in enumerate((-6.05,-4.75,-3.45)): poster([2,5,7][k],(x+pw/2,-Y+.02,1.45),(x-pw/2,-Y+.02,1.45),(x+pw/2,-Y+.02,1.45+ph))
poster(3,(-4.95+pw/2*0,Y-.02,1.45) if 0 else (-4.75-pw/2,Y-.02,1.45),(-4.75+pw/2,Y-.02,1.45),(-4.75-pw/2,Y-.02,1.45+ph))
for k,(x,z) in enumerate(((4.15,2.75),(4.15,2.05),(4.15,1.35))):   # gold records
    o,_,_=prop('record2'); box((x-.36,Y-.04,z-.31),(x+.36,Y,z+.31),'black',skip='Y'); frame((x-.34,Y-.035,z-.29),(x+.34,Y-.035,z-.29),(x-.34,Y-.035,z+.29),.03,.03); disc((x,Y-.048,z+.03),.22,'tev_altin',0,24,'my',1,.12); disc((x,Y-.052,z+.03),.07,'tev_cark',0,16,'my',1,.06); box((x-.12,Y-.048,z-.25),(x+.12,Y-.04,z-.21),'gold',skip='Y')
# cabinet with the figures, left of the door
fx,fw=-1.75,.72; fy=-Y; box((fx-fw,fy,0),(fx+fw,fy+.42,.62),'wood',skip='yz',seg=.5); box((fx-fw,fy,.62),(fx+fw,fy+.03,2.3),'vdark',skip='y',seg=.5); [box((fx-fw+s*(2*fw-.04),fy,.62),(fx-fw+s*(2*fw-.04)+.04,fy+.42,2.3),'wood',skip='yz',seg=.6) for s in(0,1)]; box((fx-fw,fy,2.3),(fx+fw,fy+.44,2.42),'wood',skip='y',seg=.6); box((fx-fw,fy+.03,1.42),(fx+fw,fy+.40,1.45),'wdark',skip='y',seg=.4)
sign('dolap',(fx+.62,fy+.445,2.46),(fx-.62,fy+.445,2.46),(fx+.62,fy+.445,2.75)); box((fx-.66,fy,2.42),(fx+.66,fy+.44,2.79),'black',skip='y'); solid((fx-fw,-Y,0),(fx+fw,-Y+.44,2.42),43)
quad((fx-fw+.05,fy+.40,2.285),(fx+fw-.05,fy+.40,2.285),(fx-fw+.05,fy+.34,2.285),'tev_serit',(0,0,1,1),3,1,1); quad((fx-fw+.05,fy+.40,1.415),(fx+fw-.05,fy+.40,1.415),(fx-fw+.05,fy+.34,1.415),'tev_serit',(0,0,1,1),3,1,1)
Zl=np.load('poz_lo.npz')
def fig(n,at,yaw,s,tex='tev_figur',kind=0,gold=0):
    P=Zl[n+'_P']; R=rz(yaw); U=Zl[n+'_T']
    if gold: N=(Zl[n+'_N']@R.T); U=np.stack([np.full(N.shape[:2],.5),np.clip(.5-.47*N[...,2],.02,.98)],-1)
    add(tex,P@R.T*s+np.array(at),U,kind)
for n,x,z in(('f0',-.42,.62),('f1',.02,.62),('f3',.45,.62),('f2',-.28,1.45),('f4',.30,1.45)): CUR='cam'; fig(n,(fx+x,fy+.20,z+.035),90,.38); CUR='oda'; box((fx+x-.13,fy+.07,z),(fx+x+.13,fy+.33,z+.035),'black',skip='z')
CUR='cam'; quad((fx+fw,fy+.415,.62),(fx-fw,fy+.415,.62),(fx+fw,fy+.415,2.3),'tev_renk',uvp('cbright')*2,1,1,3); CUR='oda'
# plants and a speaker of their own
place('nu_plant_ofc',(-6.45,5.0,0),0,1.0); place('nu_plant_ofc',(6.5,5.0,0),70,1.05); place('nu_plant_ofc',(3.9,-5.05,0),30,.8) if 0 else None; solid((-6.7,4.75,0),(-6.2,5.25,1.)); solid((6.25,4.75,0),(6.75,5.25,1.))
# hook and rod of the mirror ball
lathe((-4.4,-2.5,3.45),[(.015,0),(.015,.55)],'steel',6); lathe((-4.4,-2.5,3.9),[(.10,0),(.10,.1)],'steel',10)
# ================================================ things that move or stand outside
CUR='cam'; quad((-2.6,Y-.135,2.95),(2.6,Y-.135,2.95),(-2.6,Y-.135,3.58),'tev_neon',(.04,.10,.96,.90),10,2,2)
CUR='heykel'; fig('heykel',(0,0,0),0,1.02,'tev_altin',6,1)
CUR='top'; lathe((0,0,0),[(.34*np.sin(np.pi*k/10),-.34*np.cos(np.pi*k/10)) for k in range(11)],None,20,'tev_top',6)
CUR='tabela'; x,y,w,h=SG['kapi']; quad((-1.25,-.06,-.21),(1.25,-.06,-.21),(-1.25,-.06,.21),'tev_tabela',((x+1)/1024,(y+1)/1024,(x+w-1)/1024,(y+h-1)/1024),4,1,6); quad((1.25,.06,-.21),(-1.25,.06,-.21),(1.25,.06,.21),'tev_renk',uvp('vdark')*2,1,1,6)
for a,b,d in(((-1.25,.06,-.21),(-1.25,-.06,-.21),(-1.25,.06,.21)),((1.25,-.06,-.21),(1.25,.06,-.21),(1.25,-.06,.21)),((-1.25,-.06,.21),(1.25,-.06,.21),(-1.25,.06,.21)),((-1.25,.06,-.21),(1.25,.06,-.21),(-1.25,-.06,-.21))): quad(a,b,d,'tev_renk',uvp('gold')*2,1,1,6)
# ================================================ the wardrobe room behind the north wall
YA,YB,XA,XB,ZA=Y+.2,10.2,1.75,8.75,3.3
CUR='oda'
quad((GX-GW,Y,2.2),(GX+GW,Y,2.2),(GX-GW,Y,Z),'tev_duvar',((X+GX-GW)/2.9,0,(X+GX+GW)/2.9,1.8/2.9),2,4)
for s in(-1,1): box((min(GX+s*GW,GX+s*(GW+.12)),Y-.06,0),(max(GX+s*GW,GX+s*(GW+.12)),YA+.06,2.32),'wood',skip='z')
box((GX-GW,Y-.06,2.2),(GX+GW,YA+.06,2.32),'wood'); quad((GX-GW,Y,.004),(GX+GW,Y,.004),(GX-GW,YA,.004),'tev_renk',uvp('wdark')*2,2,1)
def sign2(x,y,w,h,a,b,d,kind=1): quad(a,b,d,'tev_tabel2',((x+1)/1024,(y+1)/512,(x+w-1)/1024,(y+h-1)/512),kind=kind)
sign2(0,0,1024,150,(GX-.82,Y-.062,2.42),(GX+.82,Y-.062,2.42),(GX-.82,Y-.062,2.66)); box((GX-.86,Y-.055,2.38),(GX+.86,Y,2.70),'black',skip='Y')
CUR='dolap'; LX_,LY_=XB-XA,YB-YA
quad((XA,YA,0),(XB,YA,0),(XA,YB,0),'tev_zemin',(0,0,LX_/2.6,LY_/2.6),14,9); solid((XA-.2,Y,-.5),(XB+.2,YB+.2,0),72); quad((XA,YB,ZA),(XB,YB,ZA),(XA,YA,ZA),'tev_tavan',(0,0,LX_/2,LY_/2),7,5); solid((XA-.2,YA,ZA),(XB+.2,YB+.2,ZA+.3))
for a,b,op in(((XA,YB),(XB,YB),0),((XB,YB),(XB,YA),0),((XB,YA),(XA,YA),1),((XA,YA),(XA,YB),0)):
    L=np.hypot(b[0]-a[0],b[1]-a[1]); dr=np.array([(b[0]-a[0])/L,(b[1]-a[1])/L]); nrm=np.array([dr[1],-dr[0]])
    for q0,q1 in([(0,L)] if not op else [(0,XB-GX-GW),(XB-GX+GW,L)]):
        p=np.array(a)+dr*q0; q=np.array(a)+dr*q1; n=max(1,int(round((q1-q0)/.5))); quad((*p,0),(*q,0),(*p,1.05),'tev_lambri',(q0/1.5,0,q1/1.5,1),n,2); quad((*p,1.05),(*q,1.05),(*p,ZA),'tev_duvar',(q0/2.9,0,q1/2.9,(ZA-1.05)/2.9),n,5)
    if op: p=np.array(a)+dr*(XB-GX-GW); q=np.array(a)+dr*(XB-GX+GW); quad((*p,2.2),(*q,2.2),(*p,ZA),'tev_duvar',(0,0,.41,.38),2,2)
    p,q=np.array(a),np.array(b); quad((*(p+nrm*.08),3.02),(*(q+nrm*.08),3.02),(*(p+nrm*.08),3.10),'tev_serit',(0,0,L/4,1),int(L),1,1); quad((*(p+nrm*.10),2.94),(*(q+nrm*.10),2.94),(*(p+nrm*.10),3.02),'tev_renk',uvp('vdark')*2,int(L),1); quad((*(p+nrm*.10),3.02),(*(q+nrm*.10),3.02),(*p,3.02),'tev_renk',uvp('vdark')*2,int(L),1); quad((*p,2.94),(*q,2.94),(*(p+nrm*.10),2.94),'tev_renk',uvp('vdark')*2,int(L),1)
solid((XA-.3,YA,0),(XA,YB,ZA)); solid((XB,YA,0),(XB+.3,YB,ZA)); solid((XA-.3,YB,0),(XB+.3,YB+.3,ZA))
for x in(3.4,7.1): box((x-.62,7.3-.32,ZA-.05),(x+.62,7.3+.32,ZA),'dark',skip='Z'); quad((x-.55,7.3+.25,ZA-.055),(x+.55,7.3+.25,ZA-.055),(x-.55,7.3-.25,ZA-.055),'tev_renk',uvp('white')*2,2,1,1)
PY0,PH=8.72,.18; box((XA,PY0,0),(XB,YB,PH),'vdark',skip='zYxX',seg=.5); quad((XA,PY0-.006,.10),(XB,PY0-.006,.10),(XA,PY0-.006,.15),'tev_serit',(0,0,2,1),10,1,1); solid((XA,PY0,0),(XB,YB,PH),43)
Mz=np.load('kman_lo.npz')
def man(k,at,yaw):
    for s in('shirt','head','legs','hair','arms'):
        n=f'{k}_{s}'
        if n+'_P' in Mz.files: add('tev_manken',Mz[n+'_P'][...,[1,0,2]]@rz(yaw).T+np.array(at),Mz[n+'_T'])
MX=[2.65+1.30*k for k in range(5)]; MY=9.42; FC=['green','orange','cbright','vbright','gbright']
for k,x in enumerate(MX):
    lathe((x,MY,PH),[(.46,0),(.46,.05),(.43,.07),(0,.07)],'black',28); lathe((x,MY,PH),[(.462,.012),(.462,.034)],FC[k],28,kind=1); man(k+1,(x,MY,PH+.07),-90); solid((x-.32,MY-.28,PH),(x+.32,MY+.28,2.1),43)
    box((x-.56,YB-.05,.55),(x+.56,YB,2.78),'grey',skip='Y',seg=.5)
    for s in(-1,1): quad((x+s*.56-.022,YB-.056,.55),(x+s*.56+.022,YB-.056,.55),(x+s*.56-.022,YB-.056,2.78),'tev_renk',uvp(FC[k])*2,1,3,1)
    quad((x-.56,YB-.056,2.756),(x+.56,YB-.056,2.756),(x-.56,YB-.056,2.80),'tev_renk',uvp(FC[k])*2,2,1,1); sign2(k*205,154,204,150,(x-.25,PY0-.012,.0+.22),(x+.25,PY0-.012,.22),(x-.25,PY0-.012,.22+.37)) ; box((x-.27,PY0-.008,.20),(x+.27,PY0+.03,.61),'black',skip='z')
# rail with shirts on the west wall
rx=XA+.42; box((rx-.02,6.05,1.92),(rx+.02,8.35,1.96),'steel',seg=.6); [box((rx-.02,y,0),(rx+.02,y+.04,1.92),'steel',skip='z') for y in(6.05,8.31)]; [box((rx-.26,y,0),(rx+.26,y+.04,.05),'steel') for y in(6.05,8.31)]; solid((XA,6.0,0),(rx+.36,8.4,1.96),43)
for k in range(9):
    V=Mz[f'r{k%5+1}_shirt_P'][...,[1,0,2]].copy(); f=np.abs(V[...,1]); V[...,1]=np.sign(V[...,1])*np.minimum(f,.21)+np.sign(V[...,1])*np.clip(f-.21,0,1)*.12; V[...,0]*=.34; add('tev_manken',V@rz(90+[-4,5,-2,3,6,-5,2,-3,4][k]).T*[.92,1,1]+np.array((rx,6.32+k*.225,1.40)),Mz[f'r{k%5+1}_shirt_T']); box((rx-.008,6.32+k*.225-.006,1.86),(rx+.008,6.32+k*.225+.006,1.95),'grey',skip='zZ')
# shelves with shoe boxes on the east wall
sx=XB-.42; box((sx,6.0,0),(XB,6.05,2.2),'wood',skip='X',seg=.5); box((sx,8.35,0),(XB,8.40,2.2),'wood',skip='X',seg=.5); box((XB-.03,6.05,0),(XB,8.35,2.2),'vdark',skip='X',seg=.5); [box((sx,6.05,z),(XB-.03,8.35,z+.04),'wood',skip='X',seg=.5) for z in(.08,.60,1.12,1.64,2.16)]; solid((sx,6.0,0),(XB,8.4,2.2),43); rg=np.random.default_rng(5); BC=['violet','cyan','orange','white','red','green','gold','vbright','lgrey']
for z in(.12,.64,1.16,1.68):
    y=6.14
    while y<8.05:
        w=.30+.06*rg.random(); h=.13+.03*rg.random(); n=1+int(rg.random()*2.6); [box((sx+.05,y,z+q*h),(XB-.05,y+w,z+q*h+h-.022),BC[rg.integers(9)],skip='Xz') or box((sx+.04,y-.006,z+q*h+h-.045),(XB-.05,y+w+.006,z+q*h+h-.012),'white' if rg.random()<.4 else 'dark',skip='Xz') for q in range(n)]; y+=w+.05
# seat and rug
disc((5.25,7.25,.010),1.15,'tev_hali',seg=32,rings=3)
CUR='kilit'; quad((-GW,-.02,0),(GW,-.02,0),(-GW,-.02,2.2),'tev_kapi',(0,0,1,1),2,4,6); quad((GW,.02,0),(-GW,.02,0),(GW,.02,2.2),'tev_kapi',(0,0,1,1),2,4,6); sign2(0,308,512,200,(-.42,-.034,1.25),(.42,-.034,1.25),(-.42,-.034,1.58),6); CUR='oda'
# ================================================ out
o={}; keys=[]; tot={}
for i,((m,t,k),L) in enumerate(G3.items()):
    P=np.concatenate([p for p,_ in L]); U=np.concatenate([u for _,u in L]); ar=np.linalg.norm(np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]),axis=1); q=ar>1e-9; o[f'P{i}'],o[f'U{i}']=P[q],U[q]; keys.append(f'{m}|{t}|{k}'); tot[m]=tot.get(m,0)+q.sum()
for m,c in COLT.items(): o['tile_'+m]=np.array(c)
np.savez('room.npz',keys=np.array(keys),**o); json.dump(COLB,open('colb.json','w')); print('triangles',tot,'materials',len(keys),'textures',len({k.split('|')[1] for k in keys}),'boxes',len(COLB))
