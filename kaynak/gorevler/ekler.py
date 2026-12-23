# -*- coding: utf-8 -*-
"""The optional extras of the missions, second design: few of every kind, neighbours never alike, and new kinds of play among them.
   A mission that has a chain of new steps gets at most one extra after it; the others get one or two."""
import icerik as I
from icerik import TOPLA,KONI,HALKA,HIZ,TEPE,UCUS,ZIPLA,TEKER,DRIFT,MAKAS,TEMIZ,INDIR,KAFA,SAGLAM,PATLAT,KORNA,VAR,YARIS,KOVALA,ATLAT,DANS,BURGER,PIZZA,HAY,NOTE,CAM,BEER,NECATI
import degisim as G
def KOMBO(n,s): return ('KOMBO',n,s,0,0.)                          # n enemies, never more than s seconds between two of them
YUMRUK,TABANCA,POMPALI,HAFIF,TUFEK,NISANCI=range(6)
def SILAH(kind,n): return ('SILAH',kind,n,0,0.)
def GERI(s): return ('GERI',s,0,0,0.)
def FREN(kmh,ds): return ('FREN',kmh,ds,0,0.)
def ATLA(kmh): return ('ATLA',kmh,0,0,0.)
def SELFI(): return ('SELFI',0,0,0,0.)
def ASILI(h,s): return ('ASILI',h,0,s,0.)
def ALCAK(h,s): return ('ALCAK',h,0,s,0.)
def BIRAK(obj,n): return ('BIRAK',obj,0,n,0.)
def SORU(dlg): return ('SORU',0,0,0,0.,dict(dlg=dlg))
def GELEN(dlg): return ('ARA',2,0,0,0.,dict(dlg=dlg))
def YANYANA(car,ped,s): return ('YANYANA',car,ped,s,0.)
def PARK(m): return ('PARK',0,0,0,float(m))
def KSIFRE(kod): 
    if kod not in G.KODLAR: G.KODLAR.append(kod)
    return ('KSIFRE',G.KODLAR.index(kod),0,0,0.)
def YUK(hassas,m): return ('YUK',0,hassas,0,float(m))
def PAKET(obj,n): return ('PAKET',obj,0,n,0.)
def POLIS(n): return ('POLIS',n,0,0,0.)
def ROTA(m,hiz,n): return ('ROTA',m,hiz,n,0.)
def DURDUR(car,ped): return ('HUNT',car,ped,100,0.)
K=G.K
K('sweet_alcak','Sweet','Alçak arabayla ilk buluşman, değil mi?',
  ('Direksiyona geçince ilk ne yaparsın?',['Aynayı ve süspansiyonu ayarla','Gaza sonuna kadar bas','Kornaya yapış'],'Güzel. Acele eden kaldırıma çarpar.'),
  ('Karşındaki araba zıplarsa ne yaparsın?',['Ritmi bekle, sonra cevap ver','Ona çarp','Eve dön'],'İşte bu! Ritim her şeydir.'),kotu='Olmadı. Seni orada güldürürler.',son='Hazırsın. Beni utandırma.')
K('smoke_takim','Big Smoke','Bugün ciddi bir gün. Sakin sakin konuşalım.',
  ('Toplantıda yemek var mıdır sence?',['Önce iş, sonra yemek','Sadece yemek','Toplantıyı iptal et'],'Haklısın. Ama ikisi arası kısa olsun.'),
  ('Peki bir şey ters giderse?',['Birlikte çıkarız','Herkes başının çaresine baksın','Big Smoke\'u bırak'],'Birlikte... Tabii. Birlikte.'),kotu='Bu cevap iştahımı kaçırdı.',son='Tamam. Şimdi ceketimi düzeltmem lazım.')
K('toreno_tir','Toreno','Tırın içindeki yükü merak ediyorsun, değil mi?',
  ('Peki sorar mısın?',['Sormazsın','Hemen sorarsın','Açıp bakarsın'],'Doğru. Merak pahalı bir hobidir.'),
  ('Polis çevirirse yükün ne?',['Konserve bezelye','Çok gizli bir şey','Bilmiyorum'],'Bezelye. Kimse bezelye kontrol etmez.'),kotu='Yanlış. Seni şu an uydudan izliyorum.',son='Garaja kadar kırmızı ışıkta bile durma. Yani dur.')
K('kaput','Kaputtaki adam','Tamam! Konuşurum! Yalnız şu arabayı düz sür!',
  ('Beni kumarhaneye mi götürüyorsun? Geri mi?',['Konuşursan yavaşlayacağını söyle','Daha da hızlan','Radyoyu aç'],'Konuşurum! Zarları biz değiştirdik!'),
  ('Kimin adına mı? Söylersem beni bitirirler!',['Woozie\'nin koruyacağını söyle','Umursamadığını söyle','Fren yap'],'Sindacco! Sindacco ailesi adına!'),kotu='AAA! Tamam, tamam, baştan sor!',son='Bir daha arabaya binmeyeceğim.')
K('zero_polis','Zero','Polis telsizini dinliyorum! Heyecandan elim titriyor!',
  ('Motorun numarasını soruyorlar. Ne diyeyim?',['Bakımda olduğunu söyle','Doğruyu söyle','Şarkı söyle'],'Bakımda! Dâhice! Yuttular!'),
  ('Arka planda siren sesin geliyor. Ne bu?',['Müzik kutusu de','Siren de','Kuş de'],'Müzik kutusu... Kırmızı mavi ışıklı!'),kotu='Yapma! Telsizde sessizlik oldu!',son='Hatta kalıyorum. Yani... Kapatıyorum. Bekleyen var.')
K('dogg_kafiye','Madd Dogg','Isınalım! Ben satırı söylerim, sen bitirirsin.',
  ('"Sabah kalktım, bastım gaza..."',['"Kafiyem taze, sığmaz kaba"','"Bugün hava çok güzel"','"Annem aradı, açamadım"'],'Fena değil! Devam!'),
  ('"Defterim gitti, kalmadı satır..."',['"Çalan pişman, bende hatır"','"Yenisini aldım kırtasiyeden"','"Neyse"'],'Oho! Bu iyiydi!'),
  ('"Şehir uyur, Dogg uyanık..."',['"Beton çatlak, sahne yanık"','"Ben de uyumak istiyorum"','"Saat kaç?"'],'Bunu albüme koyuyorum!'),kotu='Kafiye nerede? Kafiyesiz olmaz!',son='Isındık. Kamera beni bekliyor!')
E={}
def M(i,*t): E[i]=t
def T(key,typ,who,msg,text,win='',lose='',gift='',d=4): return I.task(key,typ,who,msg,text,win,lose,gift,d)
# ---------------------------------------------- Los Santos
M(11,T('INTRO2K',ZIPLA(3),'Sweet','Bisiklete binmeyi unutmadın, değil mi?','BMX ile 3 kez zıpla: ikinci ateş tuşunu basılı tut, sonra bırak.','Sweet: "Unutmamışsın."','Olsun, bisiklet unutulmaz derler.',d=8))
M(12,T('HOOD2_A',TEMIZ(25),'Ryder','Arabam yeni yıkandı, bir çizik görürsem yürürsün.','25 saniye boyunca arabayı hiçbir yere çarpmadan sür.','Ryder etkilendi ama belli etmiyor.','Ryder çiziği gördü. Yandın.'))
M(13,T('HOOD3_A',KORNA(5),'Sweet','Mahalle seni özledi, bir selam ver.','Yolda giderken 5 kez korna çal.','Bütün mahalle pencereye çıktı.'))
M(14,T('SW1B_F',SILAH(YUMRUK,2),'Ryder','Mermi harcama, bunlara yumruk bile fazla.','2 düşmanı yumrukla ya da sopayla yere ser.','Ryder: "Ucuza geldi."','Ryder mermileri saymaya başladı.',gift='H',d=5))
M(15,T('TW2_Z',DRIFT(4),'Ryder','Bagaj dolu, Big Smoke dolu. Kaydır bakalım!','El freniyle kaydır: toplam 4 saniye drift yap.','Big Smoke gazozunu döktü ama alkışladı.'))
M(16,T('SWE2_A',MAKAS(4),'Big Smoke','Emmet kapıyı kapatmadan yetişelim.','Hızlı giderken 4 arabanın dibinden çarpmadan geç.','Emmet kapıyı açık bırakmış zaten.'),
     T('SWE2_D',GERI(4),'Big Smoke','Emmet\'in sokağı dar. Geri geri gitmeyi biliyor musun?','Toplam 4 saniye geri geri sür.','Big Smoke: "Aynadan çok yakışıklı görünüyorum."','Big Smoke önüne baktı: yine öne gidiyoruz.'))
M(17,T('SWE4_03',VAR(2075,-1831,13,25),'Sweet','Polis peşimizde! Boyacı kapanmadan yetiş.','Süre bitmeden Pay \'n\' Spray\'e var.','Yeni renk, yeni hayat.','Boyacı çayını bitirdi, hâlâ bekliyor.',d=2))
M(18,T('SW5_A2',HIZ(80,12),'Sweet','Etrafımı sardılar, çabuk ol!','Toplam 12 saniye boyunca 80 km/s üstünde kal.','Sweet siren sandı, sevinmedi.','Sweet hâlâ bekliyor.',d=3),
     T('SW5_J',KOMBO(2,8),'Sweet','Merdivenler kalabalık. Nefes aldırma!','Art arda 2 düşman indir: arada en fazla 8 saniye olsun.','Merdivenler boşaldı.','Arayı açtın, toparlandılar.',gift='A',d=2))
M(19,T('S6_01',SORU('sweet_alcak'),'Sweet','Garaja varana kadar iki şey soracağım.','1, 2, 3 tuşlarıyla Sweet\'e yanıt ver.','Sweet başını salladı: hazırsın.','Sweet radyoyu açtı. Konu kapandı.'))
M(20,T('TWAR612',KAFA(2,75),'Sweet','Saygı böyle kazanılır.','75 saniyede 2 düşmanı kafadan vur.','Sweet: "Bu, onun içindi."'),
     T('TWAR646',TEPE(120),'Sweet','Buradan hemen uzaklaşalım.','Arabayla 120 km/s hıza ulaş.','Mezarlık arkada kaldı.',d=6))
M(21,T('CM2_16',INDIR(5,75),'Sweet','Zurna sustu ama orkestrası duruyor.','75 saniyede 5 Ballas üyesi indir.','Glen Park\'ta artık kuşlar ötüyor.','Orkestra bis yaptı.',gift='H',d=6))
M(22,T('CRA1_05',SAGLAM(50,30),'Tenpenny','Yanma sakın. Raporla uğraşamam.','30 saniye boyunca en fazla 50 can kaybet.','Kaşların bile duruyor.','Biraz is kokuyorsun.',d=8))
M(23,T('CSH3_13',SILAH(TABANCA,3),'Pulaski','Ruslar tabancadan anlar. Dillerinden konuş.','3 düşmanı tabancayla indir.','Pulaski: "Temiz iş. Üzüldüm."','Başka silah kullandın, sayılmaz.',gift='A',d=3))
M(25,T('RYD3_M',KAFA(2,45),'Ryder','Vagos treni soyuyor! O bizim trenimiz!','45 saniyede 2 Vagos üyesini kafadan vur.','Ryder: "Tren bizim, hayat güzel."','Vagos kutulara bindi gitti.',d=2))
M(26,T('RY2_59',KOMBO(3,12),'Ryder','Alarm çalmadan üst üste hallet!','Art arda 3 asker indir: arada en fazla 12 saniye olsun.','Depo sana kaldı.','Arayı açtın, yenileri geldi.',gift='A'))
M(27,T('SMK1_10',TOPLA(NOTE,3),'OG Loc','Sözlerim camdan uçtu! Onlar benim hayatım!','Yola uçan 3 rap defterini topla.','Defterler kurtuldu. Kulaklarımız kurtulmadı.','Rüzgâr da bir eleştirmendir.'))
M(29,T('SMK3_22',TEKER(3),'Big Smoke','Madem dönüyoruz, şık dönelim.','Motorla ön tekeri kaldır: toplam 3 saniye tek teker git.','Big Smoke arkada dua etti.'))
M(30,T('SMO4_BG',INDIR(5,90),'Big Smoke','Sadece iş demiştim, değil mi?','90 saniyede 5 düşman indir.','Big Smoke: "İşte buna iş derim."',gift='H',d=2))
M(31,T('MUS1_5',SELFI(),'OG Loc','Plajdasın! Bir hatıra çek, ben de görüneyim!','Yaya olarak telefonu aç ve bir selfie çek.','OG Loc kadraja giremedi. Üzgün.','Hatıra kalmadı.',d=6))
M(32,T('STP2_30',TEPE(130),'OG Loc','Güvenlik arabaya biniyor! Kafiyelerimi kaptırma!','Arabayla veya motorla 130 km/s hıza ulaş.','Kafiyeler güvende, güvenlik tozda.','Güvenlik el salladı. Geçerken.',d=8))
M(33,T('STP3_02',ROTA(170,20,5),'OG Loc','Öbür şoförler dakiktir. Sen daha dakik ol!','Süre bitmeden 5 kırmızı noktadan sırayla geç.','Erken bile geldin.','Şoförler saatine baktı.'),
     T('STP3_09',ATLA(60),'OG Loc','Direksiyonu bırak ve atla! Filmlerdeki gibi!','Araba 60 km/s üstündeyken kapıyı aç ve atla.','Tam bir film sahnesi.','Atlayış biraz usluydu.',d=2))
M(34,T('STP4_02',SILAH(HAFIF,4),'Sweet','Davetsiz misafirler pastaya dokunamaz!','4 düşmanı hafif otomatik silahla indir.','Pasta sapasağlam.','Pastaya biri dokundu.',gift='A',d=3),
     T('STP4_03',KAFA(2,60),'Sweet','Köprüdekiler manzaraya dalmış, uyandır şunları.','60 saniyede 2 düşmanı kafadan vur.','Köprü sessiz.'))
M(36,T('CES1_04',KSIFRE('.-.-'),'Cesar','Yarışa gelenler birbirini böyle tanır.','Kornayla ritmi çal: kısa, uzun, kısa, uzun.','Cesar kornayla güldü.','Olsun kardeş, ritim sonradan gelir.'))
M(37,T('LAF1_3',SORU('smoke_takim'),'Big Smoke','Yolda biraz konuşalım, içim sıkıldı.','1, 2, 3 tuşlarıyla Big Smoke\'a yanıt ver.','Big Smoke ceketini düzeltti.','Big Smoke camdan dışarı baktı.'),
     T('LAF1_6',KOMBO(3,14),'Sweet','SWAT otele kahvaltıya gelmiş! Servisi hızlı yap!','Art arda 3 polis indir: arada en fazla 14 saniye olsun.','Kahvaltı bitti.','Servis yavaş kaldı.',gift='A',d=3))
M(38,T('LA1_31',INDIR(6,90),'Cesar','Kardeşin için. Pes etme!','90 saniyede 6 Ballas üyesi indir.','Cesar: "Seninleyim, kardeş."','Dayan, daha bitmedi.',gift='H',d=3))
# ---------------------------------------------- countryside
M(39,T('BCR1_17',UCUS(25),'Tenpenny','Fotoğrafı getir. Nasıl geldiğin umurumda değil.','Tümseklerden uç: havada toplam 2,5 saniye kal.','Tenpenny dürbünle izledi. Etkilenmedi.'))
M(42,T('CAT2_16',KAFA(3,90),'Catalina','Hepsi benim üstüme geliyor! Bak, BANA!','90 saniyede 3 polisi kafadan vur.','Catalina: "Romantiksin."','Catalina hepsini kendi halletti.',gift='A',d=3),
     T('CAT2_19',SAGLAM(50,25),'Catalina','Sakın ölme! Ölürsen seni gebertirim!','25 saniye boyunca en fazla 50 can kaybet.','Catalina bir an gülümsedi. Emin değiliz.','Catalina: "Çok kan var. Güzel."',d=2))
M(44,T('CAT4_13',DRIFT(4),'Catalina','Toprak yol! Kaydırmazsan ben iner, yürürüm!','El freniyle kaydır: toplam 4 saniye drift yap.','Catalina çığlık attı. Mutluluktan. Galiba.','Catalina yürümedi, ama surat astı.',d=8))
M(46,T('TRU1_5',TOPLA(HAY,4),'The Truth','Tarlanın ruhu saman balyalarında, dostum.','Biçerdöverle 4 saman balyasının üzerinden geç.','Tarla sana teşekkür etti. Ben duydum.'))
M(47,T('TRU2_12',YARIS(448,155,-2031,178,28),NECATI,'Pizzayı San Fierro\'ya senden önce götürürüm!','Kurye Necati\'den önce San Fierro\'daki garaja var.','Kurye Necati: "Trafik vardı."','Kurye Necati bahşişi kaptı.',d=8))
M(49,T('GAR1_22',KORNA(4),'The Truth','Dört yöne selam ver, dostum. Evren cevap verir.','Yolda giderken 4 kez korna çal.','Bir köpek havladı. Evren konuştu.','Evren cevap bekliyordu.',d=8),
     T('GAR1_22',PAKET(PIZZA,3),NECATI,'San Fierro\'daki ilk siparişler! Sen de o yöndesin.','Kırmızı işaretlerin yanından geçerken E ile pizza at: 3 isabet.','Pizzalar sıcak gitti. Bahşiş Necati\'de.','Pizzalar çimlere gitti.',d=30))
# ---------------------------------------------- San Fierro
M(50,T('GAR2_36',GERI(5),'Kendl','Geri geri giderken çalar ya hani. Dııt dııt.','Beton kamyonuyla toplam 5 saniye geri geri git.','Kendl içinden sayıyordu: beş!','Kendl kulaklarını kapatmıştı zaten.'))
M(51,T('VAL_15',TEMIZ(30,20),'Tenpenny','O araba savcının, emanet gibi sür.','30 saniye boyunca hiçbir yere çarpmadan sür.','Savcı farkına bile varmayacak. Şimdilik.','Savcının sigortası var mıydı?'))
M(52,T('SCR2_02',HIZ(110,20),'Tenpenny','Trene yetişemezsen hiç gelme.','Toplam 20 saniye boyunca 110 km/s üstünde kal.','Makinist sana el salladı.','Tren bir düdük çaldı ve gitti.',d=6),
     T('SCR2_05',SILAH(NISANCI,1),'Tenpenny','İnşaattaki hediyemi kullan, süs diye bırakmadım.','Hedeflerden birini keskin nişancı tüfeğiyle indir.','Tek kurşun. Tenpenny not aldı.','Tüfek süs kaldı.',d=1))
M(53,T('WZ1_B1',KOMBO(3,12),'Woozie','Sağda bir, solda iki. Arada nefes alma.','Art arda 3 düşman indir: arada en fazla 12 saniye olsun.','Woozie ayak seslerini saydı: sıfır.','Birinin nefesini hâlâ duyuyorum.',gift='H',d=2))
M(54,T('F4_T8',MAKAS(4),'Woozie','Arkandan motorlar geliyor. Trafiğin arasına gir.','Hızlı giderken 4 arabanın dibinden çarpmadan geç.','Rüzgârı duydum. Güzel geçtin.','Arabalar sana yol verdi. Kibarlar.',d=10))
M(55,T('DRV6_19',KORNA(4),'Woozie','Yem dediğin ses çıkarır.','Yolda giderken 4 kez korna çal.','Motorcular duydu. Ben de duydum.','Çok sessiz bir yemsin.'))
M(57,T('WUZ4_05',SILAH(YUMRUK,1),'Woozie','Nöbetçi uyanmasın. Bıçak konuşmaz.','Bir nöbetçiyi bıçakla ya da yumrukla indir.','Tek ses yok. Kulağım iyidir, biliyorsun.','O sesi San Fierro\'dan duydum.',d=2),
     T('BRIDGE',SAGLAM(60,40),'Woozie','Köprü üstü kalabalık, kendini koru.','40 saniye boyunca en fazla 60 can kaybet.','Kalp atışın hâlâ sakin.','Topalladığını duyuyorum.',gift='H',d=2))
M(58,T('SYN1_13',ROTA(200,23,6),'Cesar','Dağ yolunu bilir misin? Ben göstereyim kardeş.','Süre bitmeden 6 kırmızı noktadan sırayla geç.','Cesar: "Bu yol artık senin."','Dağ yolu seni yuttu.',d=8))
M(59,T('SYN2_60',DRIFT(5),'Jizzy','Kapıma süzülerek gelinir, stilin olsun.','El freniyle kaydır: toplam 5 saniye drift yap.','Jizzy şapkasını çıkardı.','Lastik var, stil yok.',d=6))
M(60,T('SYN3_1',KONI(5),'T-Bone','Yolumuza koni dizmişler. Dümdüz geç.','Yoldaki 5 trafik konisini devir.','T-Bone ilk kez güldü. Korkunçtu.','Koniler kazandı.'),
     T('SYN3_2',PATLAT(2,90),'T-Bone','Roketatar elinde, barikat önünde. Hesap basit.','90 saniyede 2 araç patlat.','Barikat artık bir hatıra.','Barikat hâlâ barikat.',d=3))
M(62,T('SYN6_01',HIZ(130,12),'Cesar','Helikopter kalkıyor kardeş, bas!','Toplam 12 saniye boyunca 130 km/s üstünde kal.','Pervane sesine yetiştin.','Toz bile kalmadı.'))
M(63,T('SYN7_52',SILAH(HAFIF,4),'Woozie','Laboratuvar kapanıyor, son servis.','4 düşmanı hafif otomatik silahla indir.','Dükkân kapandı.','Biri hâlâ sipariş veriyor.',gift='A',d=2),
     T('SYN7_39',UCUS(15),'Woozie','San Fierro yokuşları boşuna mı var?','Yokuşlardan uç: havada toplam 1,5 saniye kal.','Tekerlerin sesi kesildi. Uçtun.'))
M(64,T('SYN5_02',KAFA(3,90),'Cesar','Çatılar senin, kardeş.','90 saniyede 3 düşmanı kafadan vur.','Triad\'lar şapka çıkardı.',gift='A',d=3))
M(65,T('DRV3_11',MAKAS(5),'T-Bone','Trafik mi? Trafik benden korkar.','Hızlı giderken 5 arabanın dibinden çarpmadan geç.','T-Bone gözünü bile kırpmadı.'),
     T('DRV3_10',TEKER(4),'T-Bone','Paketler tamam, şov zamanı.','Motorla ön tekeri kaldır: toplam 4 saniye tek teker git.','T-Bone telefonla anlattı. Kimse inanmadı.'))
M(66,T('DRI2_12',KOMBO(3,10),'T-Bone','Toreno içeride. Yol aç, durma!','Art arda 3 düşman indir: arada en fazla 10 saniye olsun.','Yol açık.','Durdun! Yol kapandı.',gift='A',d=1))
M(67,T('STL1_03',TEPE(150),'Cesar','Kaçıyor kardeş! Vites büyüt!','Arabayla veya motorla 150 km/s hıza ulaş.','Cesar motor sesini kaydetti.'))
M(68,T('STE2_05',FREN(120,45),'Cesar','Galeriden çıkan arabanın frenini bir dene.','120 km/s hıza ulaş, sonra 4,5 saniyede tamamen dur.','Fren tutuyor. Emniyet kemeri de.','Fren biraz geç geldi.'))
M(69,T('ST4_26',TEMIZ(30),'Cesar','O araba gemiyle geldi, çizikle gitmesin.','30 saniye boyunca hiçbir yere çarpmadan sür.','Cesar kapıyı eldivenle açtı.','Boyacı arandı.'))
M(70,T('STE5_11',ROTA(180,27,6),'Cesar','O arabanın hakkını ver, kardeş.','Süre bitmeden 6 kırmızı noktadan sırayla geç.','Araba teşekkür etti.','Bu araba daha iyisini bilir.'))
# ---------------------------------------------- desert
M(75,T('DES1_44',UCUS(60),'Toreno','O tekerler yere değmesin diye yapılmış.','Tümseklerden uç: havada toplam 6 saniye kal.','Uydu seni uçak sandı.',d=3))
M(76,T('TOR1_11',KSIFRE('--.'),'Toreno','Bu yolun kamyoncuları böyle selamlaşır.','Tırın kornasıyla ritmi çal: uzun, uzun, kısa.','Karşı şeritten üç tır yanıt verdi.','Kamyoncular seni tanımadı.',d=5),
     T('TOR1_06',GELEN('toreno_tir'),'TELEFON','Toreno arıyor. Tam da vites değiştirirken.','Telefonu aç, Enter\'la yanıtla ve doğru seçenekleri bul.','Bezelyeler yolda.','Toreno hattı kesti.',d=20))
M(77,T('AIR1_10',ATLAT(490,286),'Toreno','Bir ajan daha varmış. Ben dört saymıştım.','Peşindeki ajanı atlat: aranı iyice aç.','Ajan boş yola bakıyor.','Ajan plakanı yazdı.',d=8))
M(79,T('DES6_10',HALKA(4),'Toreno','Gökyüzüne sana küçük bir parkur çizdim.','Dönüş yolunda 4 ışık halkasının içinden geç.','Radar bu gösteriyi kaçırdı.'))
M(80,T('DES9_A9',SILAH(YUMRUK,2),'Toreno','Patlayıcının yanında ateş etme. Yumruğun var.','2 düşmanı yumrukla ya da bıçakla indir.','Uçak hâlâ tek parça. Şimdilik.','Kulağım çınladı. Uçak da.',d=6))
M(81,T('DST8_42',KOMBO(3,10),'The Truth','Koridorlar bir nehir gibi, dostum. Ak.','Art arda 3 asker indir: arada en fazla 10 saniye olsun.','Nehir gibi aktın.','Nehir bir taşa takıldı.',gift='A'),
     T('DST8_35',ASILI(18,10),'The Truth','Gökyüzünde bir ışık görüyorum. Sen de görüyor musun?','Işığın içinde toplam 10 saniye asılı kal.','Bir an için bulut oldun, dostum.','Işık seni beklemekten yoruldu.'))
M(82,T('DE10_04',HALKA(5),'The Truth','Kavanozu çalkalama. Çalkalarsan da şık çalkala.','Dönüş yolunda 5 ışık halkasının içinden geç.','Kavanoz parlıyor. Normal mi bu?'))
# ---------------------------------------------- Las Venturas
M(84,T('CAS1_11',FREN(90,40),'Woozie','Korkutmanın yolu hız değil, ani frendir.','90 km/s hıza ulaş, sonra 4 saniyede tamamen dur.','Kaputtan bir "ANNE!" sesi geldi.','Adam manzaraya alıştı.',d=6),
     T('CAS1_03',SORU('kaput'),'Kaputtaki adam','Dur! Konuşacağım! Ne istersen sor!','1, 2, 3 tuşlarıyla adamı konuştur.','Woozie bu ismi duyunca sustu.','Adam gözlerini kapattı, sustu.',d=6))
M(85,T('PD_28',TEKER(4),'Woozie','Sırtında dinamit, altında motor. Daha ne istersin?','Motorla ön tekeri kaldır: toplam 4 saniye tek teker git.','Dinamit bile alkışladı.'))
M(86,T('CA3_7',SILAH(POMPALI,3),'Woozie','Fabrika dar, pompalı geniş. Matematik bu.','3 düşmanı pompalı tüfekle indir.','Matematik doğru çıktı.','Hesap tutmadı.',gift='A',d=3),
     T('CA3_23',KOVALA(507,125,2,50),'Woozie','Arkandan iki araba sesi geliyor. Kızgın sesler.','Mafya peşinde! 50 saniye dayan ya da arabalarını patlat.','Sesler kesildi.',gift='Z',d=8))
M(88,T('CAS4_16',TOPLA(BEER,5),'Maccer','Çantam delinmiş! Kaynaklarımız yola dökülüyor!','Yola düşen 5 kasa içeceği topla.','Maccer ağladı. Sevinçten.',d=6),
     T('CAS4_06',YARIS(586,247,2175,1679,10),NECATI,'Las Venturas siparişi bende, sen turist taşı!','Kurye Necati\'den önce kumarhaneye var.','Necati: "Motorun yağı bitti."','Necati jetonları saydı bile.',d=8))
M(90,T(('CAS6_EG','CAS6_EE','CAS6_EH','CAS6_EF','CAS6_EJ','CAS6_EK'),INDIR(6,90),'Rosenberg','Sen önde dur, ben arkada manevi destek olurum!','90 saniyede 6 düşman indir.','Rosenberg gözlerini açtı: "Bitti mi?"',gift='H',d=2),
     T('CAS6_G5',ATLAT(445,126),'Rosenberg','Peşimizdeler! Hayır, bakmadım, HİSSETTİM!','Mafya arabasını atlat: aranı iyice aç.','Rosenberg nabzını saydı: iki yüz.','Rosenberg koltuğun altına indi.',d=6))
M(91,T('CAS9_41',ALCAK(35,15),'Rosenberg','Radara yakalanma! Alçaktan uç! Telefonda terliyorum!','Yere 35 metreden yakın, toplam 15 saniye uç.','Radar bomboş. Rosenberg telefonda alkışladı.','Radar seni gördü. Rosenberg telefonu düşürdü.'))
M(92,T('CM10_2',KAFA(4,120),'Rosenberg','Liberty City\'nin en iyi restoranı. Menü: kurşun.','120 saniyede 4 düşmanı kafadan vur.','Hesap ödendi.',gift='A'),
     T('CM10_19',HALKA(4),'Rosenberg','Sağ salim dön. Cenaze masrafına bakmam.','Las Venturas\'a dönerken 4 ışık halkasının içinden geç.','Rosenberg radarı izledi ve ağladı.'))
M(93,T('VCR1__1',SILAH(NISANCI,1),'Tenpenny','Hayalet kasabada hayalet gibi çalış.','Bir korumayı keskin nişancı tüfeğiyle indir.','Rüzgâr bile duymadı.','Herkes duydu, Carl.',d=3))
M(96,T('HEI1_46',SAGLAM(50,35),'Woozie','Çıkış kalabalıkmış, kendini kolla!','35 saniye boyunca en fazla 50 can kaybet.','Ayak seslerin hâlâ çift.',gift='H',d=2),
     T('HEI1_29',POLIS(2),'Woozie','Plan bende, siren sende. Kurtul şunlardan.','2 yıldızdan kurtul: gözden kaybol ya da boya yaptır.','Sirenler uzaklaşıyor. Evet, eminim.','Sirenler hâlâ seninle.',d=10))
M(98,T('HEI2_26',BIRAK(I.CRATE,2),'Woozie','Paraşütleri denemek lazım. Sandıkları sen at.','Uçaktan E ile sandık bırak: yerdeki işaretlere 2 isabet.','Sandıklar yerinde. Paraşüt de çalışıyor.','Sandıklar göle gitti. Balıklar şaşkın.',d=20))
M(99,T('HEI4_06',MAKAS(4),'Woozie','Polis motoruna herkes yol verir. Vermeyenin dibinden geç.','Hızlı giderken 4 arabanın dibinden çarpmadan geç.','Dördünü de duydum. Dördü de korktu.','Fazla kibar bir polissin.'),
     T('HEI4_08',GELEN('zero_polis'),'TELEFON','Zero arıyor. Fısıldıyor. Neden fısıldıyor?','Telefonu aç, Enter\'la yanıtla ve Zero\'yu kurtar.','Polis telsizi yine sıkıcı oldu.','Zero telsizi yuttu. Umarız mecazen.',d=8))
M(100,T('HM5_1',SILAH(TUFEK,4),'Woozie','Ordu deposu. Ordu dilinden konuş.','4 askeri tüfekle indir.','Selam durdular. Yatarak.','Yanlış dil.',gift='A',d=12))
M(101,T('HM9_21',KOMBO(4,14),'Woozie','Koridorlar açılsın, arkadakiler beklemesin!','Art arda 4 düşman indir: arada en fazla 14 saniye olsun.','Zero krokiye tik attı.','Koridorda trafik var.',gift='A',d=3),
     T('HM9_57',SAGLAM(60,45),'Woozie','Kasadan çıkana kadar sapasağlam kal.','45 saniye boyunca en fazla 60 can kaybet.','Para da sen de tek parçasınız.',gift='H',d=3))
# ---------------------------------------------- back in Los Santos
M(102,T('MAN1_04',SILAH(HAFIF,5),'Madd Dogg','Çatımda parti var ve ben davetli değilim!','5 düşmanı hafif otomatik silahla indir.','Parti dağıldı.',gift='A',d=2),
      T('MAN1_13',KAFA(4,120),'Madd Dogg','Villa 4 artı 1, temizlik sende.','120 saniyede 4 düşmanı kafadan vur.','Halılar biraz... Neyse.',gift='H',d=3))
M(103,T('MAN2_26',HALKA(5),'Toreno','Jet senin, gökyüzü senin. Göster kendini.','Çöle dönerken 5 ışık halkasının içinden geç.','Toreno alkışladı. Tek eliyle.'))
M(104,T('MAN3_22',INDIR(7,120),'Sweet','Mahalle geri alınacak!','120 saniyede 7 düşman indir.','Sweet derin bir nefes aldı.',gift='A',d=3),
      T('MAN3_31',DANS(6),'Sweet','Kazandık! Dans etmeden bırakmam.','Arabadan in, düz yerde dur ve J tuşuna bas.','Sweet ritmi tutamadı. Önemi yok.',d=5))
M(105,T('MAN5_G0',SORU('dogg_kafiye'),'Madd Dogg','Sahneye çıkmadan ısınmam lazım. Hazır mısın?','1, 2, 3 tuşlarıyla kafiyeyi tamamla.','Bu nakarat tuttu!','Madd Dogg kulaklığını taktı.'),
      T('MAN5_G5',MAKAS(4),'Madd Dogg','Kaçıyor! Trafiğe takılma, içinden geç!','Hızlı giderken 4 arabanın dibinden çarpmadan geç.','OG Loc aynada seni gördü ve bağırdı.',d=8))
M(106,T('GM1_9',KAFA(3,75),'Sweet','Kapıdakiler içeri davet etmiyor.','75 saniyede 3 düşmanı kafadan vur.','Davetiye geldi.',gift='H',d=2))
M(107,T('GR2_10',KOMBO(4,14),'Sweet','Bir mahalle daha. Bu sefer hiç durmadan.','Art arda 4 düşman indir: arada en fazla 14 saniye olsun.','Idlewood yeşile döndü.','Durdun, onlar durmadı.',gift='H'))
M(109,T('R2_03',SILAH(POMPALI,3),'Cesar','Ara sokaklar dar kardeş, pompalı iyi gider.','3 Vagos üyesini pompalı tüfekle indir.','Sokak genişledi.',gift='A',d=3),
      T('R2_06',SAGLAM(60,40),'Cesar','Bizi kollarken kendini de unutma.','40 saniye boyunca en fazla 60 can kaybet.','Cesar: "Kurşun geçirmezsin kardeş."',gift='H',d=2))
M(110,T('RM4_23',INDIR(7,150),'Sweet','Birinci kat, ikinci kat, durmak yok!','150 saniyede 7 düşman indir.','Katlar temiz.',gift='A',d=3),
      T('RM4_21',KAFA(4,150),'Sweet','Yukarı çıktıkça nişancılar iyileşiyor. Sen daha iyisin.','150 saniyede 4 düşmanı kafadan vur.','En üst kata az kaldı.',gift='H',d=3))
if not getattr(I,'_ek',0):
    I._ek=1
    for i,m in I.MIS.items(): m['beats']=[b for b in m['beats'] if b['k']!='task']+list(E.get(i,()))
