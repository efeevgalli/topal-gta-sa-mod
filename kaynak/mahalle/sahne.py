"""a piece of the game's city as triangles + pictures, for looking at it in Blender: sahne.build(out, centre, radius, skip=set(ids), area=0)"""
import io,contextlib,sys,os,pickle,struct,re,glob; import numpy as np
from rw import *
with contextlib.redirect_stdout(io.StringIO()): import common as C
from txdlib import textures,decode
src=open(C.__file__,encoding='utf8').read(); i=src.index('def kids('); j=src.index('def gta3('); src=src[i:j].replace("if fl&8: p+=4*nv","g['col']=np.frombuffer(b,'u1',4*nv,p).reshape(-1,4) if fl&8 else None; p+=4*nv if fl&8 else 0"); ns=dict(struct=struct,np=np,os=os,sys=sys); exec(src,ns); dff=ns['dff']
IDE=pickle.load(open('evf/ide.pkl','rb')); YER=pickle.load(open('yer.pkl','rb')); MOD={}
for f in glob.glob(G+'modloader/Topal Sehir/**/*.*',recursive=True)+glob.glob(G+'modloader/Topal CJ Evi/**/*.*',recursive=True)+glob.glob(G+'modloader/Topal Ev/**/*.*',recursive=True): MOD[os.path.basename(f).lower()]=f
def data(n): n=n.lower(); return open(MOD[n],'rb').read() if n in MOD else rd(n)
PAR={}
IDE.update({18811:('tcj_ev','topalcj'),18812:('tcj_cam','topalcj'),18808:('tev_m_tabela','topalev')}); YER=[a for a in YER if a[2] not in(17951,)]
for f in glob.glob(G+'modloader/Topal CJ Evi/data/maps/topal/*.ipl')+glob.glob(G+'modloader/Topal Ev/data/maps/topal/*.ipl'):
    for l in open(f): 
        p=[x.strip() for x in l.split(',')]
        if len(p)==11 and int(p[0]) in(18811,18812,18808): YER.append((os.path.basename(f),0,int(p[0]),int(p[2]),tuple(map(float,p[3:6])),tuple(map(float,p[6:10])),-1))
for l in open(G+'data/maps/txd.ide',encoding='latin1'):
    p=[x.strip().lower() for x in l.split(',')]
    if len(p)==2: PAR[p[0]]=p[1]
def rot(q): x,y,z,w=q; w=-w; return np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])
_t={}
def tex(txd):
    txd=txd.lower()
    if txd not in _t:
        b=data(txd+'.txd'); _t[txd]={}
        for t in textures(b):
            try: _t[txd][t['name'].lower()]=decode(b,t).convert('RGBA')
            except Exception as e: pass
    return _t[txd]
def model(mid):
    n,t=IDE[mid][:2]; fr,P=dff(data(n+'.dff')); out=[]
    for f,g in P:
        M=fr[f][1] if len(P)>1 else np.eye(4)
        for k,(c,tx) in enumerate(g['mats']):
            s=g['mat']==k
            if not s.any(): continue
            T=g['tri'][s]; V=np.c_[g['V'],np.ones(len(g['V']))]@M; col=g['col'] if g.get('col') is not None else np.full((len(V),4),255); out.append((t.lower(),tx.lower(),c,V[T][...,:3],g['uv'][T],col[T]))
    return out
def build(out,c,r,skip=(),area=0,zr=(-50,300),lod=False,cut=0):
    D='tx_'+out; os.makedirs(D,exist_ok=True); o={}; B={}; names_={}
    for a in YER:
        if a[2] in skip or a[2] not in IDE or (a[3]&255) not in(area,13) or np.hypot(a[4][0]-c[0],a[4][1]-c[1])>r or not zr[0]<a[4][2]<zr[1]: continue
        nm=IDE[a[2]][0].lower()
        if nm.startswith('lod') and not lod: continue
        try: L=model(a[2])
        except KeyError as e: print('no',nm,e); continue
        R=rot(a[5])
        for t,tx,col,P,U,K in L:
            Q=P@R.T+a[4]
            if cut:
                k=(Q[...,0].min(1)<c[0]+cut)&(Q[...,0].max(1)>c[0]-cut)&(Q[...,1].min(1)<c[1]+cut)&(Q[...,1].max(1)>c[1]-cut)
                if not k.any(): continue
                Q,U,K=Q[k],U[k],K[k]
            B.setdefault((t,tx,col),[]).append((Q,U,K))
    for i,((t,tx,col),L) in enumerate(B.items()):
        T=t; im=None
        while T and im is None:
            try: im=tex(T).get(tx)
            except KeyError: pass
            T=PAR.get(T)
        f=f'{D}/{t}__{tx}.png'; al=0
        if im is not None and tx: im.save(f); al=int((np.array(im)[...,3]<250).mean()>.01)
        elif tx: print('no picture',t,tx)
        names_[i]=f if im is not None and tx else ''
        for q,k in zip(('P','U','K'),range(3)): o[f'{q}{i}']=np.concatenate([x[k] for x in L]).astype('f4')
        o[f'M{i}']=np.array([*col,al])
    o['files']=np.array([names_[i] for i in range(len(B))]); np.savez(out+'.npz',**o); print(out,len(B),'materials',sum(len(o[f'P{i}']) for i in range(len(B))),'triangles')
if __name__=='__main__': build('eski',(2495,-1690),75)
