"""faces without area in every collision file of the mod (and in the game's own, to know what is normal)"""
import colr,glob,numpy as np,sys,os
from rw import rd,names
def bad(b):
    o=[]
    for c in colr.read(b):
        if not len(c['F']): continue
        F=np.array([x[:3] for x in c['F']]); T=np.asarray(c['V'])[F]; e=np.linalg.norm(T-np.roll(T,1,1),axis=2).max(1); a=np.linalg.norm(np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]),axis=1); h=a/e.clip(1e-9)
        k=a<1e-9; t=(h<.004)&~k; 
        if k.any() or t.any(): o.append((c['name'],len(F),'zero',int(k.sum()),'very thin',int(t.sum()),T[k][:3].round(3).tolist()))
    return o
if __name__=='__main__':
    M=sys.argv[1] if len(sys.argv)>1 else 'D:/SteamLibrary/steamapps/common/Grand Theft Auto San Andreas/modloader'
    for f in glob.glob(M+'/**/*.col',recursive=True): print(os.path.relpath(f,M),len(colr.read(open(f,'rb').read())),'models',bad(open(f,'rb').read()))
    z=t=n=0
    for f in names('.col'):
        try:
            for q in bad(rd(f)): z+=q[3]; t+=q[5]; n+=1
        except Exception: pass
    print('the game itself: models',n,'zero',z,'very thin',t)
