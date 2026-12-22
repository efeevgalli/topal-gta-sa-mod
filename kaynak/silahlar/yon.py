import sys,os; S='CALISMA'; N=os.path.dirname(os.path.abspath(__file__)); os.chdir(S); sys.path[:0]=[S,N]; W=sys.argv[1:]; sys.argv=['x']
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): import numpy as np,anim as A,gunw
from parca import parts
L=A.load(); D,f=A.img(0); a,s=D['flame.ifp']; L.update({'flame/'+q:v for q,v in A.parse(f[a:a+s]).items()})
def ax(V): c=V-V.mean(0); u=np.linalg.svd(c,full_matrices=False)[2][0]; return u*np.sign(u[0])
q=gunw.gta3({w+'.dff' for w in W})
for w in W:
    for t,b in(('old',q[w+'.dff']),('new',open(f'{N}/out/{w}.dff','rb').read())):
        for n,V,_,_,T in parts(b):
            u=ax(V[np.unique(T)]); print(w,t,n,'tri',len(T),'min',V.min(0).round(2),'max',V.max(0).round(2),'axis',u.round(3),end=' ')
            for an,tt in(('ped/idle_csaw',.1),('flame/flame_fire',.4),('ped/gun_stand',.1)):
                M=A.world(L[an],tt); d=u@M[A.ids.index(24)][:3,:3]; print(an.split('/')[1],'up %.0f side %.0f'%(np.degrees(np.arcsin(d[2])),np.degrees(np.arctan2(d[0],d[1]))),end='; ')
            print()
