"""Shared helpers: all game animations, vehicle / weapon loading, posed Topal."""
import sys,os,struct; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.dirname(H)); import warnings; warnings.filterwarnings('ignore')
import numpy as np, anim as A, gunw, gun, verify as v
from txdlib import textures,decode
def allanim():
    P={'ped/'+k:x for k,x in A.parse(open(A.G+'/anim/ped.ifp','rb').read()).items()}; D,f=A.img(0)
    for k,(a,s) in D.items():
        if k.endswith('.ifp'):
            try: P.update({k[:-4]+'/'+q:x for q,x in A.parse(f[a:a+s]).items()})
            except Exception: pass
    return P
def kids(b,o,e):
    while o+12<=e:
        t,s,_=struct.unpack_from('<III',b,o)
        if t==0 or o+12+s>e: break
        yield t,o+12,s; o+=12+s
def dff(b):
    """-> frames[(name,world matrix)], parts[(frame index, V, N, uv, tri, mat index, materials)]"""
    cl=next((o,s) for t,o,s in kids(b,0,len(b)) if t==0x10); L=list(kids(b,cl[0],cl[0]+cl[1])); fr=[]; nm=[]; geo=[]; at=[]
    for t,o,s in L:
        if t==0x0E:
            for t2,o2,s2 in kids(b,o,o+s):
                if t2==1:
                    n,=struct.unpack_from('<I',b,o2)
                    for i in range(n): x=struct.unpack_from('<12fii',b,o2+4+56*i); M=np.eye(4); M[:3,:3]=np.array(x[:9]).reshape(3,3); M[3,:3]=x[9:12]; fr.append((M,x[12]))
                elif t2==3: nm.append(next((b[o3:o3+s3].decode('latin1').strip('\0') for t3,o3,s3 in kids(b,o2,o2+s2) if t3==0x253F2FE),''))
        elif t==0x1A:
            for t2,o2,s2 in kids(b,o,o+s):
                if t2!=0x0F: continue
                g={}
                for t3,o3,s3 in kids(b,o2,o2+s2):
                    if t3==1:
                        p=o3; fl,nt,nv,_=struct.unpack_from('<IIII',b,p); p+=16
                        if fl&8: p+=4*nv
                        nuv=(fl>>16)&255 or (2 if fl&0x80 else 1 if fl&4 else 0); g['uv']=np.frombuffer(b,'<f4',nv*2,p).reshape(-1,2) if nuv else np.zeros((nv,2)); p+=8*nv*nuv
                        tr=np.frombuffer(b,'<u2',nt*4,p).reshape(-1,4); g['tri']=np.stack([tr[:,1],tr[:,0],tr[:,3]],1).astype(int); g['mat']=tr[:,2].astype(int); p+=8*nt+16; hv,hn=struct.unpack_from('<II',b,p); p+=8; g['V']=np.frombuffer(b,'<f4',nv*3,p).reshape(-1,3); p+=12*nv; g['N']=np.frombuffer(b,'<f4',nv*3,p).reshape(-1,3) if hn else None
                    elif t3==8:
                        g['mats']=[]
                        for t4,o4,s4 in kids(b,o3,o3+s3):
                            if t4!=7: continue
                            c=None; tx=''
                            for t5,o5,s5 in kids(b,o4,o4+s4):
                                if t5==1: c=tuple(b[o5+4:o5+8])
                                elif t5==6: tx=next(b[o6:o6+s6].split(b'\0')[0].decode('latin1') for t6,o6,s6 in kids(b,o5,o5+s5) if t6==2)
                            g['mats'].append((c,tx))
                geo.append(g)
        elif t==0x14:
            o2=next(o2 for t2,o2,s2 in kids(b,o,o+s) if t2==1); at.append(struct.unpack_from('<II',b,o2))
    W=[]
    for M,p in fr: W.append(M@W[p] if p>=0 else M)
    nm+=['']*(len(W)-len(nm)); return list(zip(nm,W,[p for _,p in fr])),[(f,geo[g]) for f,g in at]
def gta3(names): return gunw.gta3(set(names))
_vt=None
def txd(b): return {t['name'].lower():np.array(decode(b,t).convert('RGBA')) for t in textures(b) if t['cc']!=b'\0\0\0\0'}
KEY={(60,255,0):0,(255,0,175):1,(0,255,255):1,(255,0,255):1}; LAMP={(255,175,0):(250,245,225),(0,255,200):(250,245,225),(185,255,0):(170,24,22),(255,60,0):(170,24,22)}
def vehicle(name,col=((70,25,130),(235,235,240)),skip=()):
    """parts as dicts V,N,uv,tri,tex(RGBA array),rgb,kind"""
    global _vt
    if _vt is None: _vt=txd(open(A.G+'/models/generic/vehicle.txd','rb').read())
    D=gta3([name+'.dff',name+'.txd']); fr,parts=dff(D[name+'.dff']); T={**_vt,**txd(D[name+'.txd'])}; out=[]; idx={n.lower():i for i,(n,_,_) in enumerate(fr)}
    def add(g,M,nm):
        V=np.c_[g['V'],np.ones(len(g['V']))]@M; N=(g['N'] if g['N'] is not None else np.zeros_like(g['V']))@M[:3,:3]
        for k,(c,tx) in enumerate(g['mats']):
            m=g['mat']==k
            if not m.any(): continue
            rgb=c[:3]; kind='body' if rgb in KEY else 'lamp' if rgb in LAMP else 'glass' if c[3]<250 else 'part'; rgb=col[KEY[rgb]] if rgb in KEY else LAMP.get(rgb,rgb); out.append(dict(V=V[:,:3],N=N,uv=g['uv'],tri=g['tri'][m],tex=T.get(tx.lower()),txn=tx,rgb=rgb,kind=kind,name=nm))
    wh=None
    for f,g in parts:
        n=fr[f][0].lower()
        if n.endswith('_dam') or n.endswith('_vlo') or n=='chassis_vlo' or n in skip: continue
        if n=='wheel': wh=(f,g)
        add(g,fr[f][1],n)
    if wh:
        for d in('wheel_lf_dummy','wheel_rb_dummy','wheel_lb_dummy'):
            if d in idx: M=fr[idx[d]][1].copy(); R=np.diag([-1.,-1,1]) if '_l' in d else np.eye(3); M[:3,:3]=R; add(wh[1],M,d)
    return out,{n.lower():M[3,:3] for n,M,_ in fr}
def weapon(m):
    D=gta3([m+'.dff',m+'.txd']); fr,parts=dff(D[m+'.dff']); T=txd(D[m+'.txd']); o=[]
    for f,g in parts:
        if 'flash' in fr[f][0].lower(): continue
        for k,(c,tx) in enumerate(g['mats']):
            q=g['mat']==k
            if q.any(): o.append(dict(V=g['V']+0.,N=g['N'],uv=g['uv'],tri=g['tri'][q],tex=T.get(tx.lower()),rgb=c[:3],kind='gun',name=m))
    return o
def hold(W,M,bone=24):
    R=M[A.ids.index(bone)]; return [{**p,'V':p['V']@R[:3,:3]+R[3,:3],'N':None if p['N'] is None else p['N']@R[:3,:3]} for p in W]
def topal(M):
    if not hasattr(v,'GG') or not v.GG: v.GG=v.load()
    o=[]
    for s,(m,t) in v.E.NAMES.items(): g,_=v.GG[m]; P,N=A.play(g,M); o.append(dict(V=P,N=N,uv=g['uv'],tri=g['tri'],tex=v.tx(t),rgb=(255,255,255),kind='topal',name=s))
    return o
