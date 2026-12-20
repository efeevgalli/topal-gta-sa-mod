import json
J={j['name']:j for j in json.load(open('probe.json'))}
def g(n,**k): j=dict(J[n]); j.update(k); return j
L=[g('grove_ganggraf04_la_1',d=[1.6],a=[-20,0,20],w=6),g('tag_grove_1',d=[.8],a=[12]),g('market_downtsign1_la_1',a=[8,-8],d=[1.3]),g('idle_homies_1_1'),g('idle_eris_5_1',d=[1.15]),g('idle_pizzasign_lae_1',d=[1.8,1.5,2.2],dz=-1.5),g('idle_laspryshpsig1_1'),g('idle_comptsign3_lae_1',d=[1.5]),
 g('gym_black256_1',a=[15,0]),g('gym_bincoslae2_128_1',d=[2.2,1.8,2.6],a=[-25,-35,25,35]),g('cluck_cluckbell02_law_1',d=[1.7]),g('furn_mural07_la_1',a=[0,10,-10]),g('furn_comptfurnitsign2_1',d=[2.2]),g('cumps_mural06_la_1',a=[10,0]),g('cumps_shutter03la_1',d=[1.0],a=[10]),g('ammu_mural03_la_1',a=[0]),g('ammu_dt_ammu_sign1_1',d=[2.4],w=6,a=[0,-15]),g('free_bobobillboard1_1',a=[-10,0,10],d=[.8]),g('burger_burgershotsign1_256_2',d=[1.6],dz=-.8),g('down_heat_02_2'),g('down_cokopops_1_1'),g('east_mural04_la_1',a=[0,10],d=[1.1]),g('furn_ads003copy_2'),g('furn_sunbillb03_1')]
json.dump(L,open('final.json','w')); print(len(L))
