# -*- coding: utf-8 -*-
"""the list of everything that is in the missions, made from the same content the add-on is built from"""
import json,html,re,sys,ekler,zor as Z,icerik as I,metin as H,degisim as D
src=open('gen.py',encoding='utf-8').read(); HARD=eval(re.search(r'^HARD=(dict\(.*?\))$',src,re.M)[1])
def puan(n): h=HARD[n]; return 5 if h<=.8 else 8 if h<1.2 else 10 if h<1.35 else 15 if h<1.9 else 20
AD=dict(ARA='Telefon',SORU='Yanıt seçme',KONUS='Yüz yüze konuşma',DINLE='Gizlice dinleme',FOTO='Kanıt fotoğrafı',SINYAL='Sinyal takibi',KILIT='Kilit açma',KABLO='Kablo kesme',SIFRE='Şifre çözme',HAFIZA='Işık hafızası',NABIZ='Kalp atışı',DENGE='Denge',HAT='Telsiz frekansı',SIZ='Gizlice geçme',TASI='Eşya taşıma',KUR='Yerleştirme',SAVUN='Savunma',KORU='Koruma',YAYA='Yaya kovalama',SORGU='Sorgu',BUL='Kalabalıkta bulma',GOLGE='Yaya takibi',KAC='Kaçış',ROTA='Kontrol noktaları',HIZB='Hızını koruma',YUK='Hassas yük',YAKIT='Biten benzin',PARK='Tam park',YANYANA='Yan yana sürüş',KONVOY='Konvoy',PAKET='Paket atma',DEVRIYE='Devriyeden kaçma',POLIS='Polisten kurtulma',KSIFRE='Korna şifresi',REIS='BOSS',SELFI='Selfie',HUNT='Araç durdurma',TAIL='Araç takibi',CHASE='Kovalamaca',ESCAPE='Atlatma',THUGS='Baskın',COL='Toplama',RAMP='Rampa',
 KOMBO='Seri',SILAH='Silah şartı',GERI='Geri geri sürüş',FREN='Ani fren',ATLA='Araçtan atlama',ASILI='Havada durma',ALCAK='Alçak uçuş',BIRAK='Havadan bırakma',KILL='Hızlı temizlik',HEAD='Kafadan vuruş',NOHURT='Az hasar',NEAR='Makas',CLEAN='Temiz sürüş',SPEED='Hız',TOP='En yüksek hız',HOP='Zıplama',WHEEL='Tek teker',DRIFT='Drift',AIRT='Havada kalma',HONK='Korna',CONE='Koni',CARS='Araç patlatma',RING='Işık halkası',REACH='Yetişme',RIVAL='Yarış',DANCE='Dans')
CL={}
for q in Z.clocks(): CL.setdefault(q[0],[]).append((q[4],q[5]))
X={36:'yarış',110:'1. bölüm',111:'2. bölüm',112:'3. bölüm'}
R=[('Los Santos',11,38),('Kırsal',39,48),('San Fierro',49,74),('Çöl',75,83),('Las Venturas',84,101),('Los Santos\'a dönüş',102,112)]
AR={}
for l in open('D:/SteamLibrary/steamapps/common/Grand Theft Auto San Andreas/data/vehicles.ide',errors='replace'):
    a=[x.strip() for x in l.split(',')]
    if len(a)>8 and a[0].isdigit(): AR[int(a[0])]=a[1]
AR.update({566:'Tahoma',467:'Oceanic',415:'Cheetah',445:'Admiral',560:'Sultan',405:'Sentinel',581:'BF-400',402:'Buffalo',412:'Voodoo',429:'Banshee',492:'Greenwood',521:'FCR-900',603:'Phoenix'}); HV={8:'yağmur altında geçiyor',16:'yağmur altında geçiyor',9:'sis içinde geçiyor'}; SL={28:'Micro Uzi',32:'Tec-9'}
e=html.escape; c=dict(adim=0,zincirli=0,boss=0,ek=0,ayni=0); T=[]; o=[]
for nm,a,b in R:
    o.append(f'<h2>{e(nm)}</h2>')
    for i in range(a,b+1):
        m=I.MIS.get(i)
        if not m: continue
        L=[]; d=D.DEG.get(i); st=[s for z in (d or dict(adim=[]))['adim'] for s in z['adim']]; c['zincirli']+=bool(st)
        for s in st:
            boss=s['typ']=='REIS'; c['boss']+=boss; c['adim']+=1; T.append(s['text']); L.append(f"<li class='{'b' if boss else 'y'}'><s>{e(AD[s['typ']])}</s>{e(s['text'])} <i>({e(s['who'])})</i></li>")
        Y=[]
        if d:
            for w,q in((d['arac'],AR),(d['silah'],SL)):
                for p,v in w.items(): Y.append(f'{q[p]} yerine {q[v]}')
            if d['saat'] is not None: Y.append(f"saat {d['saat']:02d}:00'da başlıyor")
            if d['hava'] is not None: Y.append(HV[d['hava']])
        for w,q in sorted(set(CL.get(i,[]))): Y.append(f"görev süresi {w//60000}:{w//1000%60:02d} yerine {q//60000}:{q//1000%60:02d}")
        G=['<ol>'+''.join(L)+'</ol>'] if L else []
        E=[]
        for x in m['beats']:
            if x['k']=='task': E.append(f"<li><s>{e(AD[x['typ'][0]])}</s>{e(x['text'])} <i>({e(x['who'])})</i> <u>+{puan(x['typ'][0])} puan</u></li>"); T.append(x['text']); c['ek']+=1
            elif x['k']=='help': E.append(f"<li class=o>Yardım: {e(H.EFF[x['eff']][0])} <i>({e(x['who'])})</i></li>")
        E=list(dict.fromkeys(E))
        if Y: G.append('<p class=n>Ayrıca: '+e(', '.join(Y))+'</p>')
        if E: G.append('<ul>'+''.join(E)+'</ul>')
        if not L and not Y and not E: c['ayni']+=1; G=[f"<p class=n>{'Olduğu gibi bırakıldı: '+e(m['left']) if m['left'] else 'Görevin kendisi aynı'}</p>"]
        o.append(f"<div class=m><div><b>{e(m['title'])}</b><small>{e(X.get(i,''))}</small></div><div>{''.join(G)}</div></div>")
J=open('oda.src.c',encoding='utf-8').read(); J=J[J.index('static BEAT jobs[7]'):J.index('static const char* const JN[7]')]
jobs=[(re.findall(r'"((?:[^"\\]|\\.)*)"',l)[2],int(re.search(r'",(\d+)(?:,0,\d+)?\}',l)[1])) for l in J.splitlines() if '{-1,-1,K_TASK' in l]; assert len(jobs)==7
o.append('<h2>Hayran evindeki iş panosu</h2><div class=m><div><b>7 iş</b><small>istediğin kadar tekrar yapılır</small></div><ul>'+''.join(f'<li>{e(t)} <u>+{r} puan</u></li>' for t,r in jobs)+'</ul></div>')
top=f'''<!doctype html><html lang="tr"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Topal Görevler – görev listesi</title><style>
body{{margin:0;background:#140c22;color:#efe9f8;font:16px/1.5 Bahnschrift,"Segoe UI",sans-serif}}main{{max-width:980px;margin:0 auto;padding:32px 20px 64px}}h1{{font-size:30px;margin:0 0 4px}}h2{{margin:40px 0 10px;font-size:22px;color:#48d6f0}}p{{margin:4px 0 12px;color:#c9c0da;max-width:70ch}}
.m{{border-top:1px solid #35264f;padding:14px 0;display:grid;grid-template-columns:minmax(180px,1fr) 3fr;gap:6px 24px}}.m b{{display:block}}.m small,i{{color:#b9aecb}}i{{font-style:normal}}ul,ol{{margin:0 0 6px;padding-left:22px}}li{{margin:4px 0}}ul{{color:#d8d0e6}}u{{text-decoration:none;color:#ffc24b;white-space:nowrap}}
s{{text-decoration:none;display:inline-block;font-size:13px;line-height:20px;padding:0 8px;margin-right:8px;border-radius:10px;background:#35264f;color:#efe9f8}}ol .y s{{background:#1f5a4a;color:#c8ffe4}}ol .b s{{background:#8f2236;color:#fff}}.o{{color:#d9a8ff}}.n{{margin:0 0 6px;font-size:15px}}@media(max-width:640px){{.m{{grid-template-columns:1fr}}}}</style><main><h1>Topal Görevler</h1>
<p>Hikâye, yerler ve sonlar oyunun kendisi. <b>Numaralı aşamalar</b> görevin parçasıdır ve sırayla gelir. <b>Noktalı satırlar</b> isteğe bağlı ek görevlerdir, bitirince yazan ek görev puanını kazandırır.</p>
<p>T telefonu açar, Enter arar ve yanıtlar, 1, 2, 3 yanıt seçer, E yerdeki işlerde kullanılır. K ek görevi hemen, ana görev aşamasını iki kez kaybedince geçer.</p>
<p>{c['zincirli']} görevde {c['adim']} yeni aşama, {c['boss']} boss, {c['ek']} ek görev.</p>'''
open('gorev_listesi.html','w',encoding='utf-8').write(top+'\n'.join(o)+'</main></html>'); print(c)
# every line of the list must be a line of the add-on that is installed
B=open('D:/SteamLibrary/steamapps/common/Grand Theft Auto San Andreas/modloader/Topal Gorevler/TopalGorev.asi','rb').read(); miss=[t for t in T+[j for j,_ in jobs] if t.encode('cp1254') not in B]; print('lines',len(T)+7,'not in the installed add-on:',miss)
