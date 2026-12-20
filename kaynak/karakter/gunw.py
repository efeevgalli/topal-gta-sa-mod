"""Topal and CJ holding the game's real weapon models in its real animations."""
import warnings; warnings.filterwarnings('ignore')
import sys,struct,numpy as np, verify as v, anim as A, gun; from dfflib import geos,walk; from txdlib import textures,decode; from PIL import Image; from concurrent.futures import ProcessPoolExecutor
def gta3(names):
    f=open(A.G+'/models/gta3.img','rb'); n,=struct.unpack('<I',f.read(8)[4:]); d=f.read(32*n); D={}
    for i in range(n):
        a,s,_,nm=struct.unpack_from('<IHH24s',d,32*i); k=nm.split(b'\0')[0].decode('latin1').lower()
        if k in names: f.seek(a*2048); D[k]=f.read(s*2048)
    return D
def frames(b):
    for t,o,s in walk(b,0,len(b)):
        if t==0x0E:
            p=o+12; n,=struct.unpack_from('<I',b,p); L=[]
            for i in range(n):
                x=struct.unpack_from('<12fii',b,p+4+56*i); M=np.eye(4); M[:3,:3]=np.array(x[:9]).reshape(3,3); M[3,:3]=x[9:12]; L.append((M,x[12]))
            return L
def weapon(D,m):
    b=D[m+'.dff']; g,nm=geos(b); fr=frames(b); T=D[m+'.txd']; ts=list(textures(T)); t=([x for x in ts if 'flash' not in x['name'].lower() and 'muzzle' not in x['name'].lower() and 'icon' not in x['name'].lower()] or ts)[0]; print([x['name'] for x in ts]); im=np.array(decode(T,t).convert('RGBA')); im[...,3]=255; print(m,nm,[len(x['V']) for x in g],[(f[1],f[0][3,:3].round(3).tolist()) for f in fr]); return g[1],im,fr
def held(w,M):
    g,im,fr=w; V=g['V']@np.eye(3); R=M[A.ids.index(24)]; P=V@R[:3,:3]+R[3,:3]; from dfflib import normals; N=(g['N'] if g['N'] is not None else normals(g['V'],g['tri']))@R[:3,:3]; return (P[:,[1,0,2]],N[:,[1,0,2]],g['uv'],g['tri'],im)
SET=[('python/python_fire','desert_eagle'),('colt45/colt45_fire','colt45'),('rifle/rifle_fire','ak47'),('uzi/uzi_fire','micro_uzi'),('ped/gun_stand','colt45'),('ped/idle_armed','ak47')]
if __name__=='__main__':
    v.GG=v.load(); L=A.load(); ms={m for _,m in SET}; D=gta3({m+e for m in ms for e in('.dff','.txd')}); W={m:weapon(D,m) for m in ms}; J=[]
    for n,m in SET:
        M=A.world(L[n],.1); c=M[A.ids.index(24)][3,:3][[1,0,2]]; h=held(W[m],M); tp=gun.topal(M)+[h]
        J+=[(tp,50,(360,420),np.array((0,.1,.25)),330),(gun.cjp(M)+[h],-60,(360,420),c,1500)]+[(tp,y,(360,420),c,1500) for y in(-60,60,180)]
    with ProcessPoolExecutor(6) as ex: I=list(ex.map(v.R,J))
    o=Image.new('RGB',(1800,420*len(SET))); [o.paste(i,((k%5)*360,(k//5)*420)) for k,i in enumerate(I)]; o.save(sys.argv[1])
