# -*- coding: utf-8 -*-
"""What is different INSIDE the story missions. adim = a new compulsory step (key: the objective text it comes before),
   arac / silah = another vehicle / weapon in place of the old one, saat / hava = hour and weather the mission is played in.
   The mission's goal, places and ending stay the game's own."""
from icerik import TOPLA,KOVALA,ATLAT,HATER,KORNA,IP,FLOWER,ARMOR
DEG={}
def D(i,*adim,saat=None,hava=None,arac=None,silah=None): DEG[i]=dict(adim=list(adim),saat=saat,hava=hava,arac=arac or {},silah=silah or {})
def A(key,typ,who,msg,text,win='',lose='',gift='',at=None,post=0,to=None):
    """at: exact place when the player gets control only later than the objective text; post: wait after that command instead of before it; to: where the road goes"""
    return dict(key=key if isinstance(key,tuple) else (key,),typ=typ,who=who,msg=msg,text=text,win=win,lose=lose,gift=gift,at=at,post=post,to=to)
def UGRA(x,y): return ('STOP',0,0,0,0.,(x,y,0.))                # stop at a place
def YOL(m): return ('STOP',0,0,0,float(m))                      # stop at the marked spot m metres down the road
def BULUS(ped,m): return ('STOP',ped,0,0,float(m))              # somebody waits there
def NAZIK(m,hp): return ('STOP',0,0,hp,float(m))                # get there without breaking what is in the car
def AVLA(car,ped,s=100): return ('HUNT',car,ped,s,0.)           # ram a fleeing car until it stops
def TAKIP(car,ped,s): return ('TAIL',car,ped,s,0.)              # follow a car, not too close, not too far
YAGMUR,SIS=8,9
# ------------------------------------------------ Los Santos
D(11,arac={412:566})
D(12,A('INT2_O',ATLAT(566,102),'Ryder','Arkamızda Ballas var, onları evime götüremeyiz!','Peşindeki Ballas arabasını atlat: aranı iyice aç.','Kimse kalmadı, şimdi eve.',to=(2473,-1692)))
D(13,A('HOOD3_B',BULUS(105,200),'Sweet','Boyamız bitiyor, bizim çocuk yolda yenisini verecek.','Grove üyesinin yanında dur ve yeni boyaları al.','Boyalar tamam, Ballas duvarlarına devam.'))
D(14,A('SW1B_1',BULUS(106,130),'Ryder','Torbacının evine hazırlıksız girmeyelim.','Grove üyesinin yanına git ve çelik yeleği al.','Yelek sende, şimdi torbacının evine.',gift='A',to=(2171,-1676)))
D(15,A('TWAR2_C',UGRA(1941,-1773),'Sweet','Depo boş. Bu açlıkla bir de arabayı itmeyelim.','Önce Idlewood benzinliğine uğra ve arabayı durdur.','Depo doldu. Big Smoke hâlâ aç.',gift='Z'),arac={412:566})
D(16,A('SWE2_D',KOVALA(566,102,1,30),'Big Smoke','Silah sesini Ballas da duymuş, geliyorlar!','30 saniye dayan ya da Ballas arabasını patlat.','Atış dersi işe yaradı. Şimdi eve.'))
D(17,A('SWE4_01',TAKIP(492,107,20),'Sweet','Gözcümüz Ballas\'ın yerini biliyor, arabasını takip et.','Gözcünün arabasını 20 saniye takip et: çarpma, uzaklaşma.','Yeri öğrendik. Şimdi Ballas düşünsün.','Gözcüyü kaybettik, yolu kendimiz buluruz.',to=(2075,-1831)),saat=22)
D(18,arac={405:566},hava=YAGMUR)
D(19,A('S6_03',UGRA(2485,-1668),'Sweet','Cesar beklesin, önce mahalle arabayı görsün.','Alçak arabayı Grove Street\'e götür ve durdur.','Bütün mahalle arabaya hayran kaldı.'))
D(20,A('TWAR654',TOPLA(FLOWER,3),'Sweet','Cenazeye eli boş gidilmez.','Yoldaki 3 çiçek demetini al.','Çiçekler tamam, şimdi mezarlığa.','Çiçekler kaldı, vakit yok.'))
D(21,A('CM2_3',AVLA(566,102),'Tenpenny','Ballas gözcüsü Glen Park\'a haber götürüyor. Yetişmesin!','Ballas gözcüsünün arabasına çarp ve onu durdur.','Gözcü durdu, Glen Park\'ın haberi yok.','Gözcü kaçtı, Glen Park seni bekliyor.',to=(1968,-1157)),
     A('CM2_5',HATER(103,22,3),IP,'Glen Park\'ın nöbetçileri seni gördü!','3 Ballas nöbetçisini yere ser.','Nöbetçiler yok, şimdi bölgeyi ele geçir.',to=(1968,-1157)),saat=20)
D(22,A('CRA1_01',KOVALA(467,108,1,30),'Tenpenny','Vagos molotofları aldığını gördü. Oyalanma.','30 saniye dayan ya da Vagos arabasını patlat.','Peşin temiz, şimdi çete evine.'),saat=23)
D(23,A('CSH3_1',AVLA(405,111),'Pulaski','Rus kurye buluşmanın yerini biliyor.','Rus kuryenin arabasına çarp ve onu durdur.','Kurye konuştu: buluşma limandaki depoda.','Kurye kaçtı ama yönü belli: limandaki depo.'),arac={429:415})
D(24,A('GUNS124',BULUS(106,200),'Ryder','Deponun anahtarı bizim çocukta, önce onu alalım.','Grove üyesinin yanında dur ve deponun anahtarını al.','Anahtar sende, şimdi depoya.'))
D(25,A('RYD3101',KOVALA(467,109,1,30),'Ryder','Vagos sandıkları geri istiyor!','30 saniye dayan ya da Vagos arabasını patlat.','Sandıklar bizde kaldı.',to=(2451,-1661)))
D(26,A('RY2_02',BULUS(287,200),'Ryder','Bir asker bize deponun planını satacak.','Askerin yanında dur ve deponun planını al.','Plan belli: önce ön kapı, sonra depo kapısı.'))
D(27,A('SMK1_13',BULUS(13,200),'OG Loc','Bir hayranım yolda bekliyor, onu kıramam!','Kızın yanında dur, OG Loc imza versin.','Kız, OG Loc\'u başkası sanmış.',to=(783,-1630)))
D(28,A(('SMK2_2','SMK2_15'),UGRA(2404,-1891),'Big Smoke','Toplantıya aç gidilmez. Önce Cluckin\' Bell!','Willowfield\'daki Cluckin\' Bell\'in önünde dur.','Big Smoke siparişini aldı. Yine iki kişilik.'),arac={405:467})
D(29,A('SMK3_1',TOPLA(ARMOR,2),'Big Smoke','Vagos silahlı. Yelekleri yolda bıraktırdım.','Yoldaki 2 çelik yeleği al.','Yelekler tamam, şimdi istasyona.','Yeleksiz de olur... umarım.',gift='A'))
D(30,A('DGS1_1',ATLAT(405,111),'Big Smoke','Ruslar bizi izliyor, buluşmaya kadar gelmesinler.','Peşindeki Rus arabasını atlat: aranı iyice aç.','İzimizi kaybettiler.'),arac={560:445})
D(31,A('MUS1_19',ATLAT(439,18),'OG Loc','Partinin sahibi minibüsünün peşine düştü!','Peşindeki arabayı atlat: aranı iyice aç.','Parti bitti, müzik bizde.'))
D(32,A('STP2_1',BULUS(14,200),'OG Loc','Madd Dogg\'un eski bahçıvanı evi iyi bilir.','Bahçıvanın yanında dur ve evin planını al.','Arka kapı hep açıkmış.'),saat=23)
D(33,hava=YAGMUR)
D(34,A('STP4_04',HATER(103,32,3),'Sweet','Arka sokaktan da geliyorlar!','Arka sokaktan gelen 3 Ballas üyesini yere ser.','Arka sokak temiz.',at=13403))
D(36,saat=21)
D(37,A('LAF1_3',TAKIP(492,107,20),'Sweet','Diğer Grove arabası önden gidiyor, ondan kopma.','Grove arabasını 20 saniye takip et: çarpma, uzaklaşma.','Konvoy yolda, sıradaki yer motel.','Konvoy dağıldı, motelde buluşuruz.'))
D(38,hava=YAGMUR)
# ------------------------------------------------ countryside
D(39,A('BCR1_18',BULUS(161,170),'Tenpenny','Muhbirin kulübesini gören bir oduncu var.','Oduncunun yanında dur ve kulübeyi sor.','Kulübe dağın tepesinde, etrafı ajan dolu.'),hava=SIS)
D(41,A('CAT112',ATLAT(599,283),'Catalina','Şerif peşimizde, sakın evime götürme!','Peşindeki şerif arabasını atlat: aranı iyice aç.','Catalina ilk kez susuyor.',to=(867,-30)))
D(42,hava=16)
D(43,A('CAT3_05',YOL(230),'Catalina','Dorse sallanıyor! Kenara çek de bir bak.','İşaretli yerde tankeri durdur ve dorseyi kontrol et.','Dorse sağlam, yola devam.'))
D(44,saat=22)
D(46,A('TRU1_1',BULUS(158,200),'The Truth','Çiftliğin eski bekçisi çitin açık yerini biliyor, dostum.','Yaşlı çiftçinin yanında dur ve yolu sor.','Biçerdöver arka tarladaymış.',to=(-1047,-1347)))
D(47,A('TRU2_12',YOL(230),'The Truth','Motor kızdı, dostum. Karavan biraz nefes alsın.','İşaretli yerde karavanı durdur, motor soğusun.','Motor da rahatladı, evren de.'))
# ------------------------------------------------ San Fierro
D(50,A('GAR2_05',HATER(260,5,3),IP,'İşçiler şantiyeye yabancı sokmuyor!','Karşına çıkan 3 işçiyi yere ser.','Yol açıldı, sıra kulübelerde.'))
D(51,A('VAL_5',BULUS(189,180),IP,'Molaya çıkan bir vale otelin düzenini biliyor.','Valenin yanında dur ve otelin düzenini sor.','Valeler arabaları yer altı otoparkına götürüyormuş.',to=(-1748,909)))
D(52,hava=SIS)
D(53,A('WZ1_1',TAKIP(445,118,20),'Woozie','Öncü arabamız yolu biliyor, onu takip et.','Öncü arabayı 20 saniye takip et: çarpma, uzaklaşma.','Yol temiz, toplantıya devam.','Öncüyü kaybettik. Ben zaten görmemiştim.'),arac={405:560})
D(54,A('F4_T0',AVLA(475,122),'Woozie','Da Nang Boys arabamızın peşinde, gözcüleri yolda.','Da Nang gözcüsünün arabasına çarp ve onu durdur.','Gözcü durdu, araba seni bekliyor.','Gözcü kaçtı, otoparkta dikkatli ol.',to=(-1409,-303)))
D(55,A('DRV6_19',KORNA(3),'Woozie','Motorcular asıl arabayı değil seni fark etmeli.','3 kez korna çal ve motorcuların dikkatini çek.','Dikkatleri sende. Şimdi kırsala sür!'))
D(56,A('WZI2_1',NAZIK(240,60),'Woozie','Dinleme cihazı çok hassas, sarsma.','Cihazı işaretli yere çarpmadan götür ve dur.','Cihaz sağlam, şimdi limana.','Cihaz çizildi ama hâlâ çalışıyor.'))
D(57,saat=1)
D(58,A('SYN1_13',BULUS(98,200),'Cesar','Makinede film yok kardeş! Fotoğrafçı yolda bekliyor.','Fotoğrafçının yanında dur ve film al.','Film tamam, şimdi Angel Pine.',to=(-2110,-2420)))
D(59,A('SYN2_60',KOVALA(575,249,1,30),'Jizzy','Rakibimin adamları peşinde, kulübüme getirme!','30 saniye dayan ya da peşindeki arabayı patlat.','Peşin temiz, kulübe gel.',to=(-2623,1410)))
D(60,A('SYN3_1',TOPLA(ARMOR,2),'T-Bone','Barikatlar sağlam. Yola sana yelek bıraktırdım.','Yoldaki 2 çelik yeleği al.','Yelekler tamam, minibüse yetiş.','Yeleksiz gidiyorsun demek.',gift='A'),arac={492:405})
D(61,A('SYN4_12',HATER(163,3,2),IP,'Kapıdaki korumalar seni tanıdı!','2 korumayı yere ser.','Kapı temiz, çatıdan girebilirsin.',at=3356))
D(62,hava=YAGMUR)
D(63,A('SYN7_01',AVLA(482,174),'Woozie','Laboratuvara malzeme taşıyan minibüs yolda.','Malzeme minibüsüne çarp ve onu durdur.','Malzeme gitmedi, sıra laboratuvarda.','Minibüs kaçtı, laboratuvar yine de patlayacak.',to=(-1688,1035)))
D(64,silah={32:28})
D(65,arac={521:581})
D(66,A('DRI2_25',BULUS(276,220),'Toreno','T-Bone iyi görünmüyor, bir sağlıkçı ayarladım.','Sağlık görevlisinin yanında dur, T-Bone\'a baksın.','T-Bone: "Sadece bir çizik."',to=(-2623,1410)))
D(67,A('STL1_06',ATLAT(602,98),'Cesar','Arabanın sahibi peşinde kardeş!','Peşindeki arabayı atlat: aranı iyice aç.','Sahibi vazgeçti, garaja gel.',to=(-2031,178)))
D(68,A('STE2_01',BULUS(147,180),'Cesar','Galerideki adamımız alarmı kapatacak.','Galeri çalışanının yanında dur ve onunla konuş.','Alarm kapandı, arabalar bizi bekliyor.',to=(-1632,1207)))
D(69,A('ST4_43',BULUS(153,200),'Cesar','Vincin anahtarını bir liman işçisi satıyor.','Liman işçisinin yanında dur ve vincin anahtarını al.','Anahtar tamam, şimdi limana.'))
D(70,A('STE5_11',BULUS(50,220),'Cesar','Bu plakayla garaja giremezsin kardeş.','Tamircinin yanında dur, plakayı değiştirsin.','Plaka yeni, araba tanınmaz hâlde.',at=2786))
# ------------------------------------------------ desert
D(75,saat=18)
D(76,A('TOR1_06',YOL(230),'Cesar','Böyle tırlara takip cihazı koyarlar kardeş.','İşaretli yerde tırı durdur ve takip cihazını sök.','Cihaz söküldü, izimizi bulamazlar.'))
D(77,A('AIR1_13',AVLA(490,286),'Toreno','Bir ajan o tepeyi bildirmeye gidiyor. Durdur.','Ajanın arabasına çarp ve onu durdur.','Ajan sustu, tepeye çık.','Ajan kaçtı, tepede kalabalık olacak.',at=3349,to=(-429,2226)))
D(80,saat=21)
# ------------------------------------------------ Las Venturas
D(84,hava=YAGMUR)
D(85,A('PD_16',TAKIP(422,153,20),'Woozie','Ocakta çalışan bir adam sana yolu gösterecek.','İşçinin kamyonetini 20 saniye takip et: çarpma, uzaklaşma.','Yolu öğrendin, ocak ileride.','İşçiyi kaybettin, ocağı haritadan bul.'))
D(86,A('CA3_1',AVLA(482,112),'Woozie','Sahte fişleri taşıyan minibüs yolda.','Sahte fiş minibüsüne çarp ve onu durdur.','Bu fişler kumarhaneye giremeyecek.','Minibüs kaçtı, fabrikayı susturmak şart.',at=2910,post=1,to=(1057,2089)))
D(88,A('CAS4_01',BULUS(159,200),'Rosenberg','Onları en son çölde bir ihtiyar görmüş.','Yaşlı adamın yanında dur, Paul ile Maccer\'ı sor.','Çölde bağıra çağıra dolaşıyorlarmış.',at=5016,post=1,to=(-735,2398)))
D(89,A('CAS5_00',BULUS(275,180),'Woozie','Bir sağlıkçı hastanede garip adamlar görmüş.','Sağlık görevlisinin yanında dur ve Johnny\'yi sor.','Johnny\'nin yanından ayrılmıyorlarmış.'))
D(90,A('CAS6_10',YOL(200),'Rosenberg','Midem bulanıyor, kenara çek!','İşaretli yerde dur, Rosenberg hava alsın.','Rosenberg: "Lütfen etten bahsetmeyin."',at=713,to=(967,2161)))
D(91,A('CAS9_08',BULUS(61,220),'Salvatore','Bir pilot hangarın anahtarını satıyor.','Pilotun yanında dur ve hangarın anahtarını al.','Anahtar sende, uçak hangarda.'))
D(92,A('CM10_1',ATLAT(445,111),'Salvatore','Forelli\'nin adamları seni izliyor.','Peşindeki arabayı atlat: aranı iyice aç.','Kimse görmedi, şimdi havaalanına.'))
D(93,saat=19,arac={402:560})
D(94,saat=12)
D(96,A('HEI1_29',BULUS(98,200),'Woozie','Film önce basılmalı, fotoğrafçım yolda.','Fotoğrafçının yanında dur ve filmi bastır.','Planlar net çıktı. Şimdi Four Dragons\'a.'))
D(97,A('HEI3_33',BULUS(171,180),'Woozie','Eski bir krupiye kartı kimin taşıdığını biliyor.','Krupiyenin yanında dur ve kartı sor.','Kart bir kadın krupiyedeymiş.',to=(2169,1662)))
D(98,A('HEI2_90',NAZIK(240,50),'Woozie','Patlayıcılar bagajda, sakın çarpma.','Patlayıcıları işaretli yere çarpmadan götür ve dur.','Patlayıcılar sağlam, şimdi havaalanına.','Şansımız varmış, patlamadılar.',to=(1717,1602)))
D(99,saat=22)
D(100,saat=5)
# ------------------------------------------------ back in Los Santos
D(102,arac={603:402})
D(104,A('MAN3_05',UGRA(2404,-1891),'Sweet','Hapiste tek hayalim Cluckin\' Bell\'di.','Willowfield\'daki Cluckin\' Bell\'in önünde dur.','Sweet: "Özgürlüğün tadı bu."'))
D(105,A('MAN5_G0',BULUS(217,200),'Madd Dogg','Klibe bu kıyafetle çıkamam, terzim yolda.','Terzinin yanında dur, Madd Dogg kostümünü alsın.','Madd Dogg hazır, kamera da hazır.',to=(-12,-1117)))
D(106,A('GM1_1',AVLA(566,103),'Sweet','B Dup\'ın gözcüsü haber vermeye gidiyor!','B Dup\'ın gözcüsüne çarp ve arabasını durdur.','B Dup hiçbir şey bilmiyor.','B Dup geldiğimizi biliyor.',to=(1968,-1157)))
D(107,A('GR2_09',KOVALA(566,102,1,30),'Sweet','Ballas geldiğimizi öğrenmiş!','30 saniye dayan ya da Ballas arabasını patlat.','Şimdi Idlewood\'u geri alalım.',to=(2002,-1613)))
D(108,A('R1_01',AVLA(413,30),'Sweet','Yağmacılar mahallenin eşyalarını kaçırıyor!','Yağmacıların minibüsüne çarp ve onu durdur.','Eşyalar mahallede kaldı.','Kaçtılar. Önce eve dönelim.',at=1705,to=(2505,-1670)))
D(109,A('R2_13',BULUS(105,180),'Cesar','Kardeş, Vagos ağır silahlı. Bizimki sana yelek getirdi.','Grove üyesinin yanında dur ve çelik yeleği al.','Yelek tamam, istasyonda buluşalım.',gift='A'))
D(110,A('RM4_2',KOVALA(566,104,1,35),'Sweet','Big Smoke geldiğimizi biliyor, adamlarını yollamış!','35 saniye dayan ya da Ballas arabasını patlat.','Sıra Big Smoke\'ta.'))
