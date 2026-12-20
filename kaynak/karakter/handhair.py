import warnings; warnings.filterwarnings('ignore')
import sys,numpy as np, verify as v, anim as A, gun, gunw; from PIL import Image; from concurrent.futures import ProcessPoolExecutor
if __name__=='__main__':
    v.GG=v.load(); L=A.load(); D=gunw.gta3({'desert_eagle.dff','desert_eagle.txd'}); W=gunw.weapon(D,'desert_eagle'); J=[]
    for n,y,b,s in(('python/python_fire',60,24,2300),('python/python_fire',-60,24,2300),('rifle/rifle_fire',60,24,2300),('ped/idle_stance',60,24,2300),('ped/walk_player',60,24,2300),('python/python_fire',60,24,700)):
        M=A.world(L[n],.1); c=M[A.ids.index(b)][3,:3][[1,0,2]]; J.append((gun.topal(M)+([gunw.held(W,M)] if 'python' in n else []),y,(600,600),c,s))
    with ProcessPoolExecutor(6) as ex: I=list(ex.map(v.R,J))
    o=Image.new('RGB',(1800,1200)); [o.paste(i,((k%3)*600,(k//3)*600)) for k,i in enumerate(I)]; o.save(sys.argv[1])
