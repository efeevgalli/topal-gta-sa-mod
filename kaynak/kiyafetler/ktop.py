"""Topal himself in an outfit, for the picture of the wardrobe"""
import warnings; warnings.filterwarnings('ignore')
import sys; sys.path.insert(0,'ui')
from kiypv import *; from common import allanim
an=allanim()['ped/idle_stance']; T=max(q[1][-1] for q in an.values()); M=A.world(an,T*.1); o={}; h=np.radians(131)
for k in (3,5):
    P=parts(k,M); V=np.concatenate([p[0] for p in P]); z0=V[:,2].min(); print(k,V.min(0).round(2),V.max(0).round(2))
    for j,(s,p) in enumerate(zip(BASE,P)):
        X=p[0]-[0,0,z0]; f,r=X[:,1],X[:,0]; o[f'{k}_{j}_V']=X; o[f'{k}_{j}_U']=p[2]; o[f'{k}_{j}_F']=p[3]; im=p[4] if len(p)>4 else None
        if im is None: im=decode(rf((FILES[k][s] if s in FILES[k] else BASE[s])[1]+'.txd'),next(textures(rf((FILES[k][s] if s in FILES[k] else BASE[s])[1]+'.txd'))))
        Image.fromarray(np.array(im)).convert('RGB').save(f'evf/tx/zz_{k}_{j}.png')
np.savez('evf/ktop.npz',**o)
