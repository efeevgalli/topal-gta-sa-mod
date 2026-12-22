# -*- coding: utf-8 -*-
"""how far the recoil lifts each gun while firing on and on, at the game's own speed (the add-on's real code moves the bones)"""
import os,sys; sys.argv=['x']; H=os.path.dirname(os.path.abspath(__file__)); exec(open(H+'/sahne.py',encoding='utf-8').read().split("if __name__=='__main__':")[0].replace('__file__',"'"+H.replace('\\','/')+"/sahne.py'"))
from concurrent.futures import ThreadPoolExecutor
L=A.load(); D_,f_=A.img(0); a_,s_=D_['flame.ifp']; L.update({'flame/'+q:x for q,x in A.parse(f_[a_:a_+s_]).items()})
W=[(38,'minigun','ped/idle_csaw',.0327),(37,'flame','ped/idle_csaw',.0327),(28,'micro_uzi','uzi/uzi_fire',.133),(32,'tec9','tec/tec_fire',.133),(29,'mp5','uzi/uzi_fire',.10),(30,'ak47','rifle/rifle_fire',.133),(31,'m4','rifle/rifle_fire',.133),(22,'colt45','colt45/colt45_fire',.30),(24,'deagle','python/python_fire',.75),(27,'spas','buddy/buddy_fire',.33),(25,'pump','shotgun/shotgun_fire',1.07)]
P=ped('ballas1','ballas1'); P['BL']=[P['J'][i]@np.linalg.inv(P['J'][P['par'][i]]) if P['par'][i]>=0 else P['J'][i].copy() for i in range(len(P['ha']))]; ih=[h[0] for h in P['ha']].index(24)
def one(w):
    t,n,an,dt=w; N_=150; base=L['ped/gun_stand']; q0,r0=sample(base,.1,P); q1,_=sample(L[an],.1,P,False); ids=[h[0] for h in P['ha']]; q=np.array([q1[i] if (b in L[an] and b!=0) else q0[i] for i,b in enumerate(ids)]); m=np.eye(4); m[2+1,2]=1.; seq=[(q,np.array([0,0,.02]))]*N_; ev=[]; x=30/FPS; last=-1
    while x<110/FPS:
        k=int(x*FPS); 
        if k!=last: ev.append((k,2,t,0,0,0,-1.,0,0,-1.,0)); last=k
        x+=dt
    ev=ev[:63]; a=run(P,seq,[m]*N_,ev); u=np.array([.99,-.07,.1]) if t not in(37,38) else np.array([.873,-.07,.483]); u/=np.linalg.norm(u); up=lambda M:np.degrees(np.arcsin((u@M[:,ih,:3,:3])[:,2])); d=up(a[:,1])-up(a[:,0]); return n,d,up(a[:,0])[0],len(ev)
with contextlib.redirect_stdout(io.StringIO()):
    with ThreadPoolExecutor(6) as ex: R=list(ex.map(one,W))
for n,d,b,c in R: k=30; print('%-10s own angle %5.1f   firing: mean %+5.1f  highest %+5.1f  lowest %+5.1f   shots %d'%(n,b,d[50:90].mean(),d[k:90].max(),d[k:90].min(),c))
