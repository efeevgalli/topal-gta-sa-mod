"""builds the changed TXDs: our pictures go in with a full mip chain, everything else is copied byte for byte"""
import sys,os,struct,pickle,numpy as np; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/..']
from PIL import Image; from txdlib import *; from idx import toc,rd
V=0x1803FFFF; D=pickle.load(open(H+'/idx.pkl','rb')); tc=toc(); SKIP={'ganggraf01_la_m'}; VARS={('comptsign8_lae','chicano10_lae'),('downtsign3_la','civic06_lan'),('black256',None)}
NEW={f[:-4]:f'{H}/new/{f}' for f in os.listdir(H+'/new') if f[:-4] not in SKIP}; LOD={}
for n in NEW:
    for s in('lod','_lod'): LOD[n.lower()+s]=n
LOD['burgershotsign1_lod']='burgershotsign1_256'
ck=lambda t,d,v:struct.pack('<III',t,len(d),v)+d
_c={}
def chain(n,w,h,cc,sm):
    k=(n,w,h,cc)
    if k in _c: return _c[k]
    im=Image.open(NEW[n]); im=im.convert('RGBA' if cc!=b'DXT1' else 'RGB'); out=[]
    while 1:
        q=im.resize((w,h),Image.BOX if (w,h)!=im.size and im.width%w==0 else Image.LANCZOS) if (w,h)!=im.size else im
        if im.mode=='RGBA':   # colour spreads under the clear part, so edges do not go dark
            a=np.array(im).astype('f4'); al=a[...,3:]/255+1e-4; f=lambda c:np.array(Image.fromarray(c).resize((w,h),Image.BOX)); A=f(al[...,0]); q=np.dstack([f(a[...,i]*al[...,0])/A for i in range(3)]+[A*255]); q=Image.fromarray(q.clip(0,255).astype('u1'),'RGBA')
        out.append(enc(q,cc))
        if w<=4 or h<=4: break
        w//=2; h//=2
    _c[k]=out; return out
def pick(nm,t):
    n=nm.lower(); s=f'{nm}@{t}'
    if s.lower() in {k.lower() for k in NEW}: return next(k for k in NEW if k.lower()==s.lower()),0
    if n=='black256' or (n,t) in {('comptsign8_lae','chicano10_lae')}: return None
    if n in NEW: return n,0
    if n in LOD: return LOD[n],1
def make(t):
    b=rd(t+'.txd',tc); body=b''; done=[]; L=list(chunks(b,0,len(b)))
    for ty,o,s,v in L:
        if ty!=0x16: continue
        inner=list(chunks(b,o+12,o+12+s)); st=inner[0]; head=b[st[1]:st[1]+12+st[2]]; tail=[]
        for t2,o2,s2,v2 in inner[1:]:
            raw=b[o2:o2+12+s2]
            if t2!=0x15: body+=raw; continue
            d=o2+24; nm=b[d+8:d+40].split(b'\0')[0].decode('latin1'); p=pick(nm,t); fmt,d3d,w,h,dep,mips,rt,comp=struct.unpack_from('<IIHHBBBB',b,d+72); cc=struct.pack('<I',d3d)
            if not p: body+=raw; continue
            n,lod=p; im=Image.open(NEW[n]); W,Hh=im.size
            if lod: W,Hh=128,64
            c2=cc if cc in(b'DXT1',b'DXT3') else (b'DXT3' if im.mode=='RGBA' else b'DXT1')
            if im.mode=='RGBA' and c2==b'DXT1': c2=b'DXT3'
            lv=chain(n,W,Hh,c2,lod); ff,=struct.unpack_from('<I',b,d+4); ff=(ff&~0xFF)|6; f2=(fmt&~0x9000&0xFFFFFFFF)|0x8000; f2=(f2&~0xF00)|(0x200 if c2==b'DXT1' else 0x300)
            px=b''.join(struct.pack('<I',len(x))+x for x in lv); st_=b[d:d+4]+struct.pack('<I',ff)+b[d+8:d+72]+struct.pack('<I4sHHBBBB',f2,c2,W,Hh,16,len(lv),rt,(comp&~1&0xFE)|8|(1 if c2==b'DXT3' else 0)); ext=b[o2+12+12+struct.unpack_from('<I',b,o2+16)[0]:o2+12+s2]
            body+=ck(0x15,ck(1,st_+px,v2)+ext,v2); done.append((nm,n,w,h,W,Hh,cc.decode('latin1'),c2.decode()))
        o_=ck(0x16,head+body,v); return o_,done,len(b)
if __name__=='__main__':
    os.makedirs(H+'/out',exist_ok=True); [os.remove(f'{H}/out/{f}') for f in os.listdir(H+'/out')]; tot=0; used=set(); nt=0; ob=0
    from concurrent.futures import ProcessPoolExecutor
    T=[t for t,L in D['tx'].items() if any(pick(x[0],t) for x in L)]
    with ProcessPoolExecutor(6) as ex:
        for t,(o,d,z) in zip(T,ex.map(make,T,chunksize=6)):
            open(f'{H}/out/{t}.txd','wb').write(o); tot+=len(o); ob+=z; used|={x[1] for x in d}; nt+=len(d)
            R=list(textures(o)); Q=list(textures(rd(t+'.txd',tc))); assert [r['name'] for r in R]==[q['name'] for q in Q],t
            for r,q in zip(R,Q):
                if not pick(q['name'],t): assert (r['w'],r['h'],r['cc'],r['mips'])==(q['w'],q['h'],q['cc'],q['mips']),(t,r)
    print(len(T),'txd',nt,'textures',round(ob/1e6,1),'->',round(tot/1e6,1),'MB; unused:',set(NEW)-used)
    print('biggest',sorted((os.path.getsize(f'{H}/out/{f}')//1024,f) for f in os.listdir(H+'/out'))[-6:])
