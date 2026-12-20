# Everyone who speaks is a character of the story; IP = a plain hint without a speaker's voice.
IP,NECATI='İPUCU','Kurye Necati'
# ============================================== LOS SANTOS ==========================================================
M(11,'Mahalleye Dönüş',
  say(0,IP,'Görevlerde yanındakiler senden ek işler isteyecek.','Hepsi isteğe bağlı: yapamazsan görev bozulmaz. Geçmek için K tuşuna bas.',d=6),
  task('INTRO2K',ZIPLA(3),'Sweet','Bisiklete binmeyi unutmadın, değil mi?','BMX ile 3 kez zıpla: ikinci ateş tuşunu basılı tut, sonra bırak.','Sweet: "Unutmamışsın."','Olsun, bisiklet unutulmaz derler.',d=8))
M(12,'Pizza ve Berber',
  task('HOOD2_A',TEMIZ(25),'Raydır','Arabam yeni yıkandı, bir çizik görürsem yürürsün.','25 saniye boyunca arabayı hiçbir yere çarpmadan sür.','Raydır etkilendi ama belli etmiyor.','Raydır çiziği gördü. Yandın.'),
  task('INT2_O',TOPLA(PIZZA,4),'Raydır','Adam pizzaları peşimizden fırlattı! Ziyan olmasın.','Yola saçılan 4 pizza kutusunun üzerinden geçip topla.','Akşam yemeği hazır.','Pizzalar kargalara kaldı.'))
M(13,'Boya Günü',
  task('HOOD3_A',KORNA(5),'Sweet','Mahalle seni özledi, bir selam ver.','Yolda giderken 5 kez korna çal.','Bütün mahalle pencereye çıktı.'),
  destek('HOOD3_B','RADYO','Sweet','Bu şarkıyı bir daha duyarsam arabadan inerim.'),
  task('SWE1_B',TOPLA(SPRAY,4),'Sweet','Kutular bagajdan yuvarlandı! Boyasız dönmeyelim.','Yola düşen 4 sprey kutusunu topla.','Boya tamam, duvarlar düşünsün.','Kutular yuvarlandı gitti.'))
M(14,'Mahalle Temizliği',
  task('SW1B_B',TEPE(110),'Raydır','Torbacı kaçmadan yetişemezsin, iddiaya varım.','Arabayla 110 km/s hıza ulaş.','Raydır iddiayı kaybetti.'),
  task('SW1B_F',HATER(7,5,2),'Raydır','Torbacının iki arkadaşı geliyor, hazır ol!','Torbacının iki adamını yere ser.','Raydır: "Onlar zaten ısınmaydı."','Adamlar sıkılıp gitti.',gift='H',d=6))
M(15,'Paket Servis',
  task('TWAR2_C',TOPLA(BURGER,3),'Duman','Önden biraz bir şeyler atıştırsam? Yolda üç tane gördüm.','Yoldaki 3 hamburgeri Duman için topla.','Duman: "Bu sadece başlangıçtı."','Duman aç kaldı. Bunu unutmaz.'),
  destek('SWE3_B','TURBO','Raydır','Motora küçük bir ayar çektim. Bas gaza!',d=3),
  task('TW2_Z',DRIFT(4),'Raydır','Bagaj dolu, Duman dolu. Kaydır bakalım!','El freniyle kaydır: toplam 4 saniye drift yap.','Duman kolasını döktü ama alkışladı.'))
M(16,'Şişe Sınavı',
  task('SWE2_A',MAKAS(4),'Duman','Emmi kapıyı kapatmadan yetişelim.','Hızlı giderken 4 arabanın dibinden çarpmadan geç.','Emmi kapıyı açık bırakmış zaten.'),
  task('SWE2_D',RAMPA(),'Duman','İleride bir rampa var. Ben görmedim say, bas gaza.','Yoldaki rampaya hızlan ve rampadan uç.','Duman uçtu. Tarihe geçti.','Rampayı söküp götürdüler.'))
M(17,'Camdan Cama',
  task('SWE4_01',HIZ(80,12),'Raydır','Bagaj silah, koltuk kalabalık, gaza bas!','Toplam 12 saniye boyunca 80 km/s üstünde kal.','Sweet kemerini taktı.'),
  task('SWE4_03',VAR(2075,-1831,13,25),'Sweet','Polis peşimizde! Boyacı kapanmadan yetiş.','Süre bitmeden boya dükkânına var.','Boyacı: "Yine mi sen?"','Boyacı çaya gitmiş, yine de açık bıraktı.',d=2),
  task('SWE4_14',KORNA(4),'Sweet','Dönüyoruz! Mahalle duysun.','Eve dönerken 4 kez korna çal.','Topal Mahallesi ayakta.'))
M(18,'Kız Meselesi',
  task('SW5_A2',VAR(2775,-1942,15,60),'Sweet','Etrafımı sardılar, çabuk ol!','Süre bitmeden Sweet\'in olduğu binaya var.','Sweet: "Tam zamanında."','Sweet sabırlı çıktı, hâlâ bekliyor.',d=3),
  task('SW5_J',INDIR(4,60),'Sweet','Merdivenler kalabalık, temizleyerek gel!','60 saniyede 4 düşman indir.','Merdiven pırıl pırıl.',gift='A',d=2),
  destek('SW5_I','TAMIR','Sweet','Arabayı toparladım, bizi eve götür.',d=2))
M(19,'Yere Yakın',
  task('S6_01',KORNA(4),'Sweet','Alçak araba dediğin sesiyle gelir.','Garaja giderken 4 kez korna çal.','Bütün sokak döndü baktı.'),
  task('S6_03',TEMIZ(30),'Sezar','Buluşmaya çizik arabayla gelen giremez, kardeş.','Alçak arabayı 30 saniye boyunca hiçbir yere çarpma.','Sezar kaportaya bakıp başını salladı.','Sezar çiziği parmağıyla gösterdi.'))
M(20,'Mezarlıkta Randevu',
  task('TWAR612',KAFA(2,75),'Sweet','Saygı böyle kazanılır.','75 saniyede 2 düşmanı kafadan vur.','Ballılar şapka takmaya başladı.'),
  destek('TWAR654','BOS','Sweet','Arka sokaktan git, oralar bomboş.'),
  bar('TWAR636',('l',98),'KANE'), bar('TWAR641',('l',98),'KANE'),
  task('TWAR646',ATLAT(412,102),'Sweet','Ballılar peşimize takıldı! Kaybettir şunları.','Peşindeki arabayı atlat: aranı iyice aç.','Arkadaki farlar söndü.','Takip eden benzini bitirip döndü.',d=8))
M(21,'Köpek Dalaşı',
  task('CM2_3',TOPLA(AMMO,3),'Sweet','Glen Park boş elle gezilecek yer değil.','Yol üstüne bırakılan 3 mermi kutusunu topla.','Cepler doldu.','Kutular yerinde kaldı.',gift='M'),
  task('CM2_16',PATRON(103,5,450),'Sweet','Dikkat! Ballıların sopalı reisi Zurna Cemal arkandan geliyor.','Zurna Cemal\'i yere ser.','Zurna sustu.','Cemal akort yapmaya gitti.',gift='A',d=6))
M(22,'Yangın Var',
  task('CRA1_01',VAR(2351,-1170,28,45),'Amir','Molotoflar ısınıyor, acele et.','Süre bitmeden çete evine var.','Amir saatine baktı, sustu.','Amir homurdandı ama ev hâlâ yerinde.'),
  say('CRA1_05',IP,'Kızı kurtar: yangın tüpünü al, önündeki aleve sık.'))
M(23,'Kaçak Mesai',
  task('CSH3_1',MAKAS(4),'Amir','Toplantı seni beklemez. Ben hiç beklemem.','Hızlı giderken 4 arabanın dibinden çarpmadan geç.','Trafikten alkış geldi.'),
  task('CSH3_13',INDIR(5,75),'Amir','Depodan kimse elini kolunu sallayarak çıkmasın.','75 saniyede 5 düşman indir.',gift='H',d=3),
  bar('CSH3_54',('l',101),'SİLAH TÜCCARI'),
  destek('CSH3_54','TURBO','Amir','Elinden kaçırırsan fatura sana çıkar. Gazla!',d=2))
M(24,'Albay Uyuyor',
  task('GUNS130',TEMIZ(25),'Raydır','Sessiz sür, albayın uykusu hafifmiş.','Kamyonu 25 saniye boyunca hiçbir yere çarpmadan sür.','Albay öbür tarafına döndü.','Albay bir gözünü açtı.'),
  say('GUNS134','Raydır','Şşşt! Eğilerek yürü, albay uyanmasın.'),
  task('GUNS124',TOPLA(GUNBOX,3),'Raydır','Kasadan üç sandık düştü! Geri dön demiyorum, önüne bak.','Yola düşen 3 silah sandığını topla.','Sandıklar tam, Raydır sakin.','Üç sandık şehrin hediyesi oldu.'),quiet=1)
M(25,'Tren Soygunu',
  destek('RYD3_Z','RADYO','Raydır','Trene kadar aynı şarkıyı dinleyemem, değiştir şunu.'),
  task('RYD3_M',INDIR(3,45),'Raydır','Vagonlar bizim vagonu soyuyor! İndir şunları.','45 saniyede 3 Vagon indir.','Vagonlar raydan çıktı.',d=2),
  destek('RYD3101','BOS','Raydır','Arka yolu kimse bilmez, oradan kaçalım.',d=3))
M(26,'Sam Amca\'nın Deposu',
  task('RY2_02',HIZ(90,10),'Raydır','Sam Amca erken yatar, uyanmadan girelim.','Toplam 10 saniye boyunca 90 km/s üstünde kal.'),
  task('RY2_59',INDIR(4,90),'Raydır','Nöbetçiler selam vermiyor. Kaba herifler.','90 saniyede 4 asker indir.','Sam Amca horlamaya devam etti.',gift='A'),
  destek('RY2_66','CAN','Raydır','Depodan iki yelek aldım, biri senin.',d=2))
M(27,'Şartlı Tahliye',
  task('SMK1_02',MAKAS(3),'Duman','OG Loc kapıda bekliyor, rap söylemeye başlamadan yetişelim.','Hızlı giderken 3 arabanın dibinden çarpmadan geç.','Henüz ikinci kıtadaydı, kurtardın.'),
  task('SMK1_10',TOPLA(NOTE,3),'OG Loc','Sözlerim camdan uçtu! Onlar benim hayatım!','Yola uçan 3 rap defterini topla.','Maalesef sözler kurtuldu.','Dünya bir albümden kurtuldu.'),
  task('SMK1_13',TEKER(3),'OG Loc','Ben yıldızım, sıradan gidemem! Şov yap!','Motorla ön tekeri kaldır: toplam 3 saniye tek teker git.','OG Loc\'un sesi bir oktav inceldi.'))
M(28,'Koşan Köpek',
  task('SMK2_2',TOPLA(BURGER,5),'Duman','Beyin için protein lazım. Beş tane yeter.','Yoldaki 5 hamburgeri topla.','Duman: "Dokuz olsa iyiydi."','Duman camdan bakıp iç çekti.'),
  destek('SMK2_17','AGIR','Duman','Derin bir nefes al, her şey yavaşlasın.',d=1))
M(29,'O Meşhur Tren',
  say(0,'Duman','Basit iş: trenin yanında git, gerisini ben hallederim.',d=5),
  task('SMK3_1',HIZ(85,10),'Duman','Isınma turu. Trenden hızlı olmamız lazım.','Toplam 10 saniye boyunca 85 km/s üstünde kal.'),
  task('SMK3_3',HIZ(60,18),'Duman','Trenin yanından ayrılma, gözlüğümü takıyorum.','Toplam 18 saniye boyunca 60 km/s üstünde kal, trenin yanında git.','Duman gözlüğü taktı: artık çok daha isabetli!','Duman gözlüğünü bulamadı.',gift='N',d=3),
  say('SMO3_MC','Duman','Tek yapmamız gereken o treni takip etmekti...',d=0),
  task('SMK3_22',TEKER(3),'Duman','Madem dönüyoruz, şık dönelim.','Motorla ön tekeri kaldır: toplam 3 saniye tek teker git.','Duman arkada dua ediyor.'))
M(30,'Sadece İş',
  task('DGS1_1',KONI(5),'Duman','Yol çalışması var ama ortada çalışan yok.','Yoldaki 5 trafik konisini devir.','Yol açıldı, şehir teşekkür ediyor.','Koniler yerinde, mesai sürüyor.'),
  task('SMO4_BG',INDIR(5,90),'Duman','Sadece iş demiştim, değil mi?','90 saniyede 5 düşman indir.','Mesai bitti.',gift='H',d=2))
M(31,'Plaj Partisi',
  task('MUS1_5',VAR(333,-1800,5,60),'OG Loc','Parti başlıyor, ses sistemi lazım!','Süre bitmeden plaj partisine var.','DJ tam plağı değiştiriyordu.','Parti uzun sürüyor, sorun yok.'),
  task('MUS1_19',TOPLA(HIFI,3),'OG Loc','Hoparlörler arkadan dökülüyor!','Yola düşen 3 müzik setini topla.','Komşular şikâyete hazırlanıyor.','OG Loc mikrofonsuz da bağırabiliyor.'))
M(32,'Kafiye Hırsızı',
  task('STP2_1',DRIFT(4),'OG Loc','Villaya giden yol virajlı. Boşa gitmesin.','El freniyle kaydır: toplam 4 saniye drift yap.','Asfalt ağladı.'),
  say('STP2_3',IP,'Gölgede dur, muhafızlar seni göremez.'),
  task('STP2_30',TOPLA(NOTE,4),'Çılgın Köpek','Defterim! En azından sayfalarını geri ver!','Yola uçan 4 kafiye sayfasını topla.','Kafiyeler güvende, kafa karışık.','Rüzgâr artık rap yapıyor.'),quiet=1)
M(33,'Menajer Krizi',
  task('STP3_02',VAR(806,-1620,13,60),'OG Loc','Şoför hamburgerini bitirmek üzere, koş!','Süre bitmeden hamburgerciye var.','Adam daha patatese geçmemiş.','Şoför tatlı da söylemiş, rahatsın.'),
  task('STP3_26',INDIR(2,45),'OG Loc','Şahit istemiyorum, imajım var!','45 saniyede 2 düşman indir.',d=2))
M(34,'Ev Partisi',
  task('STP4_02',INDIR(8,100),'Sweet','Davetsiz misafirler pastaya dokunamaz!','100 saniyede 8 düşman indir.','Pasta kurtuldu.',gift='A',d=3),
  task('STP4_03',KAFA(2,60),'Sweet','Köprüdekiler manzaraya dalmış, uyandır şunları.','60 saniyede 2 düşmanı kafadan vur.','Manzara açıldı.'),
  task('STP4_04',SAGLAM(40,30),'Sweet','Yeni tişörtünü deldirme!','30 saniye boyunca en fazla 40 can kaybet.','Tişört sağlam, sen sağlam.',d=2))
M(35,'Şehir Yarışı',left='Yarış zaten kendi içinde dengeli; ek hedef dikkati dağıtır.')
M(36,'Sezar\'ın Yarışı',
  task('CES1_04',KORNA(4),'Sezar','Geldiğini herkes duysun, kardeş.','Yarışa giderken 4 kez korna çal.','Rakipler çoktan gerildi.'))
M(37,'Aile Toplantısı',
  task('LAF1_3',TEMIZ(25),'Duman','Takım elbisem yeni, sarsma.','25 saniye boyunca hiçbir yere çarpmadan sür.','Duman\'ın kravatı bile kaymadı.','Duman kravatını düzeltiyor, bozuldu.'),
  task('LAF1_6',INDIR(6,90),'Sweet','Özel Tim otele kahvaltıya gelmiş!','90 saniyede 6 düşman indir.','Kahvaltı iptal.',gift='A',d=3),
  bar('LAF1_5',('l',40),'ÖZEL TİM HELİKOPTERİ',car=1))
M(38,'Yeşil Araba',
  task('LA1_31',INDIR(6,90),'Sezar','Kardeşin için. Pes etme!','90 saniyede 6 Ballı indir.','Köprünün altı sessizleşti.',gift='H',d=3),quiet=1)
# ============================================== KIRSAL ===============================================================
M(39,'Dağ Havası',
  task('BCR1_18',HIZ(70,15),'Amir','Dağ yolu uzun, ben sabırsızım.','Toplam 15 saniye boyunca 70 km/s üstünde kal.','Amir saatini cebine koydu.'),
  bar('BCR1_08',('l',284),'MUHBİR'), bar('BCR1_13',('l',284),'MUHBİR'),
  task('BCR1_17',UCUS(25),'Amir','Fotoğrafı getir. Nasıl geldiğin umurumda değil.','Tümseklerden uç: havada toplam 2,5 saniye kal.','Kartallar selam verdi.'))
M(41,'Köy Bakkalı',
  destek('CAT108','TURBO','Katalina','Daha hızlı! DAHA HIZLI!',d=2),
  task('CAT112',UCUS(20),'Katalina','Uçur şunu, yoksa ben sürerim!','Tümseklerden uç: havada toplam 2 saniye kal.','Katalina ilk kez sustu.'))
M(42,'Kasaba Bankası',
  task('CAT2_16',INDIR(4,75),'Katalina','Şerif düello istiyor galiba. Ver gitsin!','75 saniyede 4 polis indir.','Şerif yıldızını bıraktı.',gift='A',d=3),
  task('CAT2_19',SAGLAM(50,25),'Katalina','Sakın ölme! Ölürsen seni gebertirim!','25 saniye boyunca en fazla 50 can kaybet.','Katalina biraz hayal kırıklığına uğradı.',d=2))
M(43,'Tanker Kaptanı',
  task('CAT3_05',KORNA(6),'Katalina','Kamyoncu gibi sür! Bastır şu kornayı!','Tankerle giderken 6 kez korna çal.','Bütün kamyoncular karşılık verdi.'),
  say('CAT3_02',IP,'Dorseyi sert virajda düşürme, yavaş dön.'))
M(44,'At Yarışı Bürosu',
  say('CAT4_42',IP,'Patlayıcıyı bırak ve hemen uzaklaş.'),
  destek('CAT4_13','TAMIR','Katalina','Bu araba daha ölmedi! Toparladım, sür!',d=2),
  task('CAT4_13',UCUS(15),'Katalina','Saklanmadan önce bir kere uçmadan olmaz.','Tümseklerden uç: havada toplam 1,5 saniye kal.','Katalina alkışladı. Korkutucu.',d=16))
M(46,'Hasat Zamanı',
  task('TRU1_4',SAGLAM(45,40),'Hakikat','Çiftçiler pek misafirperver değil, dostum.','40 saniye boyunca en fazla 45 can kaybet.','Hiç çizik yok sayılır.',d=3),
  task('TRU1_5',TOPLA(HAY,4),'Hakikat','Tarlanın ruhu saman balyalarında, dostum.','Biçerdöverle 4 saman balyasının üzerinden geç.','Balyalar evrene karıştı.','Balyalar meditasyona devam ediyor.'))
M(47,'Barış ve Duman',
  say('TRU2_02','Hakikat','Rüzgâra dikkat, dostum: dumanın içinde uzun kalma.'),
  task('TRU2_12',TOPLA(FLOWER,5),'Hakikat','Yolda çiçekler açmış. Toplarsak minibüs mutlu olur.','San Fierro yolunda 5 çiçek demeti topla.','Minibüs mutlu. Gerçekten.','Çiçekler özgür kaldı.',d=8),
  destek('TRU2_12','RADYO','Hakikat','Evren başka bir frekansta çalıyor, dostum.',d=70),
  task('TRU2_12',YARIS(448,155,-2031,178,28),NECATI,'Pizzayı San Fierro\'ya senden önce götürürüm!','Kurye Necati\'den önce San Fierro\'daki garaja var.','Necati pizzayı sana ısmarladı.','Necati bahşişi kaptı.',d=125))
M(48,'Sürgündeki Kral',left='Yalnızca sohbet sahnesi ve yarış tanıtımı.')
# ============================================== SAN FIERRO ===========================================================
M(49,'Ekip Toplama',
  task('GAR1_22',TOPLA(CRATE,4),'Hakikat','Garaja malzeme lazım, yolda dört sandık gördüm.','Yoldaki 4 malzeme sandığını topla.','Garaj şekilleniyor.','Sandıklar kendi yoluna gitti, dostum.',d=8),
  destek('GAR1_22','BOS','Hakikat','Yollar açıldı. Evren bizi seviyor, dostum.',d=80))
M(50,'Şantiye Şefi',
  say('GAR2_05',IP,'Sarı dozerin anahtarı üstünde, kulübeleri onunla yık.'),
  task('GAR2_36',KORNA(3),'Kandil','Geri geri giderken çalar ya hani. Dııt dııt.','Beton kamyonuyla 3 kez korna çal.','İş güvenliği tamam.'))
M(51,'Vale Hizmeti',
  say('VAL_A27',IP,'Savcının arabası mavi Merit. Gelince onu sen teslim al.'),
  task('VAL_15',TEMIZ(30,20),'Amir','O araba savcının, emanet gibi sür.','30 saniye boyunca hiçbir yere çarpmadan sür.','Savcı bahşiş bile bırakırdı.','Savcı çiziği fark edecek!'),
  task('VAL_51',DRIFT(5),'Amir','İşin bitti, toz ol.','El freniyle kaydır: toplam 5 saniye drift yap.','Vale üniforması ağlıyor.'))
M(52,'Salyangoz Takibi',
  task('SCR2_02',HIZ(110,20),'Amir','Trene yetişemezsen hiç gelme.','Toplam 20 saniye boyunca 110 km/s üstünde kal.','Makinist saygı düdüğü çaldı.',d=6),
  say('SCR2_18',IP,'Fazla yaklaşma, aynadan seni görür.'),
  task('SCR2_05',INDIR(2,45),'Amir','İki hedef var, ikisi de konuşmasın.','45 saniyede iki hedefi de indir.','Salyangoz evine çekildi.',d=1))
M(53,'Bulut Çetesi',
  task('WZ1_1',TEMIZ(25),'Vuzi','Gözlerim görmüyor olabilir ama çarptığını duyarım.','25 saniye boyunca hiçbir yere çarpmadan sür.','Vuzi: "Yumuşak bir sürüş. Beğendim."','Vuzi: "Duvardı o, değil mi?"'),
  task('WZ1_B1',INDIR(5,90),'Vuzi','Sağdalar mı, soldalar mı? Sen hepsini hallet.','90 saniyede 5 düşman indir.','Vuzi gülümsüyor, tam karşıya bakarak.',gift='H',d=2),
  destek('WZ1_39','TAMIR','Vuzi','Arabayı toparlattım. Görmedim ama eminim.'))
M(54,'Sessiz Müşteri',
  task('F4_T0',TEPE(150),'Ran Fa Li','...','Arabayla veya motorla 150 km/s hıza ulaş.','Ran Fa Li başını hafifçe salladı.','Ran Fa Li hiçbir şey demedi.'),
  destek('F4_T8','TURBO','Vuzi','Arkandan motor sesleri geliyor. Ben olsam hızlanırdım.',d=3))
M(55,'Yem Araba',
  task('DRV6_19',MAKAS(5),'Vuzi','Yem dediğin dikkat çeker.','Hızlı giderken 5 arabanın dibinden çarpmadan geç.','Bütün gözler sende.'),
  say('DRV6_2',IP,'Kapıları koru: motorların yanına gelmesine izin verme.'))
M(56,'Su Altı',
  task('WZI2_1',HIZ(100,15),'Vuzi','Saçını ıslatmadan önce rüzgâr alsın.','Toplam 15 saniye boyunca 100 km/s üstünde kal.'),
  say('WZI2_5',IP,'Derin nefes al, tünel uzun. Oksijen çubuğuna bak.'),
  say('WZI2_32',IP,'Cihaz yerinde. Görünmeden geri yüz.'),quiet=1)
M(57,'Kargo Gemisi',
  task('WUZ4_05',KAFA(2,60),'Vuzi','Konteynerin nöbetçisi sert bakıyormuş. Bana öyle dediler.','60 saniyede 2 düşmanı kafadan vur.','Artık bakmıyor.',d=2),
  task('BRIDGE',SAGLAM(60,40),'Vuzi','Köprü üstü kalabalık, kendini koru.','40 saniye boyunca en fazla 60 can kaybet.','Kaptan köşkü senin.',gift='H',d=2))
M(58,'Fotoğraf Çekimi',
  task('SYN1_13',YARIS(586,247,-2110,-2420,31),NECATI,'Angel Pine\'a sipariş var. Yolu ben daha iyi bilirim.','Kurye Necati\'den önce Angel Pine\'a var.','Necati: "Motor soğuktu."','Necati yıldızı beş verdi, kendine.',d=8),
  say('SYN1_12','Sezar','Yakınlaştır kardeş, yüzleri net istiyorum.'))
M(59,'Taksi Değil Bu',
  task('SYN2_01',DRIFT(5),'Jizzi','Limuzin gibi araba, kaydırmazsan ayıp.','El freniyle kaydır: toplam 5 saniye drift yap.','Müşteri puanı: 5 yıldız.'),
  task('SYN2_19',HIZ(90,15),'Jizzi','Otele yetiş, oyalanma!','Toplam 15 saniye boyunca 90 km/s üstünde kal.',d=3),
  task('SYN2_60',RAMPA(),'Jizzi','Benim kapıma uçarak gelinir.','Yoldaki rampaya hızlan ve rampadan uç.','Jizzi kapıda alkışladı.','Rampayı park cezası diye çektiler.'))
M(60,'Yol Açan',
  task('SYN3_1',MAKAS(4),'Pirzola','Ekip uyuyor, şoför uyanık olsun.','Hızlı giderken 4 arabanın dibinden çarpmadan geç.'),
  task('SYN3_2',PATLAT(2,90),'Pirzola','Roketatar elinde, barikat önünde. Hesap basit.','90 saniyede 2 araç patlat.','Barikat artık hurdalık.',d=3),
  say('SYN3_7','Pirzola','Son barikat! Minibüsü bekletme.'))
M(61,'Buz Gibi',
  task('SYN4_20',TEPE(140),'Sezar','Jizzi\'nin kulübüne yavaş gidilmez, kardeş.','Arabayla veya motorla 140 km/s hıza ulaş.'),
  bar('SYN4_99',('l',39),'JİZZİ'),
  say('SYN4_33',IP,'Jizzi\'nin telefonunu yerden al.'))
M(62,'Son Uçuş',
  destek('SYN6_01','TURBO','Sezar','Helikopter kalkıyor kardeş, bas!',d=1),
  bar('SYN6_20',('l',149),'TORENO\'NUN HELİKOPTERİ',car=1), bar('SYN6_13',('l',149),'TORENO\'NUN HELİKOPTERİ',car=1),
  say('SYN6_13',IP,'Nişan al: pervaneye değil, gövdeye.'))
M(63,'Güm Güm',
  task('SYN7_03',TEMIZ(25,20),'Vuzi','Bagajda BOMBA var. Göremiyorum ama tıkırtısını duyuyorum.','25 saniye boyunca hiçbir yere çarpmadan sür.','Vuzi nefes aldı.','Vuzi kulaklarını kapattı.'),
  task('SYN7_52',INDIR(5,90),'Vuzi','Laboratuvar kapanıyor, son servis.','90 saniyede 5 düşman indir.',gift='A',d=2),
  task('SYN7_39',UCUS(15),'Vuzi','San Fierro yokuşları boşuna mı var?','Yokuşlardan uç: havada toplam 1,5 saniye kal.','Araba şikâyetçi, sen değilsin.'))
M(64,'İskele 69',
  task('SYN5_02',KAFA(3,90),'Sezar','Çatılar senin, kardeş.','90 saniyede 3 düşmanı kafadan vur.','Çatı tertemiz.',gift='A',d=3),
  bar('SYN5_06',('l',35),'PİRZOLA'),
  bar('SYN5_08',('l',34),'RAYDIR'), bar('SYN5_12',('l',34),'RAYDIR'),
  say('SYN5_07','Sezar','Arkadaş dediğin böyle olmaz. Peşini bırakma.'))
M(65,'Paket Peşinde',
  task('DRV3_11',KONI(5),'Pirzola','Yolun ortasına koni dizmişler. Dümdüz geç.','Yoldaki 5 trafik konisini devir.','Belediye istifa etti.','Koniler zafer kazandı.'),
  task('DRV3_10',TEKER(4),'Pirzola','Paketler tamam, şov zamanı.','Motorla ön tekeri kaldır: toplam 4 saniye tek teker git.','Paketler de sen de havada.'))
M(66,'Sinyal',
  destek('DRI2_18','TURBO','Pirzola','Telefonun şarjı bitiyor, yetişmemiz lazım!',d=4),
  task('DRI2_12',INDIR(4,60),'Pirzola','Toreno içeride, yol aç!','60 saniyede 4 düşman indir.',gift='A',d=1),
  task('DRI2_24',ATLAT(415,124),'Toreno','Havalimanından beri arkamızda bir araba var.','Peşindeki arabayı atlat: aranı iyice aç.','Toreno dikiz aynasına bakmayı bıraktı.','Takipçi sıkıldı, eve döndü.',d=12))
M(67,'İz Peşinde',
  destek('STL1_03','BOS','Sezar','Yolları açtırdım kardeş, kaçırma onu.',d=3),
  task('STL1_06',TEMIZ(30),'Sezar','Araba satılık, dikkat et.','30 saniye boyunca hiçbir yere çarpmadan sür.','Alıcı şimdiden hazır.','Fiyat düştü.'))
M(68,'Deneme Sürüşü',
  task('STE2_02',MAKAS(5),'Sezar','Bana ayak uydur, kardeş.','Hızlı giderken 5 arabanın dibinden çarpmadan geç.','Sezar dikiz aynasından göz kırptı.',d=5),
  task('STE2_05',DRIFT(6),'Sezar','Galeriden çıkan arabanın garantisi var mı?','El freniyle kaydır: toplam 6 saniye drift yap.','Garanti bitti.'))
M(69,'Vinç Ustası',
  task('ST4_43',KORNA(4),'Sezar','Limana geldiğimizi gemiler duysun.','Limana giderken 4 kez korna çal.','Bir yük gemisi cevap verdi.'),
  say('ST4_T01',IP,'Mıknatısı yavaş indir ve arabayı ortala.'),
  task('ST4_26',TEMIZ(30),'Sezar','O araba gemiyle geldi, çizikle gitmesin.','30 saniye boyunca hiçbir yere çarpmadan sür.'))
M(70,'Çivi Gibi',
  task('STE5_11',TEPE(170),'Sezar','O arabanın hakkını ver, kardeş.','Arabayla 170 km/s hıza ulaş.','Radar yeni rekoru yazdı.'),
  say('STE5_07',IP,'Arabanın önüne geç ve dikenleri yoluna bırak.'))
M(71,'Sürücü Kursu',left='Sınav parkurları saniyeye göre ayarlı.')
M(72,'Sıfır\'ın Çatısı',left='Sabit makineli tüfek bölümü; ek hedefe yer yok.')
M(73,'Oyuncak Uçak',left='Benzinli model uçak süreye karşı; ek hedef görevi bozardı.')
M(74,'Oyuncak Savaşı',left='Strateji oyunu gibi işleyen özel bölüm.')
# ============================================== ÇÖL =================================================================
M(75,'Dev Tekerlek',
  task('DES1_44',UCUS(60),'Toreno','O tekerler yere değmesin diye yapılmış.','Tümseklerden uç: havada toplam 6 saniye kal.','Çöl faresi alkışladı.',d=3))
M(76,'Tır Kapmaca',
  say('TOR1_10','Sezar','Tırın soluna yanaş ve hızını sabitle, atlıyorum!'),
  task('TOR1_06',HIZ(80,20),'Toreno','Kamyoncu gibi değil, ajan gibi sür.','Tırla toplam 20 saniye boyunca 80 km/s üstünde kal.','Toreno: "Fena değil."'),
  task('TOR1_11',KORNA(5),'Toreno','Tır dediğin ses çıkarır.','Tırla 5 kez korna çal.','Kamyoncular telsizde seni konuşuyor.',d=4))
M(77,'Kaçak Paket',
  task('AIR1_13',UCUS(25),'Toreno','Çölde asfalt arayan üzülür.','Tümseklerden uç: havada toplam 2,5 saniye kal.'),
  say('AIR1_06',IP,'Roketi helikopterin kendisine değil, gideceği yere at.'),
  destek('AIR1_10','TAMIR','Toreno','Arabanı uydudan onardım. Nasıl yaptığımı sorma.',d=3))
M(78,'Satılık Pist',left='Yalnızca arsa satın alma görevi.')
M(79,'Radar Altı',
  say('DES6_09','Toreno','Alçaktan uç ama o kadar da alçaktan değil!'),
  task('DES6_10',HALKA(4),'Toreno','Gökyüzüne sana küçük bir parkur çizdim.','Dönüş yolunda 4 ışık halkasının içinden geç.','Toreno: "Uydudan güzel göründü."','Halkalar bulutlara karıştı.'))
M(80,'Kaçak Yolcu',
  task('DES9_44',HIZ(90,6),'Toreno','Uçak kalkıyor, sen hâlâ düşünüyorsun!','Motorla toplam 6 saniye boyunca 90 km/s üstünde kal.',d=2),
  say('DES9_A9',IP,'Patlayıcıların yanında ateş etme, yumruk veya bıçak kullan.'))
M(81,'Alan 69',
  say('DST8_19','Hakikat','Işıkların ritmini izle, dostum.'),
  task('DST8_42',INDIR(6,120),'Hakikat','Gizlilik buraya kadar. Koridorlar seni çağırıyor.','120 saniyede 6 asker indir.','Uzaylı görmedik ama uzaylılar seni gördü.',gift='A',d=4),
  task('DST8_35',HALKA(5),'Hakikat','Gökyüzünde halkalar görüyorum. Sen de görüyor musun?','Havadaki 5 ışık halkasının içinden geç.','Hakikat gözyaşlarını tutamadı.','Halkalar söndü, manzara kaldı.'),quiet=1)
M(82,'Yeşil Sıvı',
  say('DE10_06',IP,'Sandıkları yukarıdan vur, trenin önüne düşme.'),
  task('DE10_04',HALKA(5),'Hakikat','Kavanozu çalkalama. Çalkalarsan da şık çalkala.','Dönüş yolunda 5 ışık halkasının içinden geç.','Yeşil sıvı köpürdü ama sağlam.'))
M(83,'Uçuş Okulu',left='Uçuş sınavlarının kendi kuralları var.')
# ============================================== LAS VENTURAS ==========================================================
M(84,'Kaput Turu',
  say('CAS1_11','Vuzi','Kaputta bir misafirin varmış. Rüzgâr nasıl oradan?'),
  task('CAS1_03',TEMIZ(25),'Vuzi','Adam konuştu işte, artık nazik ol.','25 saniye boyunca hiçbir yere çarpmadan sür.','Misafir teşekkür etti. Galiba.','Misafir bir de bu çıktı diyor.'))
M(85,'Dinamit',
  task('PD_16',DRIFT(5),'Vuzi','Taş ocağı yolu mıcırlıymış. Anladın sen.','El freniyle kaydır: toplam 5 saniye drift yap.'),
  task('PD_28',UCUS(30),'Vuzi','Sırtında dinamit, altında motor. Daha ne istersin?','Motorla tümseklerden uç: havada toplam 3 saniye kal.','Dinamit bile heyecanlandı.'))
M(86,'Sahte Fiş',
  task('CA3_1',MAKAS(5),'Vuzi','Kumarhanede şans, yolda beceri.','Hızlı giderken 5 arabanın dibinden çarpmadan geç.','Krupiye dağıtıyor: 21!'),
  task('CA3_7',INDIR(6,120),'Vuzi','Makineler de babalar da dursun.','120 saniyede 6 düşman indir.',gift='A',d=3),
  task('CA3_23',KOVALA(507,111,2,50),'Vuzi','Arkandan iki araba sesi geliyor. Kızgın sesler.','Babalar peşinde! 50 saniye dayan ya da arabalarını patlat.','Vuzi: "Sessizlik. Güzel."','Babalar pizza molası verdi.',gift='Z',d=8))
M(87,'Yoğun Bakım Sohbeti',left='Yalnızca sinematik.')
M(88,'Çöl Turistleri',
  task('CAS4_37',RAMPA(),'Hakikat','Çölün ortasında bir rampa var. Kim koydu, sorma.','Yoldaki rampaya hızlan ve rampadan uç.','Akbabalar yol verdi.','Rampayı kum yuttu.'),
  task('CAS4_16',TOPLA(BEER,5),'Makır','Çantam delinmiş! Kaynaklarımız yola dökülüyor!','Yola düşen 5 kasa içeceği topla.','Makır şarkıya başladı. Keşke toplamasaydın.','Yılanlar bu gece eğleniyor.',d=6),
  task('CAS4_06',YARIS(586,247,2175,1679,10),NECATI,'Las Venturas siparişi bende, sen turist taşı!','Kurye Necati\'den önce kumarhaneye var.','Necati: "Rüzgâr önden esti."','Necati çantadan konfeti çıkardı.',d=8))
M(89,'Yanlış Ambulans',
  task('CAS5_00',HIZ(120,12),'Vuzi','Hastaya yetişmen lazım, gaz serbest.','Toplam 12 saniye boyunca 120 km/s üstünde kal.'),
  destek('CAS5_16','KALKAN','Vuzi','Babalara destek gelmiş. Yeleğini sıkı bağla.',d=2))
M(90,'Et Pazarı',
  task('CAS6_10',TEMIZ(25),'Rosenberg','Kalbim dayanmaz! Yavaş, yavaş, YAVAŞ!','25 saniye boyunca hiçbir yere çarpmadan sür.','Rosenberg nabzını ölçtü: 180. İyileşme var.','Rosenberg dava açıyor.'),
  task(('CAS6_EG','CAS6_EE','CAS6_EH','CAS6_EF','CAS6_EJ','CAS6_EK'),INDIR(6,90),'Rosenberg','Sen önde dur, ben arkada manevi destek olurum!','90 saniyede 6 düşman indir.',gift='H',d=2),
  task('CAS6_G5',TOPLA(MEAT,4),'Rosenberg','Etler dökülüyor! Mangal var bu akşam!','Yola düşen 4 parça eti topla.','Mangalın başına Rosenberg geçti.','Köpekler bayram ediyor.'))
M(91,'Havada Karada',
  task('CAS9_08',KOVALA(445,112,1,45),'Rosenberg','Babalar yolunu öğrenmiş. Ben söylemedim, yemin ederim!','Babalar peşinde! 45 saniye dayan ya da arabalarını patlat.','Rosenberg: "Söylemedim dedim ya!"',gift='Z',d=8),
  say('CAS9_51',IP,'Uçağın arkasına geç ve halkaya gir. Yakıt bitmeden!'),
  task('CAS9_41',HALKA(4),'Rosenberg','Dönüşte biraz gösteriş yap, moralim bozuk.','Havaalanına dönerken 4 ışık halkasının içinden geç.'))
M(92,'Kanlı Restoran',
  task('CM10_2',KAFA(4,120),'Rosenberg','Liberty City\'nin en iyi restoranı. Menü: kurşun.','120 saniyede 4 düşmanı kafadan vur.','Şef mutfağı kapattı.',gift='A',d=4),
  bar('CM10_2',('l',40),'MAFYA BABASI'),
  task('CM10_19',HALKA(4),'Rosenberg','Sağ salim dön. Cenaze masrafına bakmam.','Las Venturas\'a dönerken 4 ışık halkasının içinden geç.'))
M(93,'Dosya',
  task('VCR1__1',KAFA(3,90),'Amir','Hayalet kasabada hayalet gibi çalış.','90 saniyede 3 düşmanı kafadan vur.','Kasaba yine sessiz.',d=3),
  bar('VCR1_11',('l',80),'HEDEF'), bar('VCR1__8',('l',80),'HEDEF'),
  say('VCR1__9',IP,'Hedefi helikopterle takip et.'))
M(94,'Öğle Düellosu',
  bar('VCR2__1',('l',113),'PULASKI'),
  destek('VCR2__1','TURBO',IP,'Pulaski kaçıyor! Bu iş bugün bitsin.',d=3))
M(95,'Çatıdaki Köpek',
  say('DOC2_X',IP,'Kamyoneti altına çek ve düştüğü yere göre kay.'),
  say('DOC2_06',IP,'Yavaş git: çarpma ve tümseklerden uzak dur.'),quiet=1)
M(96,'Plan Fotoğrafı',
  say('HEI1_9','Vuzi','Silahını göstermeden gez, turist gibi davran.'),
  task('HEI1_46',SAGLAM(50,35),'Vuzi','Çıkış kalabalıkmış, kendini kolla!','35 saniye boyunca en fazla 50 can kaybet.',gift='H',d=2),
  task('HEI1_29',ATLAT(551,280),'Vuzi','Peşinde sivil polis var. Motorunun sesinden tanıdım.','Peşindeki arabayı atlat: aranı iyice aç.','Vuzi: "Motor sesi kesildi."','Mesai bitti, polis eve gitti.',d=10))
M(97,'Kartın Peşinde',
  task('HEI3_33',TEPE(160),'Vuzi','Kumarhaneye öyle yavaş gidilmez.','Arabayla veya motorla 160 km/s hıza ulaş.'),
  say('HEI3_01',IP,'Kart krupiyede: ne çok yaklaş ne de gözden kaçır.'),quiet=1)
M(98,'Baraj',
  task('HEI2_90',KONI(6),'Vuzi','Havaalanı yolu konilerle doluymuş. Duyarak say.','Yoldaki 6 trafik konisini devir.','Vuzi: "Altı. Tam altı."','Koniler ayakta kaldı.'),
  task('HEI2_26',HALKA(4),'Vuzi','Baraj yukarıdan güzelmiş. Bana öyle dediler.','Baraja uçarken 4 ışık halkasının içinden geç.',d=20),
  say('HEI2_53',IP,'Buradan sonrası sessiz: nöbetçilere görünme.'),quiet=1)
M(99,'Polis Motorları',
  task('HEI4_06',TEKER(4),'Vuzi','Polis motoruyla şov yapmak suç mu? Zaten çaldın.','Motorla ön tekeri kaldır: toplam 4 saniye tek teker git.','Trafik polisi defterini düşürdü.'),
  destek('HEI4_11','TURBO','Sıfır','Kamyon gidiyor! Motorun ayarını kurcaladım, bas!',d=2))
M(100,'Uçan Vinç',
  task('HM5_1',INDIR(5,90),'Vuzi','Ordu deposu. Nazik insanlar değiller.','90 saniyede 5 asker indir.',gift='A',d=12),
  say('HM5_10',IP,'Vinci yavaş indir, minibüsün tam üstünde dur.'),
  say('HM5_2','Sıfır','Altında kocaman bir banka minibüsü var. Binalara sürtme!'))
M(101,'Büyük Soygun',
  say('HM9_28','Sıfır','Haftalardır buna hazırlanıyoruz. Başlıyoruz!'),
  task('HM9_21',INDIR(5,90),'Vuzi','Koridorlar açılsın!','90 saniyede 5 düşman indir.',gift='A',d=3),
  task('HM9_57',SAGLAM(60,45),'Vuzi','Kasadan çıkana kadar sapasağlam kal.','45 saniye boyunca en fazla 60 can kaybet.','Kasa senin, sağlık senin.',gift='H',d=3),
  say('HM9_25',IP,'Çatıdan atla ve paraşütünü açmayı unutma.'))
M(102,'Tepedeki Ev',
  task('MAN1_04',INDIR(6,90),'Çılgın Köpek','Çatımda parti var ve ben davetli değilim!','90 saniyede 6 düşman indir.',gift='A',d=2),
  task('MAN1_13',KAFA(4,120),'Çılgın Köpek','Villa 4 artı 1, temizlik sende.','120 saniyede 4 düşmanı kafadan vur.','Anahtar teslim.',gift='H',d=3),
  destek('MAN1_23','TURBO','Çılgın Köpek','Evimi alan adam kaçıyor! Bırakma peşini!',d=2))
M(103,'Dikey Kuş',
  say('MAN2_23','Toreno','Gemide gürültü yapma.'),
  say('MAN2_35','Toreno','Kuyruğuna gir, kilitlen, gönder!'),
  task('MAN2_26',HALKA(5),'Toreno','Jet senin, gökyüzü senin. Göster kendini.','Çöle dönerken 5 ışık halkasının içinden geç.','Ses duvarı yıkıldı.'))
# ============================================== FİNAL ================================================================
M(104,'Eve Dönüş',
  task('MAN3_05',KORNA(6),'Sweet','Eve dönüyorum. Bütün mahalle duysun!','Sweet ile dönerken 6 kez korna çal.','Topal Mahallesi bayram yeri.'),
  task('MAN3_22',INDIR(7,120),'Sweet','Mahalle geri alınacak!','120 saniyede 7 düşman indir.',gift='A',d=3),
  task('MAN3_31',DANS(),'Sweet','Kazandık! Dans etmeden bırakmam.','Arabadan in, düz yerde dur ve J tuşuna bas.','Sweet de ritim tuttu.',d=5))
M(105,'Klip Çekimi',
  task('MAN5_G0',TOPLA(CAM,4),'Çılgın Köpek','Set ekibi kameraları yola düşürmüş!','Yoldaki 4 kamerayı topla.','Klip artık dört açıdan.','Klip telefonla çekilecek.'),
  destek('MAN5_G5','TURBO','Çılgın Köpek','Kafiyelerim kaçıyor! Yetiş şuna!',d=3),
  bar('MAN5_G5',('l',39),'OG LOC\'UN ARACI',car=1))
M(106,'B Dup Baskını',
  task('GM1_1',KORNA(3),'Sweet','Glen Park\'a geldiğimizi bilsinler.','Yolda 3 kez korna çal.'),
  task('GM1_3',INDIR(8,120),'Sweet','Piknik alanı yeniden bizim!','120 saniyede 8 Ballı indir.','Semaver kuruldu.',gift='A',d=3),
  task('GM1_9',KAFA(3,75),'Sweet','Kapıdakiler içeri davet etmiyor.','75 saniyede 3 düşmanı kafadan vur.','Kapı açık.',gift='H',d=2))
M(107,'Mahalle Bizim',
  task('GR2_09',INDIR(8,120),'Sweet','Idlewood uyansın!','120 saniyede 8 düşman indir.',gift='A',d=4),
  task('GR2_05',PATRON(104,22,550),'Sweet','Dikkat! Zurna Cemal\'in abisi Davul Kemal geldi.','Davul Kemal\'i yere ser.','Davul da patladı.','Kemal düğüne yetişmesi gerektiğini hatırladı.',gift='Z',d=14),
  task('GR2_10',KAFA(4,100),'Sweet','Bir mahalle daha. Bu sefer kafadan.','100 saniyede 4 düşmanı kafadan vur.',gift='H',d=4),
  destek('GR2_11','RADYO','Sweet','Bu akşam kutlama var. Müziği değiştir!'))
M(108,'Ortalık Karıştı',
  task('R1_01',TOPLA(TV,4),'Sweet','Millet televizyonları yola bırakıp kaçmış.','Yola düşen 4 televizyonu topla.','Sahiplerine geri verilecek. Söz.','Televizyonlar yağmacıya kaldı.'))
M(109,'Son Mahalle',
  destek('R2_13','BOS','Sezar','Arka sokaklar boş kardeş, oradan gel.'),
  task('R2_03',INDIR(7,120),'Sezar','Mahallemi geri alıyoruz, kardeş!','120 saniyede 7 Vagon indir.','Sezar mahalle anahtarını uzattı.',gift='A',d=3),
  task('R2_06',SAGLAM(60,40),'Sezar','Bizi kollarken kendini de unutma.','40 saniye boyunca en fazla 60 can kaybet.',gift='H',d=2))
M(110,'Son Durak',
  say(0,'Sweet','Buraya kadar geldik. Bitirelim şu işi.',d=6),
  say('RM4_6',IP,'Tanka bin: o kapı başka türlü açılmaz.'),
  task('RM4_23',INDIR(7,150),'Sweet','Birinci kat, ikinci kat, durmak yok!','150 saniyede 7 düşman indir.',gift='A',d=3),
  task('RM4_21',KAFA(4,150),'Sweet','Yukarı çıktıkça nişancılar iyileşiyor. Sen daha iyisin.','150 saniyede 4 düşmanı kafadan vur.',gift='H',d=3),
  bar('RM4_24',('g',520),'BÜYÜK DUMAN'))
M(111,'Yanan Kale',
  say('RM4_38',IP,'Her yer yanıyor! Çıkışa koş, oyalanma.',d=2),
  say('RM4_35',IP,'Yangın tüpünü al, önündeki alevi söndür.'),quiet=1)
M(112,'Yolun Sonu',
  say('RM4_41',IP,'Sweet merdivende asılı! Altından ayrılma.'),
  say('RM4_43',IP,'Yaklaş ve onu yakala!',d=0),
  say('RM4_49','Sweet','Amir\'i sana bırakıyorum.'))
# one reason for each mission that stays as it is; shown to the user, never in the game
