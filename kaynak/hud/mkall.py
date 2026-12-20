import sys; sys.path.insert(0,'../ui'); import numpy as np, scenes as X, common as C
from mkp import save
W='brassknuckle golfclub nitestick knifecur bat shovel poolcue katana chnsaw gun_dildo1 gun_dildo2 gun_vibe1 gun_vibe2 flowera gun_cane grenade teargas molotov colt45 silenced desert_eagle chromegun sawnoff shotgspa micro_uzi mp5lng ak47 m4 tec9 cuntgun sniper rocketla heatseek flame minigun satchel bomb spraycan fire_ex camera irgoggles nvgoggles gun_para'.split()
def wp(m):
    D=C.gta3([m+'.dff',m+'.txd']); fr,parts=C.dff(D[m+'.dff']); T=C.txd(D[m+'.txd']); o=[]; R=np.linalg.inv(fr[0][1]) if fr else np.eye(4)
    for f,g in parts:
        if 'flash' in fr[f][0].lower(): continue
        M=fr[f][1]@R; 
        for k,(c,tx) in enumerate(g['mats']):
            q=g['mat']==k
            if q.any(): o.append(dict(V=(np.c_[g['V'],np.ones(len(g['V']))]@M)[:,:3],N=None if g['N'] is None else g['N']@M[:3,:3],uv=g['uv'],tri=g['tri'][q],tex=T.get(tx.lower()),rgb=c[:3],kind='gun',name=m))
    return o,[(fr[f][0],fr[f][1][3,:3].round(2).tolist()) for f,_ in parts]
if __name__=='__main__':
    for g in W:
        Q,info=wp(g); V=np.concatenate([p['V'][np.unique(p['tri'])] for p in Q]); lo,hi=V.min(0),V.max(0); e=hi-lo; c=(lo+hi)/2; up=''
        if e[2]>e[0]*1.6 and g in('nitestick','knifecur','bat','shovel','poolcue','katana','golfclub','gun_cane','gun_dildo1','gun_dildo2','gun_vibe1','gun_vibe2','chnsaw'):
            for p in Q: p['V']=np.c_[p['V'][:,2]-c[2]+c[0],p['V'][:,1],-(p['V'][:,0]-c[0])+c[2]]
            e=e[[2,1,0]]; up='laid'
        f=8.; d=max(e[0]/1.78,e[2],.02)*1.12/2/np.tan(np.radians(f/2)); save('w_'+g,Q,(c[0],c[1]+max(d,.6),c[2]) if d>=.6 else (c[0],c[1]+d,c[2]),c,f,(-.3,.8,.9)); print(g,e.round(2),up,len(info),info if len(info)>1 else '')
