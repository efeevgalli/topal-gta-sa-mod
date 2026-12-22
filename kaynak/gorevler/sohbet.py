# -*- coding: utf-8 -*-
"""invented viewers and what they write"""
NICKS='patates_pasa,kornisonkaan,teyzeninkizi,dayi58,gececiburak_,limonlucay,uykusuz_ayi,terlikfirlat,simitsaray7,kaplumbaa,zipkinzeynep,bozukmikrofon,sariyelek_,nohutpilav,kediseverim42,merdiven_altı,vitesyok,cekirdekci,yan_koltuk,ekmekarasi,mor_kalem,pilavustu,lagimvar_,üçüncügöz,saatkaçoldu,hamsikoli,kirikfare,bulutuyku,sessiz_izleyici,haterhasan,tostmakinesi,çayınaltı,ruzgargülü,pofuduk_,kalemkutusu,mavi_hırka'.split(',')
CROWD=dict(
 START=['YAYIN AÇILDIIII','geldim geldim başlama','bugün hangi görev?','ses geliyor mu','mısır patlattım hazırım','ilk yayınım, selam','kahvemi aldım','bu görevi üç kere kaldım','hoş geldik','başlasın şenlik'],
 WIN=['YAPTIII','usta işi','klip klip klip','nasıl ya','bunu kaydettim','elin dert görmesin','eyvallah kral hareket','paramı geri alabilir miyim','efsane','ben yapamazdım'],
 LOSE=['olsun be','bir dahakine','param gitti :(','kumanda mı bozuk','benim kedi daha iyi','üzülme reis','çok zordu zaten','neredeyse oluyordu','mola ver istersen','bunu görmemiş olalım'],
 KILL=['temiz','geçmiş olsun','biri daha','onu da aldı','dinlensin biraz','çok kibarsın','selam söyle','yere yatıp düşünsün'],
 HEAD=['KAFADAAAN','şapkası uçtu','gözlük gözlük','nişana bak','bu neydi böyle','hile var diyenler?','tık diye'],
 CRASH=['yavaaaş','kaporta gitti','sigorta ağlıyor','o direk oradaydı','ehliyet kasaptan mı','boya badana lazım','arabaya üzüldüm','fren sol pedal','duvar sana çarptı'],
 FAST=['kemer tak kemer','rüzgâr oldu','ekran kartım ısındı','radar var radar!','uçuyoruz','annem bakıyor yavaş','makas makas makas'],
 COPS=['polis geliyor','ben yapmadım','yıldız topluyoruz','kaç kaç kaç','siren sevenler?','hatıra fotoğrafı','avukatım yolda'],
 AIR=['uçtuuu','iniş takımları?','havadayız sayın yolcular','kuş mu o','kaptan konuşuyor','mide kaldı orada','süspansiyon elveda'],
 IDLE=['manzara güzel','acıktım','şu şarkı ne','ödevim vardı','çay koyan var mı','kedi klavyeye bastı','saat kaç oldu','hava bugün güzel','iki dakikaya geliyorum','bu şehirde park yeri yok','arkadaki tabelaya bakın','yavaş konuşun ev uyuyor','mısır bitti','bir bölüm daha'],
 PASS=['GÖREV BİTTİİ','tek seferde mi?!','alkışlar','sıradaki görev!','ben uyumuyorum artık','bunu anlatacağım','havai fişek!','abone oldum'],
 FAIL=['bir daha bir daha','olur öyle','tekrar deneyelim','kayıt vardı di mi','taktik değiştir','ağlamıyorum toz kaçtı','ikinci deneme daha iyi olur'],
 BOSS=['PATRON DÜŞTÜ','can barı bitti','kapanış müziği','tarihe geçtik','bu ana tanık olduk','alkış alkış'],
 POLL=['oylama başladı','ben ilkini seçtim','hile yok di mi','oy verdim','en kaosu seçin','üçüncü üçüncü'],
 LOW=['canın az canın az','hamburger ye','kalp atışımı duyuyorum','saklan saklan','ilk yardım!!'])
ORDER='START WIN LOSE KILL HEAD CRASH FAST COPS AIR IDLE PASS FAIL BOSS POLL LOW'.split()
WIN=['Meydan okuma tamam!','Chat ayağa kalktı.','Bahis kazanıldı.','Bunu herkes gördü.','Klip oldu bile.']
LOSE=['Olmadı, görev devam ediyor.','Bir dahaki sefere.','Chat affetti.','Bahis gitti, moral yerinde.']
EFF=dict(TURBO=('Turbo','20 saniye boyunca araban daha hızlı!'),TAMIR=('Tamir','Araban sıfır gibi oldu.'),KALKAN=('Kalkan','15 saniye boyunca canın azalmaz.'),CAN=('Can + zırh','Canın ve zırhın doldu.'),AGIR=('Ağır çekim','10 saniye boyunca her şey yavaş.'),DISKO=('Disko','30 saniye boyunca araban rengârenk.'),RADYO=('Radyo','Radyo kanalını chat değiştirdi.'),HAVAI=('Zıpzıp','12 saniye boyunca araban zıplıyor, yavaş git.'),BOS=('Boş yol','60 saniye boyunca yollarda trafik yok.'),SIS=('Sis','45 saniye boyunca sis çöktü, farlarını aç.'))
EORD='TURBO TAMIR KALKAN CAN AGIR DISKO RADYO HAVAI BOS SIS'.split()
RANK=[(0,'Yeni Yayıncı'),(15000,'Mahalle Yıldızı'),(120000,'Şehir Efsanesi'),(500000,'Eyalet Fenomeni'),(1000000,'Milyonluk Yayıncı'),(2000000,'San Andreas Efsanesi')]
