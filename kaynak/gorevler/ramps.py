import sys; sys.path.insert(0,'../ui')
import numpy as np, common as C
def info(m,txd=None):
    D=C.gta3([m+'.dff']); fr,parts=C.dff(D[m+'.dff'])
    V=np.concatenate([np.c_[g['V'],np.ones(len(g['V']))]@fr[f][1] for f,g in parts])[:,:3]
    print(m,'lo',V.min(0).round(2),'hi',V.max(0).round(2))
    top=V[V[:,2]>V[:,2].max()-.4]; bot=V[V[:,2]<V[:,2].min()+.4]; print('   top y',top[:,1].min().round(1),top[:,1].max().round(1),'x',top[:,0].min().round(1),top[:,0].max().round(1),' bottom y',bot[:,1].min().round(1),bot[:,1].max().round(1),'x',bot[:,0].min().round(1),bot[:,0].max().round(1))
for m in ('waterjump1','waterjump2','landjump','landjump2','waterjumpx2','newramp','ramp','cj_burg_1','pizzabox','kb_beer','cj_money_bag','trafficcone','gunbox','cj_fruitcrate1','dyn_h_bale1','beachball','basketball'):
    try: info(m)
    except Exception as e: print(m,'ERR',repr(e)[:100])
