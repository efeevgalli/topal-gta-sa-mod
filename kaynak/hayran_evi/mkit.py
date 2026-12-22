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
                if max(im.size)>128 and k[:3]!='tp_': im=im.resize((im.width*128//max(im.size),im.height*128//max(im.size)),Image.LANCZOS)
                al=np.array(im)[...,3].min()<250; (im if al else im.convert('RGB')).save(f'tx/{nm}.png')
            add(nm,W[q],g['uv'][q],kind)
def decode_(t):
    for f in(rd(_txd(t)),): pass
def _noop(): pass
from txdlib import decode
import plook
_o=plook.textures
YENI='D:/GTASA_Yedek/Topal_silah_kaynak/out/'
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
