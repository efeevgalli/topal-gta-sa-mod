# -*- coding: utf-8 -*-
"""What is added to every story mission. key = the mission's own objective text that starts the extra (0 = mission start).
   Everything here is optional for the player: it can be missed, failed or skipped without touching the mission."""
MIS={}
def M(i,title,*beats,quiet=0,left=None): MIS[i]=dict(title=title,beats=list(beats),quiet=quiet,left=left)
def say(key,who,*lines,d=1): return dict(k='say',key=key,who=who,lines=lines,d=d)
def task(key,typ,who,msg,text,win='',lose='',gift='',d=4): return dict(k='task',key=key,typ=typ,who=who,msg=msg,text=text,win=win,lose=lose,gift=gift,d=d)
def destek(key,eff,who,msg,d=5): return dict(k='help',key=key,eff=eff,who=who,msg=msg,d=d)     # a character lends a hand: turbo, repair, vest...
def bar(key,var,name,car=0): return dict(k='bar',key=key,var=var,name=name,car=car,d=0)
# ---- kinds of challenge -------------------------------------------------------------------------------------------
BURGER,PIZZA,BEER,CASH,BAG,CONE,GUNBOX,CRATE,HAY,BBALL,BALL,SPRAY,CAM,FLOWER,TV,HIFI,ARMOR,HEART,DICE,NOTE,MEAT,AMMO,CASE,SHOE,BRIBE,STAR=2703,1582,1950,1212,1550,1238,1271,1355,1453,1598,2114,365,367,325,1518,2226,1242,1240,1851,2894,2804,2041,1210,954,1247,1248
def TOPLA(model,n,foot=0,h=.8): return ('COL',model,n,foot,h)     # collect things on the road ahead (foot=1: on foot)
def KONI(n): return ('CONE',CONE,n,0,.35)                          # knock cones over
def HALKA(n): return ('RING',0,n,0,0.)                              # fly through rings
def HIZ(kmh,s): return ('SPEED',kmh,s,0,0.)
def TEPE(kmh): return ('TOP',kmh,0,0,0.)
def UCUS(ds): return ('AIRT',ds,0,0,0.)                             # tenths of a second in the air
def ZIPLA(n): return ('HOP',n,0,0,0.)
def TEKER(s): return ('WHEEL',s,0,0,0.)
def DRIFT(s): return ('DRIFT',s,0,0,0.)
def MAKAS(n): return ('NEAR',n,0,0,0.)
def TEMIZ(s,hp=30): return ('CLEAN',hp,s,0,0.)
def INDIR(n,s): return ('KILL',n,s,0,0.)
def KAFA(n,s): return ('HEAD',n,s,0,0.)
def SAGLAM(hp,s): return ('NOHURT',hp,s,0,0.)                       # lose at most hp in s seconds
def PATLAT(n,s): return ('CARS',n,s,0,0.)
def KORNA(n): return ('HONK',n,0,0,0.)
def VAR(x,y,z,r=30,t=0): return ('REACH',r,t,0,0.,(x,y,z))
def RAMPA(): return ('RAMP',1633,0,0,0.)
def YARIS(car,ped,x,y,z): return ('RIVAL',car,ped,0,0.,(x,y,z))
def KOVALA(car,ped,n,s): return ('CHASE',car,ped,n,float(s))        # armed cars after the player
def ATLAT(car,ped): return ('ESCAPE',car,ped,1,0.)                  # unarmed tail: shake it off
def HATER(ped,wep,n): return ('THUGS',ped,wep,n,0.)
def PATRON(ped,wep,hp): return ('BOSS',ped,wep,hp,0.)
def DANS(s=6): return ('DANCE',s,0,0,0.)
# weapons: 0 fists 2 golf club 3 nightstick 5 bat 22 pistol 25 shotgun 28 micro uzi 32 tec9
# Everyone who speaks is a character of the story; IP = a plain hint without a speaker's voice.
IP,NECATI='İPUCU','Kurye Necati'
# ============================================== LOS SANTOS ==========================================================
M(11,'Big Smoke',
  say(0,IP,'Görevlerde yanındakiler senden ek işler isteyecek.','Hepsi isteğe bağlı: yapamazsan görev bozulmaz. Geçmek için K tuşuna bas.',d=6),
  task('INTRO2K',ZIPLA(3),'Sweet','Bisiklete binmeyi unutmadın, değil mi?','BMX ile 3 kez zıpla: ikinci ateş tuşunu basılı tut, sonra bırak.','Sweet: "Unutmamışsın."','Olsun, bisiklet unutulmaz derler.',d=8))
M(12,'Ryder',
  task('HOOD2_A',TEMIZ(25),'Ryder','Arabam yeni yıkandı, bir çizik görürsem yürürsün.','25 saniye boyunca arabayı hiçbir yere çarpmadan sür.','Ryder etkilendi ama belli etmiyor.','Ryder çiziği gördü. Yandın.'),
  task('INT2_O',TOPLA(PIZZA,4),'Ryder','Adam pizzaları peşimizden fırlattı! Ziyan olmasın.','Yola saçılan 4 pizza kutusunun üzerinden geçip topla.','Akşam yemeği hazır.','Pizzalar kargalara kaldı.'))
M(13,'Tagging up Turf',
  task('HOOD3_A',KORNA(5),'Sweet','Mahalle seni özledi, bir selam ver.','Yolda giderken 5 kez korna çal.','Bütün mahalle pencereye çıktı.'),
  destek('HOOD3_B','RADYO','Sweet','Bu şarkıyı bir daha duyarsam arabadan inerim.'),
  task('SWE1_B',TOPLA(SPRAY,4),'Sweet','Kutular bagajdan yuvarlandı! Boyasız dönmeyelim.','Yola düşen 4 sprey kutusunu topla.','Boya tamam, duvarlar düşünsün.','Kutular yuvarlandı gitti.'))
M(14,'Cleaning the Hood',
  task('SW1B_B',TEPE(110),'Ryder','Torbacı kaçmadan yetişemezsin, iddiaya varım.','Arabayla 110 km/s hıza ulaş.','Ryder iddiayı kaybetti.'),
  task('SW1B_F',HATER(7,5,2),'Ryder','Torbacının iki arkadaşı geliyor, hazır ol!','Torbacının iki adamını yere ser.','Ryder: "Onlar zaten ısınmaydı."','Adamlar sıkılıp gitti.',gift='H',d=6))
M(15,'Drive-thru',
  task('TWAR2_C',TOPLA(BURGER,3),'Big Smoke','Önden biraz bir şeyler atıştırsam? Yolda üç tane gördüm.','Yoldaki 3 hamburgeri Big Smoke için topla.','Big Smoke: "Bu sadece başlangıçtı."','Big Smoke aç kaldı. Bunu unutmaz.'),
  destek('SWE3_B','TURBO','Ryder','Motora küçük bir ayar çektim. Bas gaza!',d=3),
  task('TW2_Z',DRIFT(4),'Ryder','Bagaj dolu, Big Smoke dolu. Kaydır bakalım!','El freniyle kaydır: toplam 4 saniye drift yap.','Big Smoke kolasını döktü ama alkışladı.'))
M(16,"Nines and AK's",
  task('SWE2_A',MAKAS(4),'Big Smoke','Emmet kapıyı kapatmadan yetişelim.','Hızlı giderken 4 arabanın dibinden çarpmadan geç.','Emmet kapıyı açık bırakmış zaten.'),
  task('SWE2_D',RAMPA(),'Big Smoke','İleride bir rampa var. Ben görmedim say, bas gaza.','Yoldaki rampaya hızlan ve rampadan uç.','Big Smoke uçtu. Tarihe geçti.','Rampayı söküp götürdüler.'))
M(17,'Drive-By',
  task('SWE4_01',HIZ(80,12),'Ryder','Bagaj silah, koltuk kalabalık, gaza bas!','Toplam 12 saniye boyunca 80 km/s üstünde kal.','Sweet kemerini taktı.'),
  task('SWE4_03',VAR(2075,-1831,13,25),'Sweet','Polis peşimizde! Boyacı kapanmadan yetiş.','Süre bitmeden Pay \'n\' Spray\'e var.','Boyacı: "Yine mi sen?"','Boyacı çaya gitmiş, yine de açık bıraktı.',d=2),
  task('SWE4_14',KORNA(4),'Sweet','Dönüyoruz! Mahalle duysun.','Eve dönerken 4 kez korna çal.','Grove Street ayakta.'))
M(18,"Sweet's Girl",
  task('SW5_A2',VAR(2775,-1942,15,60),'Sweet','Etrafımı sardılar, çabuk ol!','Süre bitmeden Sweet\'in olduğu binaya var.','Sweet: "Tam zamanında."','Sweet sabırlı çıktı, hâlâ bekliyor.',d=3),
  task('SW5_J',INDIR(4,60),'Sweet','Merdivenler kalabalık, temizleyerek gel!','60 saniyede 4 düşman indir.','Merdiven pırıl pırıl.',gift='A',d=2),
  destek('SW5_I','TAMIR','Sweet','Arabayı toparladım, bizi eve götür.',d=2))
M(19,'Cesar Vialpando',
  task('S6_01',KORNA(4),'Sweet','Alçak araba dediğin sesiyle gelir.','Garaja giderken 4 kez korna çal.','Bütün sokak döndü baktı.'),
  task('S6_03',TEMIZ(30),'Cesar','Buluşmaya çizik arabayla gelen giremez, kardeş.','Alçak arabayı 30 saniye boyunca hiçbir yere çarpma.','Cesar kaportaya bakıp başını salladı.','Cesar çiziği parmağıyla gösterdi.'))
M(20,'Los Sepulcros',
  task('TWAR612',KAFA(2,75),'Sweet','Saygı böyle kazanılır.','75 saniyede 2 düşmanı kafadan vur.','Ballas şapka takmaya başladı.'),
  destek('TWAR654','BOS','Sweet','Arka sokaktan git, oralar bomboş.'),
  bar('TWAR636',('l',98),'KANE'), bar('TWAR641',('l',98),'KANE'),
  task('TWAR646',ATLAT(412,102),'Sweet','Ballas peşimize takıldı! Kaybettir şunları.','Peşindeki arabayı atlat: aranı iyice aç.','Arkadaki farlar söndü.','Takip eden benzini bitirip döndü.',d=8))
M(21,'Doberman',
  task('CM2_3',TOPLA(AMMO,3),'Sweet','Glen Park boş elle gezilecek yer değil.','Yol üstüne bırakılan 3 mermi kutusunu topla.','Cepler doldu.','Kutular yerinde kaldı.',gift='M'),
  task('CM2_16',PATRON(103,5,450),'Sweet','Dikkat! Ballas\'ın sopalı reisi Zurna Cemal arkandan geliyor.','Zurna Cemal\'i yere ser.','Zurna sustu.','Cemal akort yapmaya gitti.',gift='A',d=6))
M(22,'Burning Desire',
  task('CRA1_01',VAR(2351,-1170,28,45),'Tenpenny','Molotoflar ısınıyor, acele et.','Süre bitmeden çete evine var.','Tenpenny saatine baktı, sustu.','Tenpenny homurdandı ama ev hâlâ yerinde.'),
  say('CRA1_05',IP,'Kızı kurtar: yangın tüpünü al, önündeki aleve sık.'))
M(23,'Gray Imports',
  task('CSH3_1',MAKAS(4),'Tenpenny','Toplantı seni beklemez. Ben hiç beklemem.','Hızlı giderken 4 arabanın dibinden çarpmadan geç.','Trafikten alkış geldi.'),
  task('CSH3_13',INDIR(5,75),'Tenpenny','Depodan kimse elini kolunu sallayarak çıkmasın.','75 saniyede 5 düşman indir.',gift='H',d=3),
  bar('CSH3_54',('l',101),'SİLAH TÜCCARI'),
  destek('CSH3_54','TURBO','Tenpenny','Elinden kaçırırsan fatura sana çıkar. Gazla!',d=2))
M(24,'Home Invasion',
  task('GUNS130',TEMIZ(25),'Ryder','Sessiz sür, albayın uykusu hafifmiş.','Kamyonu 25 saniye boyunca hiçbir yere çarpmadan sür.','Albay öbür tarafına döndü.','Albay bir gözünü açtı.'),
  say('GUNS134','Ryder','Şşşt! Eğilerek yürü, albay uyanmasın.'),
  task('GUNS124',TOPLA(GUNBOX,3),'Ryder','Kasadan üç sandık düştü! Geri dön demiyorum, önüne bak.','Yola düşen 3 silah sandığını topla.','Sandıklar tam, Ryder sakin.','Üç sandık şehrin hediyesi oldu.'),quiet=1)
M(25,'Catalyst',
  destek('RYD3_Z','RADYO','Ryder','Trene kadar aynı şarkıyı dinleyemem, değiştir şunu.'),
  task('RYD3_M',INDIR(3,45),'Ryder','Vagos treni soyuyor! İndir şunları.','45 saniyede 3 Vagos üyesi indir.','Vagos raydan çıktı.',d=2),
  destek('RYD3101','BOS','Ryder','Arka yolu kimse bilmez, oradan kaçalım.',d=3))
M(26,'Robbing Uncle Sam',
  task('RY2_02',HIZ(90,10),'Ryder','Askerler erken yatar, uyanmadan girelim.','Toplam 10 saniye boyunca 90 km/s üstünde kal.'),
  task('RY2_59',INDIR(4,90),'Ryder','Nöbetçiler selam vermiyor. Kaba herifler.','90 saniyede 4 asker indir.','Kışla horlamaya devam etti.',gift='A'),
  destek('RY2_66','CAN','Ryder','Depodan iki yelek aldım, biri senin.',d=2))
M(27,'OG Loc',
  task('SMK1_02',MAKAS(3),'Big Smoke','OG Loc kapıda bekliyor, rap söylemeye başlamadan yetişelim.','Hızlı giderken 3 arabanın dibinden çarpmadan geç.','Henüz ikinci kıtadaydı, kurtardın.'),
  task('SMK1_10',TOPLA(NOTE,3),'OG Loc','Sözlerim camdan uçtu! Onlar benim hayatım!','Yola uçan 3 rap defterini topla.','Maalesef sözler kurtuldu.','Dünya bir albümden kurtuldu.'),
  task('SMK1_13',TEKER(3),'OG Loc','Ben yıldızım, sıradan gidemem! Şov yap!','Motorla ön tekeri kaldır: toplam 3 saniye tek teker git.','OG Loc\'un sesi bir oktav inceldi.'))
M(28,'Running Dog',
  task('SMK2_2',TOPLA(BURGER,5),'Big Smoke','Beyin için protein lazım. Beş tane yeter.','Yoldaki 5 hamburgeri topla.','Big Smoke: "Dokuz olsa iyiydi."','Big Smoke camdan bakıp iç çekti.'),
  destek('SMK2_17','AGIR','Big Smoke','Derin bir nefes al, her şey yavaşlasın.',d=1))
M(29,'Wrong Side of the Tracks',
  say(0,'Big Smoke','Basit iş: trenin yanında git, gerisini ben hallederim.',d=5),
  task('SMK3_1',HIZ(85,10),'Big Smoke','Isınma turu. Trenden hızlı olmamız lazım.','Toplam 10 saniye boyunca 85 km/s üstünde kal.'),
  task('SMK3_3',HIZ(60,18),'Big Smoke','Trenin yanından ayrılma, gözlüğümü takıyorum.','Toplam 18 saniye boyunca 60 km/s üstünde kal, trenin yanında git.','Big Smoke gözlüğü taktı: artık çok daha isabetli!','Big Smoke gözlüğünü bulamadı.',gift='N',d=3),
  say('SMO3_MC','Big Smoke','Tek yapmamız gereken o treni takip etmekti...',d=0),
  task('SMK3_22',TEKER(3),'Big Smoke','Madem dönüyoruz, şık dönelim.','Motorla ön tekeri kaldır: toplam 3 saniye tek teker git.','Big Smoke arkada dua ediyor.'))
M(30,'Just Business',
  task('DGS1_1',KONI(5),'Big Smoke','Yol çalışması var ama ortada çalışan yok.','Yoldaki 5 trafik konisini devir.','Yol açıldı, şehir teşekkür ediyor.','Koniler yerinde, mesai sürüyor.'),
  task('SMO4_BG',INDIR(5,90),'Big Smoke','Sadece iş demiştim, değil mi?','90 saniyede 5 düşman indir.','Mesai bitti.',gift='H',d=2))
M(31,"Life's a Beach",
  task('MUS1_5',VAR(333,-1800,5,60),'OG Loc','Parti başlıyor, ses sistemi lazım!','Süre bitmeden plaj partisine var.','DJ tam plağı değiştiriyordu.','Parti uzun sürüyor, sorun yok.'),
  task('MUS1_19',TOPLA(HIFI,3),'OG Loc','Hoparlörler arkadan dökülüyor!','Yola düşen 3 müzik setini topla.','Komşular şikâyete hazırlanıyor.','OG Loc mikrofonsuz da bağırabiliyor.'))
M(32,"Madd Dogg's Rhymes",
  task('STP2_1',DRIFT(4),'OG Loc','Villaya giden yol virajlı. Boşa gitmesin.','El freniyle kaydır: toplam 4 saniye drift yap.','Asfalt ağladı.'),
  say('STP2_3',IP,'Gölgede dur, muhafızlar seni göremez.'),
  task('STP2_30',TOPLA(NOTE,4),'Madd Dogg','Defterim! En azından sayfalarını geri ver!','Yola uçan 4 kafiye sayfasını topla.','Kafiyeler güvende, kafa karışık.','Rüzgâr artık rap yapıyor.'),quiet=1)
M(33,'Management Issues',
  task('STP3_02',VAR(806,-1620,13,60),'OG Loc','Şoför hamburgerini bitirmek üzere, koş!','Süre bitmeden hamburgerciye var.','Adam daha patatese geçmemiş.','Şoför tatlı da söylemiş, rahatsın.'),
  task('STP3_26',INDIR(2,45),'OG Loc','Şahit istemiyorum, imajım var!','45 saniyede 2 düşman indir.',d=2))
M(34,'House Party',
  task('STP4_02',INDIR(8,100),'Sweet','Davetsiz misafirler pastaya dokunamaz!','100 saniyede 8 düşman indir.','Pasta kurtuldu.',gift='A',d=3),
  task('STP4_03',KAFA(2,60),'Sweet','Köprüdekiler manzaraya dalmış, uyandır şunları.','60 saniyede 2 düşmanı kafadan vur.','Manzara açıldı.'),
  task('STP4_04',SAGLAM(40,30),'Sweet','Yeni tişörtünü deldirme!','30 saniye boyunca en fazla 40 can kaybet.','Tişört sağlam, sen sağlam.',d=2))
M(35,'High Stakes, Low-rider',left='Yarış zaten kendi içinde dengeli; ek hedef dikkati dağıtır.')
M(36,'Cesar Vialpando',
  task('CES1_04',KORNA(4),'Cesar','Geldiğini herkes duysun, kardeş.','Yarışa giderken 4 kez korna çal.','Rakipler çoktan gerildi.'))
M(37,'Reuniting the Families',
  task('LAF1_3',TEMIZ(25),'Big Smoke','Takım elbisem yeni, sarsma.','25 saniye boyunca hiçbir yere çarpmadan sür.','Big Smoke\'un kravatı bile kaymadı.','Big Smoke kravatını düzeltiyor, bozuldu.'),
  task('LAF1_6',INDIR(6,90),'Sweet','SWAT otele kahvaltıya gelmiş!','90 saniyede 6 düşman indir.','Kahvaltı iptal.',gift='A',d=3),
  bar('LAF1_5',('l',40),'SWAT HELİKOPTERİ',car=1))
M(38,'The Green Sabre',
  task('LA1_31',INDIR(6,90),'Cesar','Kardeşin için. Pes etme!','90 saniyede 6 Ballas üyesi indir.','Köprünün altı sessizleşti.',gift='H',d=3),quiet=1)
# ============================================== KIRSAL ===============================================================
M(39,'Badlands',
  task('BCR1_18',HIZ(70,15),'Tenpenny','Dağ yolu uzun, ben sabırsızım.','Toplam 15 saniye boyunca 70 km/s üstünde kal.','Tenpenny saatini cebine koydu.'),
  bar('BCR1_08',('l',284),'MUHBİR'), bar('BCR1_13',('l',284),'MUHBİR'),
  task('BCR1_17',UCUS(25),'Tenpenny','Fotoğrafı getir. Nasıl geldiğin umurumda değil.','Tümseklerden uç: havada toplam 2,5 saniye kal.','Kartallar selam verdi.'))
M(41,'Local Liquor Store',
  destek('CAT108','TURBO','Catalina','Daha hızlı! DAHA HIZLI!',d=2),
  task('CAT112',UCUS(20),'Catalina','Uçur şunu, yoksa ben sürerim!','Tümseklerden uç: havada toplam 2 saniye kal.','Catalina ilk kez sustu.'))
M(42,'Small Town Bank',
  task('CAT2_16',INDIR(4,75),'Catalina','Şerif düello istiyor galiba. Ver gitsin!','75 saniyede 4 polis indir.','Şerif yıldızını bıraktı.',gift='A',d=3),
  task('CAT2_19',SAGLAM(50,25),'Catalina','Sakın ölme! Ölürsen seni gebertirim!','25 saniye boyunca en fazla 50 can kaybet.','Catalina biraz hayal kırıklığına uğradı.',d=2))
M(43,'Tanker Commander',
  task('CAT3_05',KORNA(6),'Catalina','Kamyoncu gibi sür! Bastır şu kornayı!','Tankerle giderken 6 kez korna çal.','Bütün kamyoncular karşılık verdi.'),
  say('CAT3_02',IP,'Dorseyi sert virajda düşürme, yavaş dön.'))
M(44,'Against All Odds',
  say('CAT4_42',IP,'Patlayıcıyı bırak ve hemen uzaklaş.'),
  destek('CAT4_13','TAMIR','Catalina','Bu araba daha ölmedi! Toparladım, sür!',d=2),
  task('CAT4_13',UCUS(15),'Catalina','Saklanmadan önce bir kere uçmadan olmaz.','Tümseklerden uç: havada toplam 1,5 saniye kal.','Catalina alkışladı. Korkutucu.',d=16))
M(46,'Body Harvest',
  task('TRU1_4',SAGLAM(45,40),'The Truth','Çiftçiler pek misafirperver değil, dostum.','40 saniye boyunca en fazla 45 can kaybet.','Hiç çizik yok sayılır.',d=3),
  task('TRU1_5',TOPLA(HAY,4),'The Truth','Tarlanın ruhu saman balyalarında, dostum.','Biçerdöverle 4 saman balyasının üzerinden geç.','Balyalar evrene karıştı.','Balyalar meditasyona devam ediyor.'))
M(47,'Are you going to San Fierro?',
  say('TRU2_02','The Truth','Rüzgâra dikkat, dostum: dumanın içinde uzun kalma.'),
  task('TRU2_12',TOPLA(FLOWER,5),'The Truth','Yolda çiçekler açmış. Toplarsak minibüs mutlu olur.','San Fierro yolunda 5 çiçek demeti topla.','Minibüs mutlu. Gerçekten.','Çiçekler özgür kaldı.',d=8),
  destek('TRU2_12','RADYO','The Truth','Evren başka bir frekansta çalıyor, dostum.',d=70),
  task('TRU2_12',YARIS(448,155,-2031,178,28),NECATI,'Pizzayı San Fierro\'ya senden önce götürürüm!','Kurye Necati\'den önce San Fierro\'daki garaja var.','Necati pizzayı sana ısmarladı.','Necati bahşişi kaptı.',d=125))
M(48,'Wu Zi Mu',left='Yalnızca sohbet sahnesi ve yarış tanıtımı.')
# ============================================== SAN FIERRO ===========================================================
M(49,'Wear Flowers in your Hair',
  task('GAR1_22',TOPLA(CRATE,4),'The Truth','Garaja malzeme lazım, yolda dört sandık gördüm.','Yoldaki 4 malzeme sandığını topla.','Garaj şekilleniyor.','Sandıklar kendi yoluna gitti, dostum.',d=8),
  destek('GAR1_22','BOS','The Truth','Yollar açıldı. Evren bizi seviyor, dostum.',d=80))
M(50,'Deconstruction',
  say('GAR2_05',IP,'Sarı dozerin anahtarı üstünde, kulübeleri onunla yık.'),
  task('GAR2_36',KORNA(3),'Kendl','Geri geri giderken çalar ya hani. Dııt dııt.','Beton kamyonuyla 3 kez korna çal.','İş güvenliği tamam.'))
M(51,'555 WE TIP',
  say('VAL_A27',IP,'Savcının arabası mavi Merit. Gelince onu sen teslim al.'),
  task('VAL_15',TEMIZ(30,20),'Tenpenny','O araba savcının, emanet gibi sür.','30 saniye boyunca hiçbir yere çarpmadan sür.','Savcı bahşiş bile bırakırdı.','Savcı çiziği fark edecek!'),
  task('VAL_51',DRIFT(5),'Tenpenny','İşin bitti, toz ol.','El freniyle kaydır: toplam 5 saniye drift yap.','Vale üniforması ağlıyor.'))
M(52,'Snail Trail',
  task('SCR2_02',HIZ(110,20),'Tenpenny','Trene yetişemezsen hiç gelme.','Toplam 20 saniye boyunca 110 km/s üstünde kal.','Makinist saygı düdüğü çaldı.',d=6),
  say('SCR2_18',IP,'Fazla yaklaşma, aynadan seni görür.'),
  task('SCR2_05',INDIR(2,45),'Tenpenny','İki hedef var, ikisi de konuşmasın.','45 saniyede iki hedefi de indir.','Salyangoz evine çekildi.',d=1))
M(53,'Mountain Cloud Boys',
  task('WZ1_1',TEMIZ(25),'Woozie','Gözlerim görmüyor olabilir ama çarptığını duyarım.','25 saniye boyunca hiçbir yere çarpmadan sür.','Woozie: "Yumuşak bir sürüş. Beğendim."','Woozie: "Duvardı o, değil mi?"'),
  task('WZ1_B1',INDIR(5,90),'Woozie','Sağdalar mı, soldalar mı? Sen hepsini hallet.','90 saniyede 5 düşman indir.','Woozie gülümsüyor, tam karşıya bakarak.',gift='H',d=2),
  destek('WZ1_39','TAMIR','Woozie','Arabayı toparlattım. Görmedim ama eminim.'))
M(54,'Ran Fa Li',
  task('F4_T0',TEPE(150),'Ran Fa Li','...','Arabayla veya motorla 150 km/s hıza ulaş.','Ran Fa Li başını hafifçe salladı.','Ran Fa Li hiçbir şey demedi.'),
  destek('F4_T8','TURBO','Woozie','Arkandan motor sesleri geliyor. Ben olsam hızlanırdım.',d=3))
M(55,'Lure',
  task('DRV6_19',MAKAS(5),'Woozie','Yem dediğin dikkat çeker.','Hızlı giderken 5 arabanın dibinden çarpmadan geç.','Bütün gözler sende.'),
  say('DRV6_2',IP,'Kapıları koru: motorların yanına gelmesine izin verme.'))
M(56,'Amphibious Assault',
  task('WZI2_1',HIZ(100,15),'Woozie','Saçını ıslatmadan önce rüzgâr alsın.','Toplam 15 saniye boyunca 100 km/s üstünde kal.'),
  say('WZI2_5',IP,'Derin nefes al, tünel uzun. Oksijen çubuğuna bak.'),
  say('WZI2_32',IP,'Cihaz yerinde. Görünmeden geri yüz.'),quiet=1)
M(57,'The Da Nang Thang',
  task('WUZ4_05',KAFA(2,60),'Woozie','Konteynerin nöbetçisi sert bakıyormuş. Bana öyle dediler.','60 saniyede 2 düşmanı kafadan vur.','Artık bakmıyor.',d=2),
  task('BRIDGE',SAGLAM(60,40),'Woozie','Köprü üstü kalabalık, kendini koru.','40 saniye boyunca en fazla 60 can kaybet.','Kaptan köşkü senin.',gift='H',d=2))
M(58,'Photo Opportunity',
  task('SYN1_13',YARIS(586,247,-2110,-2420,31),NECATI,'Angel Pine\'a sipariş var. Yolu ben daha iyi bilirim.','Kurye Necati\'den önce Angel Pine\'a var.','Necati: "Motor soğuktu."','Necati yıldızı beş verdi, kendine.',d=8),
  say('SYN1_12','Cesar','Yakınlaştır kardeş, yüzleri net istiyorum.'))
M(59,'Jizzy',
  task('SYN2_01',DRIFT(5),'Jizzy','Limuzin gibi araba, kaydırmazsan ayıp.','El freniyle kaydır: toplam 5 saniye drift yap.','Müşteri puanı: 5 yıldız.'),
  task('SYN2_19',HIZ(90,15),'Jizzy','Otele yetiş, oyalanma!','Toplam 15 saniye boyunca 90 km/s üstünde kal.',d=3),
  task('SYN2_60',RAMPA(),'Jizzy','Benim kapıma uçarak gelinir.','Yoldaki rampaya hızlan ve rampadan uç.','Jizzy kapıda alkışladı.','Rampayı park cezası diye çektiler.'))
M(60,'Outrider',
  task('SYN3_1',MAKAS(4),'T-Bone','Ekip uyuyor, şoför uyanık olsun.','Hızlı giderken 4 arabanın dibinden çarpmadan geç.'),
  task('SYN3_2',PATLAT(2,90),'T-Bone','Roketatar elinde, barikat önünde. Hesap basit.','90 saniyede 2 araç patlat.','Barikat artık hurdalık.',d=3),
  say('SYN3_7','T-Bone','Son barikat! Minibüsü bekletme.'))
M(61,'Ice Cold Killa',
  task('SYN4_20',TEPE(140),'Cesar','Jizzy\'nin kulübüne yavaş gidilmez, kardeş.','Arabayla veya motorla 140 km/s hıza ulaş.'),
  bar('SYN4_99',('l',39),'JIZZY'),
  say('SYN4_33',IP,'Jizzy\'nin telefonunu yerden al.'))
M(62,"Toreno's Last Flight",
  destek('SYN6_01','TURBO','Cesar','Helikopter kalkıyor kardeş, bas!',d=1),
  bar('SYN6_20',('l',149),'TORENO\'NUN HELİKOPTERİ',car=1), bar('SYN6_13',('l',149),'TORENO\'NUN HELİKOPTERİ',car=1),
  say('SYN6_13',IP,'Nişan al: pervaneye değil, gövdeye.'))
M(63,'Yay Ka-Boom-Boom',
  task('SYN7_03',TEMIZ(25,20),'Woozie','Bagajda BOMBA var. Göremiyorum ama tıkırtısını duyuyorum.','25 saniye boyunca hiçbir yere çarpmadan sür.','Woozie nefes aldı.','Woozie kulaklarını kapattı.'),
  task('SYN7_52',INDIR(5,90),'Woozie','Laboratuvar kapanıyor, son servis.','90 saniyede 5 düşman indir.',gift='A',d=2),
  task('SYN7_39',UCUS(15),'Woozie','San Fierro yokuşları boşuna mı var?','Yokuşlardan uç: havada toplam 1,5 saniye kal.','Araba şikâyetçi, sen değilsin.'))
M(64,'Pier 69',
  task('SYN5_02',KAFA(3,90),'Cesar','Çatılar senin, kardeş.','90 saniyede 3 düşmanı kafadan vur.','Çatı tertemiz.',gift='A',d=3),
  bar('SYN5_06',('l',35),'T-BONE'),
  bar('SYN5_08',('l',34),'RYDER'), bar('SYN5_12',('l',34),'RYDER'),
  say('SYN5_07','Cesar','Arkadaş dediğin böyle olmaz. Peşini bırakma.'))
M(65,'T-Bone Mendez',
  task('DRV3_11',KONI(5),'T-Bone','Yolun ortasına koni dizmişler. Dümdüz geç.','Yoldaki 5 trafik konisini devir.','Belediye istifa etti.','Koniler zafer kazandı.'),
  task('DRV3_10',TEKER(4),'T-Bone','Paketler tamam, şov zamanı.','Motorla ön tekeri kaldır: toplam 4 saniye tek teker git.','Paketler de sen de havada.'))
M(66,'Mike Toreno',
  destek('DRI2_18','TURBO','T-Bone','Telefonun şarjı bitiyor, yetişmemiz lazım!',d=4),
  task('DRI2_12',INDIR(4,60),'T-Bone','Toreno içeride, yol aç!','60 saniyede 4 düşman indir.',gift='A',d=1),
  task('DRI2_24',ATLAT(415,124),'Toreno','Havalimanından beri arkamızda bir araba var.','Peşindeki arabayı atlat: aranı iyice aç.','Toreno dikiz aynasına bakmayı bıraktı.','Takipçi sıkıldı, eve döndü.',d=12))
M(67,'Zeroing In',
  destek('STL1_03','BOS','Cesar','Yolları açtırdım kardeş, kaçırma onu.',d=3),
  task('STL1_06',TEMIZ(30),'Cesar','Araba satılık, dikkat et.','30 saniye boyunca hiçbir yere çarpmadan sür.','Alıcı şimdiden hazır.','Fiyat düştü.'))
M(68,'Test Drive',
  task('STE2_02',MAKAS(5),'Cesar','Bana ayak uydur, kardeş.','Hızlı giderken 5 arabanın dibinden çarpmadan geç.','Cesar dikiz aynasından göz kırptı.',d=5),
  task('STE2_05',DRIFT(6),'Cesar','Galeriden çıkan arabanın garantisi var mı?','El freniyle kaydır: toplam 6 saniye drift yap.','Garanti bitti.'))
M(69,'Customs Fast Track',
  task('ST4_43',KORNA(4),'Cesar','Limana geldiğimizi gemiler duysun.','Limana giderken 4 kez korna çal.','Bir yük gemisi cevap verdi.'),
  say('ST4_T01',IP,'Mıknatısı yavaş indir ve arabayı ortala.'),
  task('ST4_26',TEMIZ(30),'Cesar','O araba gemiyle geldi, çizikle gitmesin.','30 saniye boyunca hiçbir yere çarpmadan sür.'))
M(70,'Puncture Wounds',
  task('STE5_11',TEPE(170),'Cesar','O arabanın hakkını ver, kardeş.','Arabayla 170 km/s hıza ulaş.','Radar yeni rekoru yazdı.'),
  say('STE5_07',IP,'Arabanın önüne geç ve dikenleri yoluna bırak.'))
M(71,'Back to School',left='Sınav parkurları saniyeye göre ayarlı.')
M(72,'Air Raid',left='Sabit makineli tüfek bölümü; ek hedefe yer yok.')
M(73,'Supply Lines...',left='Benzinli model uçak süreye karşı; ek hedef görevi bozardı.')
M(74,'New Model Army',left='Strateji oyunu gibi işleyen özel bölüm.')
# ============================================== ÇÖL =================================================================
M(75,'Monster',
  task('DES1_44',UCUS(60),'Toreno','O tekerler yere değmesin diye yapılmış.','Tümseklerden uç: havada toplam 6 saniye kal.','Çöl faresi alkışladı.',d=3))
M(76,'Highjack',
  say('TOR1_10','Cesar','Tırın soluna yanaş ve hızını sabitle, atlıyorum!'),
  task('TOR1_06',HIZ(80,20),'Toreno','Kamyoncu gibi değil, ajan gibi sür.','Tırla toplam 20 saniye boyunca 80 km/s üstünde kal.','Toreno: "Fena değil."'),
  task('TOR1_11',KORNA(5),'Toreno','Tır dediğin ses çıkarır.','Tırla 5 kez korna çal.','Kamyoncular telsizde seni konuşuyor.',d=4))
M(77,'Interdiction',
  task('AIR1_13',UCUS(25),'Toreno','Çölde asfalt arayan üzülür.','Tümseklerden uç: havada toplam 2,5 saniye kal.'),
  say('AIR1_06',IP,'Roketi helikopterin kendisine değil, gideceği yere at.'),
  destek('AIR1_10','TAMIR','Toreno','Arabanı uydudan onardım. Nasıl yaptığımı sorma.',d=3))
M(78,'Verdant Meadows',left='Yalnızca arsa satın alma görevi.')
M(79,'N.O.E.',
  say('DES6_09','Toreno','Alçaktan uç ama o kadar da alçaktan değil!'),
  task('DES6_10',HALKA(4),'Toreno','Gökyüzüne sana küçük bir parkur çizdim.','Dönüş yolunda 4 ışık halkasının içinden geç.','Toreno: "Uydudan güzel göründü."','Halkalar bulutlara karıştı.'))
M(80,'Stowaway',
  task('DES9_44',HIZ(90,6),'Toreno','Uçak kalkıyor, sen hâlâ düşünüyorsun!','Motorla toplam 6 saniye boyunca 90 km/s üstünde kal.',d=2),
  say('DES9_A9',IP,'Patlayıcıların yanında ateş etme, yumruk veya bıçak kullan.'))
M(81,'Black Project',
  say('DST8_19','The Truth','Işıkların ritmini izle, dostum.'),
  task('DST8_42',INDIR(6,120),'The Truth','Gizlilik buraya kadar. Koridorlar seni çağırıyor.','120 saniyede 6 asker indir.','Uzaylı görmedik ama uzaylılar seni gördü.',gift='A',d=4),
  task('DST8_35',HALKA(5),'The Truth','Gökyüzünde halkalar görüyorum. Sen de görüyor musun?','Havadaki 5 ışık halkasının içinden geç.','The Truth gözyaşlarını tutamadı.','Halkalar söndü, manzara kaldı.'),quiet=1)
M(82,'Green Goo',
  say('DE10_06',IP,'Sandıkları yukarıdan vur, trenin önüne düşme.'),
  task('DE10_04',HALKA(5),'The Truth','Kavanozu çalkalama. Çalkalarsan da şık çalkala.','Dönüş yolunda 5 ışık halkasının içinden geç.','Yeşil sıvı köpürdü ama sağlam.'))
M(83,'Learning to Fly',left='Uçuş sınavlarının kendi kuralları var.')
# ============================================== LAS VENTURAS ==========================================================
M(84,'Fender Ketchup',
  say('CAS1_11','Woozie','Kaputta bir misafirin varmış. Rüzgâr nasıl oradan?'),
  task('CAS1_03',TEMIZ(25),'Woozie','Adam konuştu işte, artık nazik ol.','25 saniye boyunca hiçbir yere çarpmadan sür.','Misafir teşekkür etti. Galiba.','Misafir bir de bu çıktı diyor.'))
M(85,'Explosive Situation',
  task('PD_16',DRIFT(5),'Woozie','Taş ocağı yolu mıcırlıymış. Anladın sen.','El freniyle kaydır: toplam 5 saniye drift yap.'),
  task('PD_28',UCUS(30),'Woozie','Sırtında dinamit, altında motor. Daha ne istersin?','Motorla tümseklerden uç: havada toplam 3 saniye kal.','Dinamit bile heyecanlandı.'))
M(86,"You've had your Chips",
  task('CA3_1',MAKAS(5),'Woozie','Kumarhanede şans, yolda beceri.','Hızlı giderken 5 arabanın dibinden çarpmadan geç.','Krupiye dağıtıyor: 21!'),
  task('CA3_7',INDIR(6,120),'Woozie','Makineler de mafya da dursun.','120 saniyede 6 düşman indir.',gift='A',d=3),
  task('CA3_23',KOVALA(507,111,2,50),'Woozie','Arkandan iki araba sesi geliyor. Kızgın sesler.','Mafya peşinde! 50 saniye dayan ya da arabalarını patlat.','Woozie: "Sessizlik. Güzel."','Mafya pizza molası verdi.',gift='Z',d=8))
M(87,'Fish in a Barrel',left='Yalnızca sinematik.')
M(88,'Don Peyote',
  task('CAS4_37',RAMPA(),'The Truth','Çölün ortasında bir rampa var. Kim koydu, sorma.','Yoldaki rampaya hızlan ve rampadan uç.','Akbabalar yol verdi.','Rampayı kum yuttu.'),
  task('CAS4_16',TOPLA(BEER,5),'Maccer','Çantam delinmiş! Kaynaklarımız yola dökülüyor!','Yola düşen 5 kasa içeceği topla.','Maccer şarkıya başladı. Keşke toplamasaydın.','Yılanlar bu gece eğleniyor.',d=6),
  task('CAS4_06',YARIS(586,247,2175,1679,10),NECATI,'Las Venturas siparişi bende, sen turist taşı!','Kurye Necati\'den önce kumarhaneye var.','Necati: "Rüzgâr önden esti."','Necati çantadan konfeti çıkardı.',d=8))
M(89,'Intensive Care',
  task('CAS5_00',HIZ(120,12),'Woozie','Hastaya yetişmen lazım, gaz serbest.','Toplam 12 saniye boyunca 120 km/s üstünde kal.'),
  destek('CAS5_16','KALKAN','Woozie','Mafyaya destek gelmiş. Yeleğini sıkı bağla.',d=2))
M(90,'The Meat Business',
  task('CAS6_10',TEMIZ(25),'Rosenberg','Kalbim dayanmaz! Yavaş, yavaş, YAVAŞ!','25 saniye boyunca hiçbir yere çarpmadan sür.','Rosenberg nabzını ölçtü: 180. İyileşme var.','Rosenberg dava açıyor.'),
  task(('CAS6_EG','CAS6_EE','CAS6_EH','CAS6_EF','CAS6_EJ','CAS6_EK'),INDIR(6,90),'Rosenberg','Sen önde dur, ben arkada manevi destek olurum!','90 saniyede 6 düşman indir.',gift='H',d=2),
  task('CAS6_G5',TOPLA(MEAT,4),'Rosenberg','Etler dökülüyor! Mangal var bu akşam!','Yola düşen 4 parça eti topla.','Mangalın başına Rosenberg geçti.','Köpekler bayram ediyor.'))
M(91,'Freefall',
  task('CAS9_08',KOVALA(445,112,1,45),'Rosenberg','Mafya yolunu öğrenmiş. Ben söylemedim, yemin ederim!','Mafya peşinde! 45 saniye dayan ya da arabalarını patlat.','Rosenberg: "Söylemedim dedim ya!"',gift='Z',d=8),
  say('CAS9_51',IP,'Uçağın arkasına geç ve halkaya gir. Yakıt bitmeden!'),
  task('CAS9_41',HALKA(4),'Rosenberg','Dönüşte biraz gösteriş yap, moralim bozuk.','Havaalanına dönerken 4 ışık halkasının içinden geç.'))
M(92,"Saint Mark's Bistro",
  task('CM10_2',KAFA(4,120),'Rosenberg','Liberty City\'nin en iyi restoranı. Menü: kurşun.','120 saniyede 4 düşmanı kafadan vur.','Şef mutfağı kapattı.',gift='A',d=4),
  bar('CM10_2',('l',40),'FORELLI'),
  task('CM10_19',HALKA(4),'Rosenberg','Sağ salim dön. Cenaze masrafına bakmam.','Las Venturas\'a dönerken 4 ışık halkasının içinden geç.'))
M(93,'Misappropriation',
  task('VCR1__1',KAFA(3,90),'Tenpenny','Hayalet kasabada hayalet gibi çalış.','90 saniyede 3 düşmanı kafadan vur.','Kasaba yine sessiz.',d=3),
  bar('VCR1_11',('l',80),'HEDEF'), bar('VCR1__8',('l',80),'HEDEF'),
  say('VCR1__9',IP,'Hedefi helikopterle takip et.'))
M(94,'High Noon',
  bar('VCR2__1',('l',113),'PULASKI'),
  destek('VCR2__1','TURBO',IP,'Pulaski kaçıyor! Bu iş bugün bitsin.',d=3))
M(95,'Madd Dogg',
  say('DOC2_X',IP,'Kamyoneti altına çek ve düştüğü yere göre kay.'),
  say('DOC2_06',IP,'Yavaş git: çarpma ve tümseklerden uzak dur.'),quiet=1)
M(96,'Architectural Espionage',
  say('HEI1_9','Woozie','Silahını göstermeden gez, turist gibi davran.'),
  task('HEI1_46',SAGLAM(50,35),'Woozie','Çıkış kalabalıkmış, kendini kolla!','35 saniye boyunca en fazla 50 can kaybet.',gift='H',d=2),
  task('HEI1_29',ATLAT(551,280),'Woozie','Peşinde sivil polis var. Motorunun sesinden tanıdım.','Peşindeki arabayı atlat: aranı iyice aç.','Woozie: "Motor sesi kesildi."','Mesai bitti, polis eve gitti.',d=10))
M(97,'Key to her Heart',
  task('HEI3_33',TEPE(160),'Woozie','Kumarhaneye öyle yavaş gidilmez.','Arabayla veya motorla 160 km/s hıza ulaş.'),
  say('HEI3_01',IP,'Kart krupiyede: ne çok yaklaş ne de gözden kaçır.'),quiet=1)
M(98,'Dam and Blast',
  task('HEI2_90',KONI(6),'Woozie','Havaalanı yolu konilerle doluymuş. Duyarak say.','Yoldaki 6 trafik konisini devir.','Woozie: "Altı. Tam altı."','Koniler ayakta kaldı.'),
  task('HEI2_26',HALKA(4),'Woozie','Baraj yukarıdan güzelmiş. Bana öyle dediler.','Baraja uçarken 4 ışık halkasının içinden geç.',d=20),
  say('HEI2_53',IP,'Buradan sonrası sessiz: nöbetçilere görünme.'),quiet=1)
M(99,'Cop Wheels',
  task('HEI4_06',TEKER(4),'Woozie','Polis motoruyla şov yapmak suç mu? Zaten çaldın.','Motorla ön tekeri kaldır: toplam 4 saniye tek teker git.','Trafik polisi defterini düşürdü.'),
  destek('HEI4_11','TURBO','Zero','Kamyon gidiyor! Motorun ayarını kurcaladım, bas!',d=2))
M(100,'Up, Up and Away!',
  task('HM5_1',INDIR(5,90),'Woozie','Ordu deposu. Nazik insanlar değiller.','90 saniyede 5 asker indir.',gift='A',d=12),
  say('HM5_10',IP,'Vinci yavaş indir, minibüsün tam üstünde dur.'),
  say('HM5_2','Zero','Altında kocaman bir banka minibüsü var. Binalara sürtme!'))
M(101,"Breaking the Bank at Caligula's",
  say('HM9_28','Zero','Haftalardır buna hazırlanıyoruz. Başlıyoruz!'),
  task('HM9_21',INDIR(5,90),'Woozie','Koridorlar açılsın!','90 saniyede 5 düşman indir.',gift='A',d=3),
  task('HM9_57',SAGLAM(60,45),'Woozie','Kasadan çıkana kadar sapasağlam kal.','45 saniye boyunca en fazla 60 can kaybet.','Kasa senin, sağlık senin.',gift='H',d=3),
  say('HM9_25',IP,'Çatıdan atla ve paraşütünü açmayı unutma.'))
M(102,'A Home In The Hills',
  task('MAN1_04',INDIR(6,90),'Madd Dogg','Çatımda parti var ve ben davetli değilim!','90 saniyede 6 düşman indir.',gift='A',d=2),
  task('MAN1_13',KAFA(4,120),'Madd Dogg','Villa 4 artı 1, temizlik sende.','120 saniyede 4 düşmanı kafadan vur.','Anahtar teslim.',gift='H',d=3),
  destek('MAN1_23','TURBO','Madd Dogg','Evimi alan adam kaçıyor! Bırakma peşini!',d=2))
M(103,'Vertical Bird',
  say('MAN2_23','Toreno','Gemide gürültü yapma.'),
  say('MAN2_35','Toreno','Kuyruğuna gir, kilitlen, gönder!'),
  task('MAN2_26',HALKA(5),'Toreno','Jet senin, gökyüzü senin. Göster kendini.','Çöle dönerken 5 ışık halkasının içinden geç.','Ses duvarı yıkıldı.'))
# ============================================== FİNAL ================================================================
M(104,'Home Coming',
  task('MAN3_05',KORNA(6),'Sweet','Eve dönüyorum. Bütün mahalle duysun!','Sweet ile dönerken 6 kez korna çal.','Grove Street bayram yeri.'),
  task('MAN3_22',INDIR(7,120),'Sweet','Mahalle geri alınacak!','120 saniyede 7 düşman indir.',gift='A',d=3),
  task('MAN3_31',DANS(),'Sweet','Kazandık! Dans etmeden bırakmam.','Arabadan in, düz yerde dur ve J tuşuna bas.','Sweet de ritim tuttu.',d=5))
M(105,'Cut Throat Business',
  task('MAN5_G0',TOPLA(CAM,4),'Madd Dogg','Set ekibi kameraları yola düşürmüş!','Yoldaki 4 kamerayı topla.','Klip artık dört açıdan.','Klip telefonla çekilecek.'),
  destek('MAN5_G5','TURBO','Madd Dogg','Kafiyelerim kaçıyor! Yetiş şuna!',d=3),
  bar('MAN5_G5',('l',39),'OG LOC\'UN ARACI',car=1))
M(106,'Beat Down on B Dup',
  task('GM1_1',KORNA(3),'Sweet','Glen Park\'a geldiğimizi bilsinler.','Yolda 3 kez korna çal.'),
  task('GM1_3',INDIR(8,120),'Sweet','Piknik alanı yeniden bizim!','120 saniyede 8 Ballas üyesi indir.','Semaver kuruldu.',gift='A',d=3),
  task('GM1_9',KAFA(3,75),'Sweet','Kapıdakiler içeri davet etmiyor.','75 saniyede 3 düşmanı kafadan vur.','Kapı açık.',gift='H',d=2))
M(107,'Grove 4 Life',
  task('GR2_09',INDIR(8,120),'Sweet','Idlewood uyansın!','120 saniyede 8 düşman indir.',gift='A',d=4),
  task('GR2_05',PATRON(104,22,550),'Sweet','Dikkat! Zurna Cemal\'in abisi Davul Kemal geldi.','Davul Kemal\'i yere ser.','Davul da patladı.','Kemal düğüne yetişmesi gerektiğini hatırladı.',gift='Z',d=14),
  task('GR2_10',KAFA(4,100),'Sweet','Bir mahalle daha. Bu sefer kafadan.','100 saniyede 4 düşmanı kafadan vur.',gift='H',d=4),
  destek('GR2_11','RADYO','Sweet','Bu akşam kutlama var. Müziği değiştir!'))
M(108,'Riot',
  task('R1_01',TOPLA(TV,4),'Sweet','Millet televizyonları yola bırakıp kaçmış.','Yola düşen 4 televizyonu topla.','Sahiplerine geri verilecek. Söz.','Televizyonlar yağmacıya kaldı.'))
M(109,'Los Desperados',
  destek('R2_13','BOS','Cesar','Arka sokaklar boş kardeş, oradan gel.'),
  task('R2_03',INDIR(7,120),'Cesar','Mahallemi geri alıyoruz, kardeş!','120 saniyede 7 Vagos üyesi indir.','Cesar mahalle anahtarını uzattı.',gift='A',d=3),
  task('R2_06',SAGLAM(60,40),'Cesar','Bizi kollarken kendini de unutma.','40 saniye boyunca en fazla 60 can kaybet.',gift='H',d=2))
M(110,'End Of The Line',
  say(0,'Sweet','Buraya kadar geldik. Bitirelim şu işi.',d=6),
  say('RM4_6',IP,'Tanka bin: o kapı başka türlü açılmaz.'),
  task('RM4_23',INDIR(7,150),'Sweet','Birinci kat, ikinci kat, durmak yok!','150 saniyede 7 düşman indir.',gift='A',d=3),
  task('RM4_21',KAFA(4,150),'Sweet','Yukarı çıktıkça nişancılar iyileşiyor. Sen daha iyisin.','150 saniyede 4 düşmanı kafadan vur.',gift='H',d=3),
  bar('RM4_24',('g',520),'BIG SMOKE'))
M(111,'End Of The Line',
  say('RM4_38',IP,'Her yer yanıyor! Çıkışa koş, oyalanma.',d=2),
  say('RM4_35',IP,'Yangın tüpünü al, önündeki alevi söndür.'),quiet=1)
M(112,'End Of The Line',
  say('RM4_41',IP,'Sweet merdivende asılı! Altından ayrılma.'),
  say('RM4_43',IP,'Yaklaş ve onu yakala!',d=0),
  say('RM4_49','Sweet','Tenpenny\'yi sana bırakıyorum.'))
# one reason for each mission that stays as it is; shown to the user, never in the game
