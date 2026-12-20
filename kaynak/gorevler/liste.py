# -*- coding: utf-8 -*-
import json,html,icerik as I,metin as H; from degisim import DEG; from PIL import Image
N=json.load(open('names.json',encoding='utf-8')); X={36:'yarış',110:'1. bölüm',111:'2. bölüm',112:'3. bölüm'}
R=[('Los Santos',11,38),('Kırsal',39,48),('San Fierro',49,74),('Çöl',75,83),('Las Venturas',84,101),('Los Santos\'a dönüş',102,112)]
o=['''<!doctype html><html lang="tr"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Topal Görevler – görev listesi</title><style>
body{margin:0;background:#140c22;color:#efe9f8;font:16px/1.5 Bahnschrift,"Segoe UI",sans-serif}main{max-width:960px;margin:0 auto;padding:32px 20px}h1{font-size:30px;margin:0 0 4px}h2{margin:36px 0 10px;font-size:21px;color:#48d6f0}p{margin:4px 0 12px;color:#b9aecb}
.m{border-top:1px solid #35264f;padding:10px 0;display:grid;grid-template-columns:minmax(180px,1fr) 2.4fr;gap:6px 20px}.m b{display:block}.m small{color:#b9aecb}ul{margin:0;padding-left:18px}li{margin:2px 0}i{font-style:normal;color:#b9aecb}.o{color:#d9a8ff}.b{color:#ff9d7a}.y{color:#7ee8a2}.l{color:#8f84a3}@media(max-width:640px){.m{grid-template-columns:1fr}}</style><main><h1>Topal Görevler</h1><p>Görevlerin amacı, yerleri ve sonu aynı. <span class=y>Yeşil satırlar</span> görevin kendi içinde değişenler: yeni adımlar görevin parçası, yapmadan ilerlemez. Diğer satırlar isteğe bağlı ek görevler. Takılırsan K ikisini de geçer.</p>''']
AD={566:'Tahoma',467:'Oceanic',415:'Cheetah',445:'Admiral',560:'Sultan',405:'Sentinel',581:'BF-400',402:'Buffalo',412:'Voodoo',429:'Banshee',492:'Greenwood',521:'FCR-900',603:'Phoenix'}; HV={8:'yağmur',16:'yağmur',9:'sis'}; SL={28:'Micro Uzi',32:'Tec-9'}
c=dict(step=0,inner=0,untouched=0,task=0,help=0,bar=0,left=0,miss=0,talk=[]); e=html.escape
for nm,a,b in R:
    o.append(f'<h2>{e(nm)}</h2>')
    for i in range(a,b+1):
        m=I.MIS.get(i)
        if not m: continue
        L=[]; Y=[]; d=DEG.get(i)
        if d:
            c['inner']+=1
            for a in d['adim']: Y.append(f"<li class=y>{e(a['text'])} <i>({e(a['who'])})</i></li>"); c['step']+=1
            for w,T in((d['arac'],AD),(d['silah'],SL)):
                for p,q in w.items(): Y.append(f"<li class=y>{T[p]} yerine {T[q]}</li>")
            t=([f"saat {d['saat']:02d}:00'da başlıyor"] if d['saat'] is not None else [])+([{8:'yağmur altında geçiyor',16:'yağmur altında geçiyor',9:'sis içinde geçiyor'}[d['hava']]] if d['hava'] is not None else [])
            if t: Y.append('<li class=y>Görev '+', '.join(t)+'</li>')
        else: c['untouched']+=1
        for x in m['beats']:
            if x['k']=='task': L.append(f"<li>{e(x['text'])} <i>({e(x['who'])})</i></li>"); c['task']+=1
            elif x['k']=='help': L.append(f"<li class=o>Yardım: {e(H.EFF[x['eff']][0])} <i>({e(x['who'])})</i></li>"); c['help']+=1
            elif x['k']=='bar': L.append(f"<li class=b>Can barı: {e(x['name'])}</li>")
        L=list(dict.fromkeys(L)); c['bar']+=sum('class=b' in l for l in L)
        if m['left']: L=[f"<li class=l>Olduğu gibi bırakıldı: {e(m['left'])}</li>"]; c['left']+=1
        elif not L: L=['<li>Yalnızca ipucu altyazıları</li>']; c['talk'].append(m['title'])
        else: c['miss']+=1
        L=Y+L
        o.append(f"<div class=m><div><b>{e(m['title'])}</b><small>{e(X.get(i,''))}</small></div><ul>{''.join(L)}</ul></div>")
o.append('</main></html>'); open('gorev_listesi.html','w',encoding='utf-8').write('\n'.join(o)); print(c)
L=[Image.open(f'p{i}.png') for i in range(12)]; W,H_=1200,675; S=Image.new('RGB',(W*2+12,(H_+12)*3-12),(20,12,34)); [S.paste(L[k].resize((W,H_),Image.LANCZOS),(j%2*(W+12),j//2*(H_+12))) for j,k in enumerate((6,7,8,9,10,11))]; S.save('MASAUSTU/topal/topal_gorevler_yeni.png')
