import warnings; warnings.filterwarnings('ignore')
import sys,numpy as np, verify as v, anim as A, gun; from PIL import Image; from concurrent.futures import ProcessPoolExecutor
if __name__=='__main__':
    v.GG=v.load(); L=A.load(); J=[]
    for n,y in(('colt45/colt45_fire',-60),('ped/gun_stand',60),('uzi/uzi_fire',-60),('ped/walk_player',-60)):
        M=A.world(L[n],.1); c=M[A.ids.index(26)][3,:3][[1,0,2]]; [J.append(([q(M)[-1 if q is gun.topal else 2]],a,(400,400),c,3000)) for q in(gun.cjp,gun.topal) for a in(y,y+180)]
        print(n,{b:np.round(np.degrees(np.arccos(np.clip((np.trace(np.linalg.inv(A.BL[A.ids.index(b)][:3,:3])@(M[A.ids.index(b)]@np.linalg.inv(M[A.par[A.ids.index(b)]]))[:3,:3])-1)/2,-1,1)))) for b in(25,26)})
    with ProcessPoolExecutor(6) as ex: I=list(ex.map(v.R,J))
    o=Image.new('RGB',(1600,1600)); [o.paste(i,((k%4)*400,(k//4)*400)) for k,i in enumerate(I)]; o.save(sys.argv[1])
