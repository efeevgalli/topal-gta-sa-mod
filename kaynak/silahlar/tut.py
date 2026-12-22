# -*- coding: utf-8 -*-
"""Topal holding the new weapons, in the game's own movements: tut.py out.png anim:t:weapon:yaw ..."""
import sys,os; S='CALISMA'; N=os.path.dirname(os.path.abspath(__file__)); os.chdir(S); sys.path.insert(0,S); ARG=sys.argv[1:]; sys.argv=['x']
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): import numpy as np,anim as A,gun,gunw; v=gunw.v
from PIL import Image; from concurrent.futures import ProcessPoolExecutor
def wp(m):
    with contextlib.redirect_stdout(io.StringIO()):
        from dfflib import geos; from txdlib import textures,decode
        b=open(f'{N}/out/{m}.dff','rb').read(); T=open(f'{N}/out/{m}.txd','rb').read(); g,_=geos(b); ts=list(textures(T)); im=np.array(decode(T,ts[0]).convert('RGBA')); return g,im
if __name__=='__main__':
    v.GG=v.load(); L=A.load(); J=[]; COL=int(ARG[1])
    for a in ARG[2:]:
        n,t,m,y=a.split(':'); M=A.world(L[n],float(t)); g,im=wp(m); R=M[A.ids.index(24)]; hs=[]
        for x in g:
            x=x[0] if isinstance(x,list) else x
            if m in open(f'{N}/ihrac.py').read() and len(x['tri'])==20 : continue      # the flash
            Q=x['V']; NN=x['N']; P=Q@R[:3,:3]+R[3,:3]; hs.append((P[:,[1,0,2]],(NN@R[:3,:3])[:,[1,0,2]],x['uv'],x['tri'],im))
        J.append((gun.topal(M)+hs,float(y),(420,470),np.array((0,.12,.25)),300))
    with ProcessPoolExecutor(8) as ex: I=list(ex.map(v.R,J))
    o=Image.new('RGB',(420*COL,470*-(-len(I)//COL))); [o.paste(i,((k%COL)*420,(k//COL)*470)) for k,i in enumerate(I)]; o.save(N+'/rn/'+ARG[0])
