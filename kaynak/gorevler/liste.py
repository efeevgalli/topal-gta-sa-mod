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
ES={int(k):v for k,v in json.load(open('eski.json',encoding='utf-8')).items()}; AD.update(STOP='Yere gitme',BOSS='BOSS'); EK=dict(once=0,simdi=0,aynek=0,birakilan=0)
def satir(t,txt,who,boss,p=''): return f"<li class='{'b' if boss else 'y'}'><s>{e(AD[t])}</s>{e(txt)} <i>({e(who)})</i>{p}</li>"
def ayrica(arac,silah,saat,hava):
    Y=[f'{q[int(p)]} yerine {q[int(v)]}' for w,q in((arac,AR),(silah,SL)) for p,v in w.items()]
    if saat is not None: Y.append(f"saat {saat:02d}:00'da başlıyor")
    if hava is not None: Y.append(HV[hava])
    return Y
e=html.escape; c=dict(adim=0,zincirli=0,boss=0,ek=0,ayni=0); T=[]; o=[]
for nm,a,b in R:
    o.append(f'<h2>{e(nm)}</h2>')
    for i in range(a,b+1):
        m=I.MIS.get(i)
        if not m: continue
        d=D.DEG.get(i) or {}; q=ES[i]; st=[s for z in d.get('adim',[]) for s in z['adim']]; c['zincirli']+=bool(st); c['adim']+=len(st); c['boss']+=sum(s['typ']=='REIS' for s in st)
        L=[satir(s['typ'],s['text'],s['who'],s['typ']=='REIS',' <em>kaldı</em>' if (s['typ'],s['who']) in {(t[0],w) for t,x,w in q['adim']} else '') for s in st]; EK['once']+=sum('kaldı' in l for l in L); T+=[s['text'] for s in st]; Q=[satir(t[0],x,w,0) for t,x,w in q['adim']]
        NE=[]; 
        for x in m['beats']:
            if x['k']=='task' and [x['typ'][0],x['text'],x['who']] not in NE: NE.append([x['typ'][0],x['text'],x['who']])
        T+=[x[1] for x in NE]; c['ek']+=len(NE); old={(x[0],x[2]) for x in q['ek']}
        G='<ol>'+''.join(L)+'</ol>' if L else ''; P='<ol>'+''.join(Q)+'</ol>' if Q else ''
        if NE: G+='<ul>'+''.join(satir(t,x,w,0,f" <u>+{puan(t)} puan</u>"+(' <em>kaldı</em>' if (t,w) in old else '')) for t,x,w in NE)+'</ul>'
        if q['ek']: P+='<ul>'+''.join(satir(t,x,w,t=='BOSS') for t,x,w in q['ek'])+'</ul>'
        EK['aynek']+=sum((t,w) in old for t,x,w in NE); EK['birakilan']+=bool(Q) and not L
        A=ayrica(d.get('arac') or {},d.get('silah') or {},d.get('saat'),d.get('hava')); B0=ayrica(q['arac'],q['silah'],q['saat'],q['hava']); Y=[]
        if A==B0: Y=A
        else: G+='<p class=n>'+e(', '.join(A) or 'Araç, saat ve hava oyunun kendisi')+'</p>'; P+='<p class=n>'+e(', '.join(B0) or 'Araç, saat ve hava oyunun kendisi')+'</p>'
        for w,z in sorted(set(CL.get(i,[]))): Y.append(f"görev süresi {w//60000}:{w//1000%60:02d} yerine {z//60000}:{z//1000%60:02d}")
        tail=f"<p class='n t'>İkisinde de: {e(', '.join(Y))}</p>" if Y else ''
        if not G and not P: c['ayni']+=1; o.append(f"<div class=m><h3>{e(m['title'])} <small>{e(X.get(i,''))}</small></h3><p class='n t'>{'Olduğu gibi bırakıldı: '+e(m['left']) if m['left'] else 'Görevin kendisi aynı'}</p>{tail}</div>"); continue
        none='<p class=n>Yeni bir şey yok, görevin kendisi</p>'
        o.append(f"<div class=m><h3>{e(m['title'])} <small>{e(X.get(i,''))}</small></h3><section class=e><h4>Eskiden</h4>{P or none}</section><section><h4>Şimdi</h4>{G or none}</section>{tail}</div>")
J=open('oda.src.c',encoding='utf-8').read(); J=J[J.index('static BEAT jobs[7]'):J.index('static const char* const JN[7]')]
jobs=[(re.findall(r'"((?:[^"\\]|\\.)*)"',l)[2],int(re.search(r'",(\d+)(?:,0,\d+)?\}',l)[1])) for l in J.splitlines() if '{-1,-1,K_TASK' in l]; assert len(jobs)==7
Jo=open('../boks/oda.src.c',encoding='utf-8').read(); Jo=Jo[Jo.index('static BEAT jobs[7]'):Jo.index('static const char* const JN[7]')]; jo=[(re.findall(r'"((?:[^"\\\\]|\\\\.)*)"',l)[2],int(re.search(r'",(\d+)(?:,0,\d+)?\}',l)[1])) for l in Jo.splitlines() if '{-1,-1,K_TASK' in l]; assert len(jo)==7
JL=lambda q,k: '<ul>'+''.join(f'<li>{e(t)} <u>+{r} puan</u>'+(' <em>kaldı</em>' if k and (t,r) in jo else '')+'</li>' for t,r in q)+'</ul>'
o.append('<h2>Hayran evindeki iş panosu</h2><div class=m><section class=e><h4>Eskiden</h4>'+JL(jo,0)+'</section><section><h4>Şimdi</h4>'+JL(jobs,1)+'</section></div>')
#o.append('<h2>Hayran evindeki iş panosu</h2><div class=m><div><b>7 iş</b><small>istediğin kadar tekrar yapılır</small></div><ul>'+''.join(f'<li>{e(t)} <u>+{r} puan</u></li>' for t,r in jobs)+'</ul></div>')
def komsu(F):
    K=[(i,F(i)) for i in sorted(ES)]; K=[k for k in K if k[1]]; return sum(bool(a[1]&b[1]) for a,b in zip(K,K[1:])),len(K)-1
yt=lambda i:{s['typ'] for z in (D.DEG.get(i) or dict(adim=[]))['adim'] for s in z['adim']}|{x['typ'][0] for x in I.MIS[i]['beats'] if x['k']=='task'}
et=lambda i:{a[0][0] for a in ES[i]['adim']}|{a[0] for a in ES[i]['ek']}
ea=[a for m in ES.values() for a in m['adim']]; ee=[a for m in ES.values() for a in m['ek']]; ty=set().union(*map(yt,ES)); te=set().union(*map(et,ES)); kn,ke=komsu(yt),komsu(et)
tab=[('Görevin parçası olan yeni aşama',len(ea),c['adim']),('Aşama eklenen görev',sum(bool(m['adim']) for m in ES.values()),c['zincirli']),('Bir görevdeki aşama sayısı','1, bir görevde 2','2–4'),('Farklı görev türü',len(te),len(ty)),('Boss',sum(a[0]=='BOSS' for a in ee),c['boss']),('İsteğe bağlı ek görev',len(ee),c['ek']),('Art arda gelip aynı türü tekrarlayan görev',f'{ke[0]} / {ke[1]}',f'{kn[0]} / {kn[1]}')]
print(tab,EK); TB='<table><tr><th></th><th>Eskiden</th><th>Şimdi</th></tr>'+''.join(f'<tr><td>{e(a)}</td><td>{b}</td><td>{d}</td></tr>' for a,b,d in tab)+'</table>'
top=f'''<!doctype html><html lang="tr"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Topal Görevler – görev listesi</title><style>
body{{margin:0;background:#140c22;color:#efe9f8;font:16px/1.5 Bahnschrift,"Segoe UI",sans-serif}}main{{max-width:1160px;margin:0 auto;padding:32px 20px 64px}}h1{{font-size:30px;margin:0 0 4px}}h2{{margin:40px 0 10px;font-size:22px;color:#48d6f0}}p{{margin:4px 0 12px;color:#c9c0da;max-width:70ch}}
.m{{border-top:1px solid #35264f;padding:16px 0;display:grid;grid-template-columns:1fr 1.25fr;gap:4px 32px}}h3,.t{{grid-column:1/-1}}h3{{margin:0;font-size:18px}}h4{{margin:4px 0;font-size:14px;font-weight:400;color:#48d6f0}}.e h4{{color:#b9aecb}}.e{{color:#c0b5d2}}small,i{{color:#b9aecb;font-weight:400}}i{{font-style:normal}}ul,ol{{margin:0 0 6px;padding-left:22px}}li{{margin:5px 0}}u{{text-decoration:none;color:#ffc24b;white-space:nowrap}}em{{font-style:normal;color:#9ad9ff;font-size:14px;white-space:nowrap}}table{{border-collapse:collapse;margin:18px 0}}td,th{{text-align:left;font-weight:400;padding:7px 24px 7px 0;border-bottom:1px solid #35264f}}th{{color:#b9aecb}}td:last-child,th:last-child{{color:#7ee8a2}}
s{{text-decoration:none;display:inline-block;font-size:13px;line-height:20px;padding:0 8px;margin-right:8px;border-radius:10px;background:#35264f;color:#efe9f8}}ol .y s{{background:#1f5a4a;color:#c8ffe4}}.e ol .y s{{background:#35264f;color:#efe9f8}}.b s{{background:#8f2236!important;color:#fff!important}}.o{{color:#d9a8ff}}.n{{margin:0 0 6px;font-size:15px}}@media(max-width:640px){{.m{{grid-template-columns:1fr}}}}</style><main><h1>Topal Görevler</h1>
<p>Hikâye, yerler ve sonlar oyunun kendisi. <b>Numaralı aşamalar</b> görevin parçasıdır ve sırayla gelir. <b>Noktalı satırlar</b> isteğe bağlı ek görevlerdir, bitirince yazan ek görev puanını kazandırır.</p>
<p>T telefonu açar, Enter arar ve yanıtlar, 1, 2, 3 yanıt seçer, E yerdeki işlerde kullanılır. K ek görevi hemen, ana görev aşamasını iki kez kaybedince geçer.</p>
<p>"Eskiden", modun bir önceki sürümüdür. <em>kaldı</em> yazan satırların fikri korunmuştur.</p>{TB}'''
open('gorev_listesi.html','w',encoding='utf-8').write(top+'\n'.join(o)+'</main></html>'); print(c)
# every line of the list must be a line of the add-on that is installed
B=open('D:/SteamLibrary/steamapps/common/Grand Theft Auto San Andreas/modloader/Topal Gorevler/TopalGorev.asi','rb').read(); miss=[t for t in T+[j for j,_ in jobs] if t.encode('cp1254') not in B]; print('lines',len(T)+7,'not in the installed add-on:',miss)
