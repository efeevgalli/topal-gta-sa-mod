import json,place,numpy as np,street
# scene: (texture, nth near the place)
J=dict(grove=['ganggraf04_la'],tag=['grove'],market=['sanpedpawn2','sjmlashop5','downtsign1_la','snpedpost1'],idle=['homies_1','eris_5','heat_04','pizzasign_lae','comptsign3_lae','lastat4','laspryshpsig1','las69str2'],gym=['black256','bincoslae2_128','comptsign2_lae','laglaswall2'],cluck=['cluckbell02_law','downtsign2_la','ganggraf03_la'],furn=['comptfurnitsign2','mural07_la','billbd1_lae','ads003 copy','sunbillb03'],cumps=['mural06_la','shutter03la','sl_pornshopla1b'],ammu=['dt_ammu_sign1','lasplaza8','mural03_la'],free=['cj_sprunk_front2','bobobillboard1'],burger=['burgershotsign1_256'],down=['heat_02','cokopops_1','prolaps01','eris_2','didersachs01'],jeff=['heat_01','discwa1_lae2'],east=['mural04_la','comptsign8_lae','momapapa'])
o=[]
for s,L in J.items():
    x,y,r=street.SPOT[s]
    for t in L:
        P=[p for p in place.panels(t) if np.hypot(p['c'][0]-x,p['c'][1]-y)<r and not (p['asp']>12)]
        P.sort(key=lambda p:-p['A']); seen=[]
        for p in P:
            if any(np.hypot(*(p['c'][:2]-q[:2]))<8 for q in seen): continue
            seen.append(p['c']); o.append(dict(name=f"{s}_{t.replace(' ','')}_{len(seen)}",scene=s,c=p['c'].tolist(),n=p['n'].tolist(),w=float(max(p['w'],p['h']*1.6)),h=float(p['h'])))
            if len(seen)>=2: break
json.dump(o,open('probe.json','w')); print(len(o))
