# -*- coding: utf-8 -*-
"""What is different INSIDE the story missions. Z = a chain of new steps the mission waits for (key: the objective text it comes before),
   arac / silah = another vehicle / weapon in place of the old one, saat / hava = hour and weather the mission is played in.
   The mission's goal, places and ending stay the game's own. Not every mission has a chain: only where the story has room for it."""
IP='İPUCU'; YAGMUR,SIS=8,9
DEG={}
def D(i,*zincir,saat=None,hava=None,arac=None,silah=None): DEG[i]=dict(adim=[z for z in zincir],saat=saat,hava=hava,arac=arac or {},silah=silah or {})
def Z(key,*adim,at=None,post=0,to=None):
    """at: exact place when the player gets control only later than the objective text; post: wait after that command instead of before it; to: where the road goes"""
    return dict(key=key if isinstance(key,tuple) else (key,),adim=list(adim),at=at,post=post,to=to)
def S(typ,L,a=0,b=0,c=0,z=0.,h=0.,yer=None,t=0,dlg='',boss=''):
    who,msg,text,win,lose,gift=(list(L)+['']*6)[:6]; x=y=0.
    if isinstance(yer,tuple):
        x,y=yer[:2]
        if len(yer)==4: z,h=yer[2:]                    # a real door: exact place and the way the player looks
    elif yer: h=float(yer)
    return dict(typ=typ,who=who,msg=msg,text=text,win=win,lose=lose,gift=gift,a=a,b=b,c=c,x=float(x),y=float(y),z=float(z),h=float(h),t=t,dlg=dlg,boss=boss)
# ---- the kinds. L = who, line, task, when won, when lost, gift. yer: metres down the road, (x,y), or nothing = right here
def ARA(dlg,*L): return S('ARA',L,0,dlg=dlg)                              # find the name in the phone, then talk
def TUSLA(dlg,*L): return S('ARA',L,1,dlg=dlg)                            # dial a number that was only said once (%s)
def GELEN(dlg,*L): return S('ARA',L,2,dlg=dlg)                            # the phone rings
def SORU(dlg,*L): return S('SORU',L,dlg=dlg)
def KONUS(dlg,ped,yer,kavga,*L): return S('KONUS',L,ped,kavga,yer=yer,dlg=dlg)
def DINLE(dlg,p1,p2,sn,yer,*L): return S('DINLE',L,p1,p2,sn,yer=yer,dlg=dlg)
def FOTO(p1,p2,n,yer,*L): return S('FOTO',L,p1,p2,n,yer=yer)
def SINYAL(r,yaya,obj,yer,*L): return S('SINYAL',L,r,yaya,obj,yer=yer)
def KILIT(n,yer,*L): return S('KILIT',L,n,10,yer=yer)
def KABLO(n,yer,*L): return S('KABLO',L,n,yer=yer)
def SIFRE(n,hak,yer,*L): return S('SIFRE',L,n,hak,yer=yer)
def HAFIZA(n,yer,*L): return S('HAFIZA',L,n,yer=yer)
def NABIZ(n,yer,*L): return S('NABIZ',L,n,yer=yer)
def DENGE(sn,yer,*L): return S('DENGE',L,sn,yer=yer)
def HAT(n,yer,*L): return S('HAT',L,n,yer=yer)
def SIZ(ped,wep,n,yer,*L): return S('SIZ',L,ped,wep,n,yer=yer,z=52)
def TASI(obj,n,yer,*L): return S('TASI',L,obj,0,n,yer=yer)
def KUR(sn,obj,n,yer,*L,yakin=0): return S('KUR',L,sn,obj,n,yer=yer,z=yakin)       # yakin: the marks stand that near, around the vehicle
def YANGIN(sn,n,yer,*L): return S('KUR',L,sn,0,n,yer=yer,z=-1)                # the same, but flames stand there
def SAVUN(ped,wep,sn,yer,*L): return S('SAVUN',L,ped,wep,sn,yer=yer)
def KORU(dost,dus,wep,n,yer,*L): return S('KORU',L,dost,dus,wep*10+n,yer=yer)
def YAYA(ped,yer,*L): return S('YAYA',L,ped,yer=yer)
def SORGU(ped,wep,yer,*L): return S('SORGU',L,ped,wep,yer=yer)
TELEFONDA,DANSTA,TESLIM,COMELEN,VOLTADA=range(5)
def BUL(kim,yer,*L): return S('BUL',L,kim,yer=yer)
def GOLGE(ped,sn,yer,*L): return S('GOLGE',L,ped,0,sn,yer=yer)
def KAC(m,sn,*L): return S('KAC',L,m,sn)
def ROTA(m,hiz,n,*L): return S('ROTA',L,m,hiz,n)
def HIZB(kmh,sn,*L): return S('HIZB',L,kmh,0,sn)
def YUK(hassas,yer,*L): return S('YUK',L,0,hassas,yer=yer)
def YAKIT(sn,n,*L): return S('YAKIT',L,BIDON,sn,n)
def PARK(yer,*L): return S('PARK',L,yer=yer)
def YANYANA(car,ped,sn,*L): return S('YANYANA',L,car,ped,sn)
def KONVOY(car,drv,n,ecar,eped,*L): return S('KONVOY',L,car,drv,n,z=ecar,h=eped)
def PAKET(obj,n,*L): return S('PAKET',L,obj,0,n)
def DEVRIYE(car,ped,n,yer,*L): return S('DEVRIYE',L,car,ped,n,yer=yer)
def POLIS(n,*L): return S('POLIS',L,n)
def KSIFRE(kod,yer,*L): KODLAR.append(kod) if kod not in KODLAR else 0; return S('KSIFRE',L,KODLAR.index(kod),yer=yer)
def REIS(boss,yer,*L): return S('REIS',L,yer=yer,boss=boss)
def SELFI(*L,yer=None): return S('SELFI',L,t=120,yer=yer)
# older kinds, used only here and there
def AVLA(car,ped,*L): return S('HUNT',L,car,ped,100)
def TAKIP(car,ped,sn,*L): return S('TAIL',L,car,ped,sn)
def KOVALA(car,ped,n,sn,*L): return S('CHASE',L,car,ped,n,h=sn)
def ATLAT(car,ped,*L): return S('ESCAPE',L,car,ped,1)
def HATER(ped,wep,n,*L): return S('THUGS',L,ped,wep,n)
def TOPLA(obj,n,*L): return S('COL',L,obj,n,0,h=.8)
def RAMPA(*L): return S('RAMP',L,1633)
KODLAR=[]
KOLI,CEPHANE=2968,2969                                                      # what two hands can hold (see TUT in sahne.src.c)
BIDON,KUTU,SANDIK,CANTA,CICEK,YELEK,HIFI,DINAMIT,PIZZA=1650,1220,1271,1210,325,1242,2226,1654,1582
# ================================================================ dialogues ================================================
# name: who, first line, [(what is said, [the good answer, two bad ones], reply)], reply to a bad answer, last line
DL={}
def K(n,who,ilk,*soru,kotu='',son=''): DL[n]=dict(who=who,ilk=ilk,soru=soru,kotu=kotu,son=son); assert len(soru)<=4 and kotu,n
K('ryder_anahtar','Ryder','Şey... Evin anahtarını berberde unutmuş olabilirim.',
  ('Kapıyı kırsam mı? Komşular ne der?',['Kilidi sessizce aç','Kapıyı tekmele','Camı kır'],'Hah! Sen bu işleri unutmamışsın.'),
  ('Peki sokağı kim gözleyecek?',['Ryder nöbet tutsun','Kimse gözlemesin','Polisi çağır'],'Tamam, ben bakarım. Çabuk ol.'),kotu='Saçmalama! Bütün sokak bize bakar.',son='Kapı senin. İki dakikan var.')
K('sweet_boya','Grove üyesi','Dur bakalım. Boyayı herkese vermiyorum.',
  ('Seni kim yolladı?',['Sweet\'in adını ver','Kendi başına geldiğini söyle','Ballas\'ın adını ver'],'Sweet mi? O zaman başka.'),
  ('Bu boya hangi renk duvara gidecek?',['Mor duvarların üstüne','Yeşil duvarların üstüne','Kendi garajına'],'İşte bu! Ballas moru kapansın.'),kotu='Yanlış cevap. Bana oyun yapma.',son='Kutular arkada. Taşı, senindir.')
K('torbaci','Torbacı','Kim bu? Bu numarayı kimden aldın?',
  ('Sesini tanımadım. Kimsin?',['Adamının adını kullan','Grove\'dan aradığını söyle','Telefonu yüzüne kapat'],'Ha, bizim çocuk yollamış. Tamam.'),
  ('Ne kadar lazım, ne zaman geleceksin?',['Hemen, kapıdayım','Yarın gelirim','Polisle geleceğim'],'Gelince kapıyı aralık bulursun.'),kotu='Bu ses hiç hoşuma gitmedi...',son='Çabuk ol, bekletme beni.')
K('smoke_siparis','Cluckin\' Bell','Cluckin\' Bell, siparişinizi alayım?',
  ('Telefondaki bey "her zamankinden" diyor. O ne?',['İki numara dokuz','Bir numara üç','Yalnızca su'],'Ah, Big Smoke Bey! Tanıdım.'),
  ('Yanına bir de büyük boy dokuz mu olacak?',['Evet, büyük boy dokuz','Hayır, salata','Hiçbiri'],'Tabii ki. Her zamanki gibi.'),
  ('İçecek? Burada "büyük boy gazoz" yazıyor.',['Büyük boy gazoz','Küçük boy süt','Kahve'],'Harika. Hazır olunca kapıya koyuyoruz.'),kotu='Emin misiniz? Arkadan biri bağırıyor...',son='Beş dakikaya hazır!')
K('smoke_ezber','Big Smoke','Bekle, sipariş vereceğim: iki numara dokuz, bir de büyük boy dokuz.',
  ('Bir de altı numara ekle, bol soslu. Söyle bakalım: kaç tane dokuz var?',['Toplam üç','Toplam iki','Toplam altı'],'Matematik böyle öğrenilir işte.'),
  ('Bol soslu olan hangisiydi?',['Altı numara','Dokuz numara','Gazoz'],'Sen benim adamımsın.'),
  ('Peki bunların hepsi kimin için?',['Hepsi Big Smoke için','Herkes için ortak','Ryder için'],'Kimse beni senin kadar anlamıyor.'),kotu='Dinlemiyorsun ki! Kalbimi kırdın.',son='Şimdi bas gaza, soğumasın.')
K('tenpenny_molotof','Tenpenny','Dinle Carl. Sokağın köşesinden seni izliyorum.',
  ('Şişeleri aldın. Peki kimin adına çalışıyorsun?',['Kimse adına, soran olursa','Tenpenny\'nin adını ver','Sweet\'in adını ver'],'Güzel. Benim adım hiç geçmedi.'),
  ('Evin önünde nöbetçi varsa?',['Arkadan dolaş','Ön kapıdan gir','Eve dönüp bekle'],'Demek kafan çalışıyormuş.'),
  ('Bir şey ters giderse kimi arayacaksın?',['Kimseyi','Seni','Polis merkezini'],'Aynen öyle. Kimseyi.'),kotu='Yanlış cevap, Carl. Bir daha düşün.',son='Şişeleri sallama. Pahalıya patlar.')
K('asker','Asker','Bu saatte depo kapısında ne işin var?',
  ('Kimliğin var mı?',['Zarfı sessizce uzat','Kimliği evde unuttuğunu söyle','Üstüne yürü'],'Hmm. Bu kimlik gayet geçerli.'),
  ('İçeride kaç kişi olduğunu bilmek istiyorsun, değil mi?',['Vardiya saatini sor','Komutanı sor','Silahların yerini haykır'],'Vardiya on dakika sonra değişiyor.'),kotu='Dur! Olduğun yerde kal!',son='Ben seni görmedim, sen beni görmedin.')
K('nobet','Nöbetçi asker','',
  ('',['','',''],'Kuzey kapısı dün bozuldu, kart okumuyor.'),
  ('',['','',''],'O zaman kapıyı elle açıyoruz. Panel: önce yeşil ışık.'),
  ('',['','',''],'Komutan bilmesin. Saat ikide devriye yok.'),
  ('Duyduklarına göre hangi kapı bozuk?',['Kuzey kapısı','Güney kapısı','Depo kapısı'],'Bu bilgi işine yarayacak.'),kotu='Yanlış duymuşsun.')
K('burgershot','Burger Shot müdürü','Alo! OG Loc nerede? Mesaisi başladı!',
  ('Yine mi trafik? Dün de trafikti!',['Hapisten yeni çıktığını söyle','Rap kaydında olduğunu söyle','İşi bıraktığını söyle'],'Hapis mi? Aa... Tamam, bu geçerli.'),
  ('Peki önlüğü yanında mı?',['Önlük üstünde, ütülü','Önlük yok, pelerin var','Önlük ne?'],'İyi, en azından önlük var.'),
  ('Bugün paspas günü. Kabul ediyor mu?',['Seve seve yapar','O bir yıldız, paspas yapmaz','Paspası sen yap'],'Yarım saate burada olsun!'),kotu='Şaka mı bu? Kovuluyor haberi olsun!',son='Arka kapıdan girsin.')
K('bahcivan','Eski bahçıvan','Madd Dogg\'un bahçesine yirmi yıl baktım. Beni kovdu.',
  ('Sana niye yardım edeyim?',['Hakkını aramasına yardım öner','Onu tehdit et','Bahçeyi beğenmediğini söyle'],'Hakkım... Evet. Yirmi yıllık hakkım var.'),
  ('Villaya nereden girmeyi düşünüyorsun?',['Bahçe tarafından','Ön kapıdan','Havadan'],'Akıllıca. Bahçe kapısının kilidi eskidir.'),kotu='Git başımdan, evlat!',son='Güvenliğin numarasını yazayım. Sakin konuş.')
K('villa','Villa güvenliği','Madd Dogg malikânesi, güvenlik. Kim arıyor?',
  ('Bu saatte arayan kim?',['Pizza kuryesi olduğunu söyle','Hırsız olduğunu söyle','Sessiz kal'],'Pizza mı? Biz pizza... Dur, Ömer mi söyledi?'),
  ('Pizzayı nereye bırakacaksın?',['Ön kapıya, herkes gelsin','Çatıya','Bahçe kapısına'],'Tamam, bütün ekip ön kapıya!'),
  ('Kaç pizza var?',['Herkese yetecek kadar','Yarım dilim','Hiç yok'],'Bugün en güzel vardiya!'),kotu='Bir terslik var... Bir daha söyle?',son='Ön kapıdayız, çabuk ol!')
K('bomba','Bilinmeyen numara','Güzel araba. Altına küçük bir hediye bıraktık.',
  ('Yavaşlarsan ne olur biliyor musun?',['Hızını koruyup dinle','Hemen durup bak','Arabadan atla'],'Aferin. Durursan ikinizi de toplarlar.'),
  ('Yanındaki şişman adama söylemeli misin?',['Sakin bir sesle söyle','Bağırarak söyle','Radyonun sesini aç'],'Smoke\'un terlediğini buradan duyuyorum.'),kotu='Yanlış hareket! Bir daha düşün.',son='Ruslardan selam. Hızın düşmesin.')
K('oduncu','Oduncu','Şehirden mi geldin? Ayakkabından belli.',
  ('Bu dağda ne arıyorsun?',['Kaybolduğunu söyle, yol sor','Bir muhbir aradığını söyle','Ağaç kesmeye geldiğini söyle'],'Yol çok. Hangisini istersin?'),
  ('Tepede takım elbiseliler dolaşıyor. Onlardan mısın?',['Onlardan kaçtığını söyle','Onların şefi olduğunu söyle','Takım elbise sat'],'Ha! O zaman iyi adamsın.'),kotu='Bu dağda yalan söyleyeni ayılar yer.',son='Telsizleri çok cızırdıyor. Sesi takip et.')
K('catalina','Catalina','Bana neden öyle bakıyorsun? Konuş!',
  ('Soygunu kim planladı? İyi düşün!',['Catalina planladı','Birlikte planladınız','Kimse planlamadı'],'Doğru! Hep ben, HEP BEN!'),
  ('Sence çok mu hızlı konuşuyorum?',['Sesinin güzel olduğunu söyle','Evet de','Kulağını tıka'],'Hmm. Devam et, hoşuma gitti.'),
  ('Payını nasıl bölüşeceğiz?',['Bölüşmeyi ona bırak','Yarı yarıya de','Hepsini iste'],'Bak, öğreniyorsun işte.'),kotu='NE DEDİN SEN?!',son='Şimdi sus ve sür.')
K('whittaker','RS Haul','RS Haul, Whittaker konuşuyor. Tanker mi satıyorsun?',
  ('Faturası var mı bunun?',['Fatura yok, fiyat düşük','Fatura polis merkezinde','Tanker de yok'],'Fiyat düşük... Bu dili severim.'),
  ('İçi dolu mu boş mu?',['Ağzına kadar dolu','Yarısı yola döküldü','İçinde balık var'],'Güzel. Dolu tanker güzel tankerdir.'),
  ('Dorse sağlam gelsin. Söz mü?',['Çiziksiz teslim sözü ver','Söz veremeyeceğini söyle','Dorseyi yolda bırak'],'Anlaştık. Kapıdayım.'),kotu='Vaktimi çalma, evlat.',son='Benzin kokusunu alınca kapıyı açarım.')
K('truth_ara','The Truth','Kapat telefonu! Dinliyorlar! ...Yok, kapatma. Konuş.',
  ('Parola: rüzgâr nereden eser, dostum?',['İçimizden','Kuzeyden','Klimadan'],'Evet! Sen gerçekten sensin.'),
  ('Biçerdöver neden önemli?',['Toprağa saygı için','Satıp para kazanmak için','Yarışmak için'],'Toprak seni duydu, dostum.'),
  ('Çiftliğe nasıl gireceksin?',['Sessizce, çitin dibinden','Korna çalarak','Helikopterle'],'Bitki gibi ol. Bitkiler sessizdir.'),kotu='Bu ses titreşimi yanlış, dostum.',son='Biçerdöver susuz kalmasın. Bidonları unutma.')
K('truth_yol','The Truth','Yol uzun. Zihnini açalım, dostum.',
  ('Bir ağaç devrilse ve kimse duymasa, ses çıkar mı?',['Ağaca sor','Çıkar','Çıkmaz'],'Vay... Bunu bir yere yazmalıyım.'),
  ('Peki bu minibüsün adı neydi?',['Mothership','Karavan','Pizzacı'],'Adını bilen onu incitmez.'),
  ('Yolun sonunda bizi ne bekliyor?',['Boş bir garaj ve umut','Hiçbir şey','Büyük ikramiye'],'Umut... Bir de çok toz.'),kotu='Zihnin kapalı kalmış, dostum. Nefes al.',son='Şimdi Cesar\'ı ara, garajın yolunu o bilir.')
K('cesar_garaj','Cesar','Kardeş! Kendl burada, iyiyiz. Neredesiniz?',
  ('Yanınızda kim var, garip kokular geliyor?',['The Truth ve çiçekleri','Polis','Kimse yok'],'Ha ha! Ona penceresini açtır.'),
  ('Garaja otoyoldan mı geleceksiniz?',['Hayır, arka yoldan','Evet, sirenle','Uçarak'],'Güzel. Otoyolda çevirme var.'),
  ('Doherty\'yi biliyor musun?',['Büyük inşaatın karşısı','Plajın yanı','Köprünün altı'],'Aynen kardeş. Işığı açık bırakırız.'),kotu='Anlamadım kardeş, bir daha söyle.',son='Yolunuz açık olsun!')
K('otel','Vank Hoff Hotel','Vank Hoff Hotel, vale servisi. Buyurun?',
  ('Bugün kim için arıyorsunuz?',['Savcı beyin aracı için','Kendi bisikletin için','Hiç kimse için'],'Ah, savcı bey. Tabii efendim.'),
  ('Aracı hangi kapıdan alacağız?',['Ana kapıdan','Mutfaktan','Çatıdan'],'Ana kapı, not aldım.'),
  ('Valemiz genç. Sorun olur mu?',['Vardiya saatini sor','Sorun olur de','Onu kovdur'],'Vardiya az sonra değişiyor efendim.'),kotu='Efendim? Sanırım yanlış numara.',son='Bekliyoruz efendim.')
K('vale','Vale','',
  ('',['','',''],'Savcının arabası Merit. Geleni bana ver.'),
  ('',['','',''],'Bahşişi kim alıyorsa park yeri ona.'),
  ('',['','',''],'Arabaları yer altında soldaki boşluğa çekiyorum.'),
  ('Vale arabaları nereye park ediyor?',['Yer altı, sol boşluk','Çatı katı','Otelin önü'],'Artık park yerini biliyorsun.'),kotu='Yanlış duymuşsun.')
K('jizzy','Jizzy','Dinle, bebeğim. Kulüpte küçük bir mesele var.',
  ('Rakiplerim DJ\'imi kaçırmak istiyor. DJ\'siz kulüp ne olur?',['Sessiz bir bina','Kütüphane','Pizzacı'],'Aynen! Ve ben sessizlikten nefret ederim.'),
  ('Sana ne kadar güveneyim?',['İşi bitince ödersin de','Peşin para iste','Güvenme de'],'Tarzını sevdim. Stil sahibisin.'),kotu='Bu cevap bana hiç yakışmadı.',son='DJ kulübün yolunda. Onu sapasağlam istiyorum!')
K('pier_cesar','Cesar','Eğil kardeş. Karşıdaki çatıya bak, bizi görmesinler.',
  ('Çatıda kaç nişancı sayıyorsun?',['Önce say, sonra söyle','Hiç yok de','Çatı hangisi diye sor'],'Doğru, acele yok. Üç tane sayıyorum.'),
  ('Triad\'lar ne zaman girecek?',['Çatı temizlenince','Hemen şimdi','Yarın'],'Tamam, işareti senden bekliyoruz.'),kotu='Dur, dur! Bu bizi ele verir.',son='Sıralarını ezberle: hep aynı sırayla bakıyorlar.')
K('saglikci','Sağlık görevlisi','Bugün üçüncü yaralı bu. Ne oldu ona?',
  ('Bu yara... Kapı mı çarptı?',['Evet, çok sert bir kapı','Roketatar de','Bilmiyorum de'],'Kapılar bu şehirde hep silahlı.'),
  ('Onu hastaneye götürmem gerek.',['Kulüpte bakım öner','Hastaneyi kabul et','Onu yolda bırak'],'Peki. Ama yol boyunca sarsılmasın.'),kotu='Bu işin içinde polis var mı?!',son='Kanaması durdu. On dakikan var.')
K('toreno_kizgin','Toreno','Seni tanımıyorum. Tanımadığım adamla da aynı arabaya binmem.',
  ('T-Bone sana benden söz etti mi?',['Tek kelime etmedi','Her şeyi anlattı','Şarkı söyledi'],'İyi. Etseydi üzülürdüm.'),
  ('Arkamızda kimse var mı?',['Aynaya bakıp yanıtla','Bilmiyorum de','Selam ver'],'Bak işte, dikkatli insanlar yaşar.'),kotu='Bu cevabı sevmedim. Hiç sevmedim.',son='Güzel. Kulübe kadar konuşma yok.')
K('galeri','Otto\'s Autos','Otto\'s Autos! Rüyanızdaki araba burada!',
  ('Bugün ne bakmıştınız?',['En hızlısını sor','En ucuzunu sor','Bisiklet sor'],'En hızlısı vitrinde! Anahtarı da üstünde... ay!'),
  ('Alarm mı? Neden sordunuz?',['Sigorta için de','Çalacağım için de','Sesini merak ettim de'],'Sigorta! Tabii. Kutusu arka duvarda.'),kotu='Bir müdürümle görüşeyim...',son='Kapanışa kadar bekleriz efendim!')
K('galeri_ic','Galeri çalışanı','',
  ('',['','',''],'Patron alarmı yine açık unuttu.'),
  ('',['','',''],'Sarı kablo sahte, hep onu kesiyorlar.'),
  ('',['','',''],'Güvenlik saat başı kahveye gidiyor.'),
  ('Güvenlik ne zaman yerinde olmuyor?',['Saat başı','Öğlen','Hiçbir zaman'],'Tam zamanında geldin.'),kotu='Yanlış duymuşsun.')
K('liman_isci','Liman işçisi','Vince izinsiz binen yanar, haberin olsun.',
  ('Vinç kullanmayı bilir misin?',['Bir kere göstermesini iste','Bilmiyorum de, yürü git','Vinç ne diye sor'],'İyi soru. Önce dengeyi öğreneceksin.'),
  ('Zırhlı nakliyeyi gördün mü? Onlar da o konteyneri istiyor.',['Ne zaman geçeceğini sor','Umursamadığını söyle','Onlara haber ver'],'Birazdan. Kaptanları tam bir deli.'),kotu='Beni işimden edeceksin!',son='Anahtar sende. Yük sallanırsa bırakma.')
K('peyote','Yaşlı çölcü','Hah! Bir ziyaretçi. Yoksa serap mısın?',
  ('İki İngiliz arıyorsun, değil mi?',['Kavga ediyorlar mıydı diye sor','İngiliz tanımam de','Para teklif et'],'Kavga mı? Kaktüsle bile kavga ediyorlardı!'),
  ('Sana yardım edersem ne kazanırım?',['Bir şişe su ver','Hiçbir şey','Çölü satın al'],'Su! Çölde altın dediğin budur.'),kotu='Sen kesin serapsın.',son='Birinin telefonu hâlâ çalıyor. Sesi rüzgârla geliyor.')
K('hastane','LV Hastanesi','Las Venturas Hastanesi, danışma. Buyurun?',
  ('Hastanın yakını mısınız?',['Kuzeni olduğunu söyle','Mafyadan olduğunu söyle','Hasta sensin de'],'Kuzeni... Peki, bir bakayım.'),
  ('Johnny Sindacco az önce çıkarılmış! Ambulansla!',['Ambulansın plakasını sor','Teşekkür edip kapat','Yemek saatini sor'],'Plaka mı? Üç ambulans aynı anda çıktı!'),kotu='Bu bilgiyi veremem efendim.',son='Birinde sedye kemeri çok sıkıydı...')
K('rosenberg','Rosenberg','Öleceğiz! Hayır, ÖNCE BEN öleceğim!',
  ('Kalbim çok hızlı atıyor! Normal mi bu?',['Yavaş nefes aldır','Hastaneye götüreyim de','Daha da korkut'],'Nefes... Tamam. İçeri... Dışarı...'),
  ('Mezbahada bizi kim bekliyor?',['Halledeceğini söyle','Bir sürü mafya de','Kasap de'],'Sen hallet, ben arabada dua ederim.'),
  ('Liberty City\'de olsak ne yapardım biliyor musun?',['Anlatmasını iste','Sus de','Geri dönelim de'],'Denize bakardım. Deniz sakindir...'),kotu='BUNU SÖYLEME! Bunu neden söyledin?!',son='Biraz iyiyim. Hayır, değilim.')
K('salvatore','Salvatore Leone','Bu hat temiz mi?',
  ('Forelli\'nin yerini kim biliyor?',['Yalnızca ikimiz','Herkes','Gazeteler'],'Güzel. Öyle de kalsın.'),
  ('Uçakta seni görürlerse?',['Pilot olduğunu söyle','Gerçeği söyle','Uçaktan atla'],'Pilot... Yakışır.'),
  ('Döndüğünde ne diyeceksin?',['İş bitti, tek kelime','Bütün hikâyeyi anlat','Hiç dönme'],'Az konuşan uzun yaşar.'),kotu='Ben ikinci kez sormam. Bu sefer sordum.',son='Havaalanı kapısında korna işareti ver.')
K('woozie_kart','Woozie','Caligula\'ya gidiyorsun, sesinden anladım.',
  ('Krupiyeyi nasıl tanıyacaksın?',['Önce arkadaşlarını dinle','Rastgele birine sor','Herkese kart sor'],'Dinlemek... Benim de en iyi yaptığım şey.'),
  ('Fark edersen ne yapacaksın?',['Uzaktan izle','Koşup sarıl','Adını bağır'],'Sabır. Kumarhanenin yarısı sabırdır.'),kotu='Bunu duymamış olayım.',son='Mola yerinde iki çalışan var. Kulak ver.')
K('krupiye','Krupiye','',
  ('',['','',''],'Millie yine kartı evde unutmuş.'),
  ('',['','',''],'O kart olmadan arka kapı açılmıyor.'),
  ('',['','',''],'Arkadaşı kapının önünde volta atıyor, onu bekliyor.'),
  ('Millie\'nin arkadaşı kapıda ne yapıyormuş?',['Volta atıyor','Dans ediyor','Uyuyor'],'Artık kimi arayacağını biliyorsun.'),kotu='Yanlış duymuşsun.')
K('kendl','Kendl','Alo? Bir haber mi var? Ne olur iyi haber ver!',
  ('Sweet... Onu gerçekten bıraktılar mı?',['Yanında olduğunu söyle','Belki de','Şaka yap'],'Ah! Ağlıyorum. Mutluluktan ağlıyorum!'),
  ('Aç mıdır? Zayıflamış mı?',['Yemek hazırlamasını iste','Şişmanladı de','Bilmiyorum de'],'Hemen mutfağa giriyorum!'),
  ('Peki onu nereye götürüyorsun?',['Eve, Grove Street\'e','Kumarhaneye','Geri hapse'],'Eve... Ne güzel bir kelime.'),kotu='Benimle oyun oynama!',son='Ona sarıl, benim için.')
K('bigbear','Big Bear','Kim bu? ...Sen misin? Ayaktayım, dostum. Temizim!',
  ('Idlewood\'a mı yürüyorsunuz?',['Adam toplamasını iste','Evde kalmasını söyle','Ballas\'a haber ver de'],'On kişi toplarım. Belki on iki!'),
  ('Silahları nereden alacağız?',['Yolda bırakacağını söyle','Dükkândan alın de','Silahsız gelin de'],'Bizim çocuklar yol kenarında bekler.'),kotu='Hmm. Bunu Sweet duymasın.',son='Grove geri dönüyor!')
K('cesar_istasyon','Cesar','Kardeş! İstasyona varıyoruz ama bir sorun var.',
  ('Vagos yolu tutmuş. Bizimkiler beklesin mi?',['Beklesinler, yolu açacağım de','Tek başlarına gelsinler de','Eve dönsünler de'],'Tamam. Veteranolar seni bekliyor.'),
  ('Başlarında "Çelik" dedikleri biri var. Tanıyor musun?',['Zayıf noktasını sor','Arkadaşım de','Umursamadığını söyle'],'Zırhı kalın. Ama zırh delici mermiyle...'),kotu='Kardeş, bu kötü bir fikir.',son='Mermi kutularını çevresinde bırakıyorlar. Unutma!')
K('tenpenny_son','Tenpenny','Carl! Şehir yanıyor ve sen hâlâ ayaktasın.',
  ('Sence bu gece kim kazanacak?',['Mahalle de','Sen de','Kimse de'],'Mahalle mi? Mahalle kül olacak.'),
  ('Big Smoke seni bekliyor. Korkmuyor musun?',['Yolda olduğunu söyle','Titreyerek kapat','Pazarlık yap'],'Hah. Cesur. Aptal ama cesur.'),
  ('Yoluna küçük bir dost çıkardım. Nasıl buldun?',['Aynaya bak, gaza bas','Dur ve bekle','El salla'],'Göreceğiz bakalım.'),kotu='Hâlâ öğrenemedin, değil mi?',son='İyi eğlenceler, Carl.')
# ================================================================ bosses =====================================================
BOGA,NISAN,KOMUTAN,ZIRH,HAYALET,ARAC=range(6)
BOS={
 'zurna':('ZURNA CEMAL',103,5,420,BOGA,0,['Glen Park\'ta zurnayı ben çalarım!','Isındım daha yeni!','Bu sopa kaç Grove gördü, biliyor musun?']),
 'mor':('MOR PAŞA',104,28,460,KOMUTAN,102,['Çocuklar! Önüme geçin!','Yedekler nerede? Gelin buraya!','Kimse Paşa\'ya dokunamaz!']),
 'usta':('DEMİR USTABAŞI',260,6,620,BOGA,0,['Şantiyeme baretsiz girilmez!','Mesai uzadı, evlat!','Seni betona gömerim!']),
 'duman':('DUMAN',163,4,520,HAYALET,0,['Kulübe davetiyen yok.','Beni gördüğünü mü sandın?','Son dumanı ben üflerim.']),
 'nakliye':('ZIRHLI NAKLİYE',428,71,1500,ARAC,0,['O konteyner bizim. Yoldan çekil!','Mayınları serin!','Bu kamyon tank gibidir!']),
 'kartal':('AJAN KARTAL',286,31,640,NISAN,165,['Hedef görüldü. Bütün bölge ateş altında.','Koordinatlar tamam. Çemberi daralt!','Son atış. Kaçış yok.']),
 'kasap':('KASAP TONİ',168,8,760,BOGA,126,['Mezbahaya canlı giren çok olur...','Satırım daha körelmedi!','Bugünkü özel sensin!']),
 'davul':('DAVUL KEMAL',102,29,760,KOMUTAN,103,['Kardeşim Cemal\'in hesabını soracağım!','Davullar çalsın! Hepiniz gelin!','Bu ritim senin için!']),
 'celik':('ÇELİK',109,30,800,ZIRH,108,['Bu zırhı tren bile delemedi!','Kutulara dokunma, onlar benim!','Çelik eğilmez, kırılmaz!']),
 'tank':('KARA MANDA',528,285,2100,ARAC,0,['Memur Tenpenny selam söyledi!','Ezip geçeceğim seni!','Motor yanıyor ama ben durmam!']),
}
# ================================================================ Los Santos ==================================================
D(11,arac={412:566})
D(12,Z('INT2_O',
  ATLAT(566,102,'Ryder','Arkamızda Ballas var, onları evime götüremeyiz!','Peşindeki Ballas arabasını atlat: aranı iyice aç.','Kimse kalmadı.','Hâlâ arkamızdalar!'),
  SORU('ryder_anahtar','Ryder','Bir saniye... Cebim boş.','Ryder\'ı dinle ve 1, 2, 3 tuşlarıyla yanıt ver.'),
  KILIT(3,(2459.4,-1690.9,12.6,180),'Ryder','Ben arabadan sokağı gözlüyorum. Kapı sende!','Ryder\'ın evine git, kapıya yürü ve kilidi aç: çubuk yeşildeyken Enter.','Kapı açıldı! Arabaya dön ve Ryder\'ı evine bırak.','Kilit takıldı, baştan!'),to=(2473,-1692)))
D(13,Z('HOOD3_B',
  KONUS('sweet_boya',105,(2351,-1542),0,'Sweet','Boyamız bitiyor. Bizim çocuk saklamış, güvenini kazan.','İşaretli yerdeki Grove üyesiyle konuş ve boyayı iste.','Boyalar arka tarafta.','Çocuk seni tanımadı.'),
  TASI(KOLI,3,None,'Sweet','Kutuları arabanın yanına taşı, ben motoru sıcak tutarım.','3 boya kutusunu tek tek al ve kırmızı işarete bırak.','Boyalar tamam.','Kutular ortada kaldı!'),
  SIZ(102,0,2,(2372,-1488),'Sweet','İleride iki Ballas nöbette. Boyaları görmesinler.','Eğilerek yürü, sarı ışıkların önüne geçme ve işarete var.','Kimse görmedi. Şimdi duvarlara!','Nöbetçiler ayakta kaldı.')))
D(14,Z('SW1B_1',
  BUL(TELEFONDA,(2239,-1653),'Ryder','Torbacının adamı bu sokakta, sürekli telefonla konuşur.','Kalabalıkta telefonla konuşan adamı bul ve E\'ye bas.','İşte o!','Adam kalabalığa karıştı.'),
  SORGU(19,0,None,'Ryder','Numarayı söylemiyor. Biraz ikna et, ama öldürme!','Yumruklarınla direncini kır. Silah kullanma, sağ lazım.','Tamam tamam! Numara dört haneli...','Ölüler konuşmaz! Yeni birini bulduk.'),
  TUSLA('torbaci','Ryder','Numara 555 %s. Unutma, bir kere söylüyorum!','Telefonu aç, 555\'ten sonraki 4 rakamı çevir ve kapıyı açtır.','Kapı açık, şimdi torbacının evine.','Torbacı kuşkulandı!','A'),to=(2171,-1676)))
D(15,Z('TWAR2_C',
  YAKIT(42,4,'Sweet','Depo delinmiş, benzin akıyor! Öndeki kamyon yola bidon düşürüyor, topla!','Yakıt bitmeden yoldaki 4 benzin bidonunu topla.','Depo dolu, delik tıkalı.','Benzin bitti! Bidonlarla baştan.','Z'),
  SORU('smoke_ezber','Big Smoke','Siparişimi iyi dinle, sonra soracağım.','Big Smoke\'un siparişini aklında tut ve doğru yanıtı ver.','Sipariş ezberde.','Big Smoke küstü. Baştan!'),
  ROTA(150,17,6,'Ryder','Smoke açlıktan bayılacak, bas gaza!','Süre bitmeden 6 kırmızı noktadan sırayla geç.','Koku geliyor, az kaldı!','Smoke bayıldı bayılacak!')),arac={412:566})
D(17,Z('SWE4_01',
  TAKIP(492,107,22,'Sweet','Gözcümüz Ballas\'ın yerini biliyor, arabasını takip et.','Gözcünün arabasını 22 saniye takip et: çarpma, uzaklaşma.','Yeri öğrendik.','Gözcüyü kaybettik!'),
  FOTO(102,104,2,(1965,-1752),'Sweet','Önce kim var kim yok görelim. Uzaktan fotoğrafla.','Telefonun kamerasıyla 2 Ballas üyesinin fotoğrafını çek. Fazla yaklaşma.','Yüzler belli, kaçacak yerleri yok.','Seni fark ettiler, dağıldılar.'),
  DEVRIYE(566,102,3,(2082,-1831),'Sweet','Devriyeleri dolaşıyor. Aralarından süzül.','Işık çemberlerine girme: yavaşlayınca çemberler küçülür.','Kapıya dayandık. Pencereler açılsın!','Devriye seni tanıdı!'),to=(2075,-1831)),saat=22)
D(18,arac={405:566},hava=YAGMUR)
D(19,Z('S6_03',
  YUK(130,(1961,-1810),'Sweet','Boya daha kurumadı! Savrulma, sıçrama, çarpma.','Alçak arabayı işarete yumuşak sür: sert viraj boyayı bozar.','Boya ayna gibi.','Boya aktı! Bir kat daha sürdüler, baştan.'),
  KSIFRE('.-.',(1800,-1891),'Sweet','Meydanın girişini Aztecas tutmuş. Korna işareti beklerler.','İşaretli yerde kornayla ritmi çal: kısa, uzun, kısa.','Girişteki Aztecas yol verdi.','Yanlış işaret, seni tanımadılar.'),
  PARK((1822,-1912),'Kapıdaki Aztecas','Burada park etmek de bir gösteridir.','Dört ışığın tam ortasına düz park et ve dur. Çarpma!','Bütün sokak alkışlıyor.','Park etmeyi unutmuşsun.')))
D(20,Z('TWAR654',
  TASI(KOLI,3,None,'Sweet','Cenazeye eli boş gidilmez, çelenk kutularını yükleyelim.','3 çelenk kutusunu tek tek taşı ve kırmızı işarete bırak.','Çelenkler tamam.','Kutular yerde kaldı!'),
  YANYANA(442,17,8,'Sweet','Cenaze aracı yola çıktı. Yalnız gitmesin.','Cenaze aracının tam yanında toplam 8 saniye git. Çarpma!','Son yolculuğunda yalnız kalmadı. Mezarlık göründü.','Cenaze aracını yalnız bıraktık. Bir daha.'),
  GOLGE(103,26,(805,-1085),'Sweet','Şu adam Kane\'in gözcüsü. Arkasından yürü, seni sezmesin.','Gözcüyü yaya olarak 26 saniye izle. Dönünce kıpırdama!','Kane arka kapıdan girecekmiş. Artık biliyoruz.','Gözcü seni sezdi!')))
D(21,Z('CM2_3',
  SINYAL(110,1,0,(1368,-1279),'Tenpenny','Adamın telsizi hâlâ açık. Sinyalini bul, Carl.','Telefonun sinyal göstergesiyle gizlenen telsizi bul.','Telsiz sende: gözcü yola çıkmış!','Sinyal kesildi.'),
  AVLA(566,102,'Tenpenny','Ballas gözcüsü Glen Park\'a haber götürüyor. Yetişmesin!','Ballas gözcüsünün arabasına çarp ve onu durdur.','Gözcü durdu, Glen Park\'ın haberi yok.','Gözcü kaçıyor, tekrar yakala!'),to=(1968,-1157)),
     Z('CM2_5',
  REIS('zurna',None,'Sweet','Dikkat! Glen Park\'ın sahibi sopasıyla geliyor!','Zurna Cemal\'i yen: koşarak saldırınca yana çekil, sersemleyince vur!','Glen Park\'ın zurnası sustu.','Cemal hâlâ ayakta!','H'),to=(1968,-1157)),saat=20)
D(22,Z('CRA1_01',
  GELEN('tenpenny_molotof','TELEFON','Tenpenny arıyor. Açmazsan daha kötü olur.','Telefonu T ile aç, Enter\'la yanıtla. Yanıtlarını dikkatli seç.','Tenpenny şimdilik memnun.','Tenpenny yüzüne kapattı, tekrar arıyor.'),
  YUK(140,(2371,-1172),'Tenpenny','Bagajda molotof var. Sarsarsan ilk yanan sen olursun.','Molotofları çete evinin sokağına kadar sarsmadan götür.','Şişeler sağlam.','Bir şişe kırıldı! Baştan ve yavaş.'),
  KUR(4,BIDON,3,(2357,-1165),'Tenpenny','Ev çabuk yansın. Üç yanına benzin bırak.','3 kırmızı işarette E\'yi basılı tut ve bidonları yerleştir.','Her şey hazır, geriye ateş kaldı.','Biri geliyor, baştan!')),saat=23)
D(23,Z('CSH3_1',
  HAT(2,None,'Pulaski','Rusların telsizi şifreli. Frekanslarını yakala.','Okları kullanıp mavi dalgayı mor dalgayla üst üste getir, 2 kez.','Buluşma yerini duydun: limandaki depo.','Frekans kaydı, tekrar dene.'),
  AVLA(405,111,'Pulaski','Rus kurye kapının şifresini taşıyor. Durdur onu!','Rus kuryenin arabasına çarp ve onu durdur.','Şifre kâğıdı sende ama rakamların sırası karışık.','Kurye kaçıyor!'),
  SIFRE(3,6,(2245.98,-2197.09,12.29,45),'Pulaski','Liman kapısında tuş takımı var. Sırasını çöz.','1-6 arası 3 farklı rakam. Yeşil doğru yer, sarı yanlış yer.','Liman kapısı açıldı.','Tuş takımı kilitlendi, sıfırlanıyor.')),arac={429:415})
D(24,Z('GUNS124',
  NABIZ(12,None,'Ryder','Şşşt! Polis arabası geçiyor. Nefesini tut!','Kalp atışı çizgiye gelince Enter ya da Boşluk: sakin kal.','Geçti... Kimse duymadı.','Nefesin seni ele verdi!'),
  DEVRIYE(596,280,3,(2742,-2004),'Ryder','Albayın evinden sonra devriyeler çoğaldı. Yavaş!','Polis çemberlerine girmeden işarete var. Yavaşken çember küçülür.','Devriyeler uyuyor. Depoya geldik.','Polis kamyonu fark etti!'),
  TASI(CEPHANE,3,None,'Ryder','Depo dolu, önce yer açalım. Şu üç sandığı kenara al.','3 silah sandığını tek tek taşı ve kırmızı işarete bırak.','Yer açıldı, silahlar içeri.','Sandıklar ortada kaldı!')))
D(25,Z('RYD3101',
  PAKET(SANDIK,3,'Ryder','Bizim çocuklar yol kenarında bekliyor. Sandıkları at!','Kırmızı işaretlerin yanından geçerken E ile sandık at: 3 isabet.','Sandıklar yerini buldu.','Sandıklar yola saçıldı!'),
  KONVOY(492,105,2,467,109,'Ryder','LB\'nin arabası silah dolu ve Vagos peşinde! Koru onu.','LB\'nin arabasını koru: iki Vagos arabasını durdur.','LB kurtuldu, sana borçlu.','LB\'yi kaybettik! Yeni araba yolladı.'),
  RAMPA('Ryder','Vagos önümüzü kesecek! Üstlerinden uç!','Yoldaki rampaya hızlan ve rampadan uç.','Ryder: "Anlatsam inanmazlar."','Rampayı kaçırdın, bir tane daha var.'),to=(2451,-1661)))
D(26,Z('RY2_02',
  KONUS('asker',287,(2713,-2391),22,'Ryder','Bu asker maaşından şikâyetçi. Kibar ol, çok kibar.','Askerin yanına git ve depoyla ilgili bilgi al.','Bilgi sağlam. Vardiya az sonra değişiyor.','Asker bağırıyor!'),
  DINLE('nobet',287,287,20,(2738,-2398),'Ryder','İki nöbetçi mola vermiş. Kulak misafiri ol.','Nöbetçilere 6-11 metre arasında dur, dinle ve soruyu yanıtla.','Kuzey kapısı bizim.','Seni duydular ya da yanlış anladın.'),
  HAFIZA(6,(2701.98,-2384.44,12.64,0),'Ryder','Kapının paneli ışıkla açılıyormuş. Sırasını göster!','Yanan ışıkların sırasını ok tuşlarıyla tekrarla.','Panel çözüldü. İçeride ön kapı, sonra depo kapısı.','Panel sıfırlandı.')))
D(27,Z('SMK1_13',
  YAYA(23,(2235,-1484),'OG Loc','Hey! O çocuk demo kasetimi çaldı! KASETİM!','Kaçan hırsızı yaya olarak yakala.','Kaset kurtuldu. Maalesef.','Hırsız kaçtı ama yine burada!'),
  ARA('burgershot','OG Loc','Patronum kızgın! Benim yerime sen konuş.','Telefonu T ile aç, rehberde Burger Shot müdürünü bul ve ara.','OG Loc işinden olmadı.','Müdür telefonu kapattı. Tekrar ara.'),
  SELFI('OG Loc','İşte iş yerim! Büyük an bu, bir selfie çek!','Burger Shot\'ın önünde telefonu T ile aç ve bir selfie çek.','Bu kare tarihe geçti.','Poz bozuldu!',yer=(811.5,-1649.6)),to=(783,-1630)))
D(28,Z(('SMK2_2','SMK2_15'),
  TUSLA('smoke_siparis','Big Smoke','Önce yemek! Cluckin\' Bell: 555 %s. Çabuk ara.','Telefonu aç, 4 rakamı çevir ve Big Smoke\'un siparişini ver.','Sipariş hazırlanıyor.','Sipariş yanlış. Smoke ağlamak üzere.'),
  PARK((2404,-1891),'Big Smoke','Willowfield\'daki dükkâna çek. Kapıya tam yanaş!','Cluckin\' Bell\'in önündeki dört ışığın ortasına düz park et.','Paketler bagajda.','Paketçi sana kızdı, tekrar yanaş.'),
  YUK(220,(2444,-1978),'Big Smoke','Gazozlar açık! Bir damla dökülürse inerim.','Buluşma yerine kadar gazozları dökmeden, yumuşak sür.','Bir damla bile dökülmedi. Buluşma yeri burası.','Gazoz koltukta! Yenisini aldık, baştan.')),arac={405:467})
D(29,Z('SMK3_1',
  ROTA(170,20,7,'Big Smoke','Tren bizi beklemez! Kestirmeyi göstereyim.','Süre bitmeden 7 kırmızı noktadan sırayla geç.','Tam vaktinde.','Bu hızla treni kaçırırız! Baştan.'),
  SIZ(108,22,3,(1790,-1890),'Big Smoke','İstasyonun çevresinde Vagos gözcüleri var. Sessiz ol.','Gözcülerin sarı ışığına girmeden işarete var. Eğilmek yardım eder.','Gözcüler bir şey görmedi.','Gözcüler seni bekliyor.'),
  FOTO(109,173,2,(1770,-1908),'Big Smoke','Vagos ile Rifa bir arada! Bunun kanıtı lazım.','Telefonun kamerasıyla ikisinin de fotoğrafını çek. Fazla yaklaşma.','Kanıt cebimizde, şimdi istasyona.','Seni görüp ayrıldılar.','A')))
D(30,Z('DGS1_1',
  GELEN('bomba','TELEFON','Bilinmeyen numara arıyor...','Telefonu T ile aç, Enter\'la yanıtla.','Altında bomba var. Sakın yavaşlama!','Adam gülerek kapattı, tekrar arıyor.'),
  HIZB(65,35,'Big Smoke','Ne demek BOMBA? Bas! BAS GAZA!','65 km/s hızın altına düşmeden toplam 35 saniye sür.','Zamanlayıcı durdu, şimdi kabloya bakabiliriz.','Bomba ısındı! Soğumasını bekle, tekrar hızlan.'),
  KABLO(5,None,'Big Smoke','Ben bakmıyorum. Ben kesinlikle bakmıyorum!','İpuçlarını oku ve kabloları rakam tuşlarıyla doğru sırada kes.','Bomba sustu. Big Smoke yeniden nefes alıyor.','Yanlış kablo! Süre yeniden başladı.')),arac={560:445})
D(31,Z('MUS1_19',
  ATLAT(439,18,'OG Loc','Partinin sahibi minibüsünün peşine düştü!','Peşindeki arabayı atlat: aranı iyice aç.','Parti bitti, müzik bizde.','Hâlâ arkamızda!'),
  TOPLA(HIFI,3,'OG Loc','Kapak açık kaldı! Hoparlörlerim yolda!','Yola düşen 3 hoparlörü topla.','Hoparlörler geri geldi.','Hoparlörler ezildi, yedekleri var!'),
  HAT(3,None,'OG Loc','Ses sistemi cızırdıyor. Yıldızın sesi böyle çıkamaz!','Okları kullanıp mavi dalgayı mor dalgayla üst üste getir, 3 kez.','Ses kristal gibi. Şarkı aynı.','Cızırtı daha da arttı.')))
D(32,Z('STP2_1',
  KONUS('bahcivan',14,(1249,-740),0,'OG Loc','Villanın eski bahçıvanı her kapıyı bilir.','Bahçıvanla konuş ve villanın giriş yolunu öğren.','Güvenliğin numarası sende.','Bahçıvan sırtını döndü.'),
  TUSLA('villa','Eski bahçıvan','Güvenlik kulübesi: 555 %s. Onları ön kapıya çek.','Telefonu aç, 4 rakamı çevir ve güvenliği oyala.','Bütün güvenlik ön kapıda pizza bekliyor.','Güvenlik kuşkulandı, numara değişti.'),
  KILIT(4,(1298.4,-799.1,83.14,0),'OG Loc','Villanın kapısı bu, yo! Kilidi eski ama inatçı.','Villanın kapısına yürü ve kilidi aç: çubuk yeşildeyken Enter.','Yol açık, defteri al ve çık.','Kilit başa sardı.')),saat=23)
D(33,hava=YAGMUR)
D(34,Z('STP4_04',
  KUR(3,1238,3,None,'Sweet','Kısa bir ara verdiler. Sokağın ağzını kapatalım!','3 kırmızı işarette E\'yi basılı tut ve barikat kur.','Barikat tamam, şimdi yerini al.','Barikat devrildi!'),
  SAVUN(103,28,45,None,'Sweet','İkinci dalga geliyor. Çemberi bırakma!','Işık çemberinin içinde kal ve 45 saniye dayan.','Dalga kırıldı. Ama arkadan biri daha geliyor...','Çember düştü! Toparlan, yine geliyorlar.','H'),
  REIS('mor',None,'Sweet','Bu Mor Paşa! Adamlarının arkasına saklanır.','Mor Paşa\'yı yen: önce korumalarını indir, sonra ona vur.','Grove Street bu gece bizim!','Paşa hâlâ emir veriyor!'),at=13403))
D(36,saat=21)
D(38,hava=YAGMUR)
# ================================================================ countryside ================================================
D(39,Z('BCR1_18',
  KONUS('oduncu',161,(-2399,-2094),2,'Tenpenny','Dağda bir oduncu var, her şeyi görür. Sor.','Oduncuyla konuş ve muhbirin kulübesini öğren.','Ajanların telsizini takip etmen gerek.','Oduncu baltasına sarıldı!'),
  SINYAL(170,0,0,(-2625,-2010),'Tenpenny','FBI telsizi cızırdıyor. Sinyale yaklaş.','Telefonun sinyal göstergesiyle telsizin yerini bul.','Telsiz araçtan geliyormuş: yolda devriyeler var.','Sinyal kayboldu.'),
  DEVRIYE(490,286,3,(-2773,-1782),'Tenpenny','Siste farları göremezsin. Çemberlere dikkat et.','Ajan araçlarının çemberine girmeden işarete var.','Dağın arkasındasın, kulübe tepede.','Ajanlar seni fark etti!')),hava=SIS)
D(41,Z('CAT112',
  POLIS(3,'Catalina','Polis! Güzel, canım sıkılmıştı.','3 yıldızın hepsinden kurtul: gözden kaybol ya da Pay \'n\' Spray\'e gir.','Sirenler sustu.','Polis hâlâ peşinde!'),
  SORU('catalina','Catalina','Sana bir şey soracağım. YANLIŞ YANITLAMA!','Catalina\'ya sinirlenmeyeceği yanıtları ver.','Catalina gülümsedi. Bu daha korkutucu.','Catalina küplere bindi. Baştan!'),
  RAMPA('Catalina','Fren mi? Fren korkaklar için! UÇ!','Yoldaki rampaya hızlan ve rampadan uç.','Catalina: "BİR DAHA!"','Rampayı kaçırdın. Catalina kaçırmaz!'),to=(867,-30)))
D(42,hava=16)
D(43,Z('CAT3_05',
  YUK(85,(421,-589),'Catalina','Tanker ağzına kadar dolu. Sallarsan hepimiz uçarız!','Tankeri işarete kadar sert dönmeden, çarpmadan götür.','Yakıt sakin.','Yakıt çalkalandı! Durulsun, baştan.'),
  KUR(4,0,3,None,'Catalina','Frenden duman çıkıyor! İn ve onar!','Tankerin yanındaki 3 kırmızı işarette E\'yi basılı tut ve frenleri onar.','Frenler tuttu.','Fren yine kaçırdı!',yakin=7),
  ARA('whittaker','Catalina','Alıcıyı ara, malı bekletmesin. Sen konuş, ben bağırırım.','Telefonu T ile aç, rehberde RS Haul\'u bul ve pazarlık et.','Alıcı kapıda bekliyor.','Alıcı kapattı. Catalina çok kızgın, tekrar ara.')))
D(44,saat=22)
D(46,Z('TRU1_1',
  ARA('truth_ara','İPUCU','The Truth çiftliğin sırrını yalnızca telefonda anlatır.','Telefonu T ile aç, rehberde The Truth\'u bul ve bilmecelerini yanıtla.','Çitin dibinden, sessizce.','Evren hattı kesti. Tekrar ara.'),
  SIZ(161,25,3,(-1030,-1390),'The Truth','Bitki gibi ol, dostum. Bitkileri kimse fark etmez.','Çiftçilerin sarı ışığına girmeden işarete var. Eğil ve bekle.','Rüzgâr gibi geçtin.','Çiftçiler tüfeklerine sarıldı.'),
  TASI(BIDON,3,None,'The Truth','Biçerdöver susuz kalmış. Bidonları bir araya getir.','3 bidonu tek tek taşı ve kırmızı işarete bırak.','Biçerdöver doydu, seni bekliyor.','Bidonlar devrildi!'),to=(-1047,-1347)))
D(47,Z('TRU2_12',
  YAKIT(46,4,'The Truth','Mothership susadı, dostum. Yola bidon bıraktım. Galiba.','Yakıt bitmeden yoldaki 4 bidonu topla.','Mothership yeniden mutlu.','Mothership küstü. Tekrar denerse affeder.','Z'),
  SORU('truth_yol','The Truth','Motor soğurken zihnimiz ısınsın.','The Truth\'un sorularını onun gibi düşünerek yanıtla.','Zihnin açıldı.','Titreşim uymadı, baştan.'),
  TUSLA('cesar_garaj','The Truth','Cesar\'ın numarası 555 %s. Kuşlar söyledi.','Telefonu aç, 4 rakamı çevir ve Cesar\'dan yolu öğren.','Arka yoldan San Fierro\'ya!','Hat düştü. Kuşlar numarayı bir daha söyledi.')))
# ================================================================ San Fierro =================================================
D(50,Z('GAR2_05',
  KUR(3,0,3,None,IP,'Şantiyenin elektriği kesilmeden kepçeler durmaz.','3 kırmızı işaretteki elektrik kutularını E\'yi basılı tutarak kapat.','Işıklar söndü. Birileri bağırıyor!','Elektrik geri geldi!'),
  HATER(260,5,3,IP,'İşçiler karanlıkta seni gördü!','Karşına çıkan 3 işçiyi yere ser.','Yol açıldı... Yer titriyor?','İşçiler hâlâ ayakta!'),
  REIS('usta',None,IP,'Ustabaşı küreğini kaptı, geliyor!','Demir Ustabaşı\'nı yen: koşunca yana çekil, sersemleyince vur!','Şantiye sahipsiz kaldı, sıra kulübelerde.','Ustabaşı mesaiye devam ediyor!','H')))
D(51,Z('VAL_5',
  TUSLA('otel',IP,'Otelin vale hattı 555 %s. Savcının adamıymış gibi konuş.','Telefonu aç, 4 rakamı çevir ve otelden bilgi al.','Vale vardiyası az sonra değişiyor.','Resepsiyon kuşkulandı. Hat değişti.'),
  DINLE('vale',189,189,20,(-1763,946),IP,'İki vale molada. Park yerini konuşuyorlar.','Valelere 6-11 metre uzakta dur, dinle ve soruyu yanıtla.','Artık arabaların yerini biliyorsun.','Valeler sustu ya da yanlış anladın.'),
  PARK((-1774,935),IP,'Vale gibi park edemezsen kimse inanmaz. Bir prova yap.','Dört ışığın ortasına düz park et ve dur. Çizik yok!','Tam bir vale. Şimdi gerçeğini yap.','Böyle valeyi işe almazlar.'),to=(-1748,909)))
D(52,hava=SIS)
D(53,Z('WZ1_1',
  KONVOY(445,118,2,405,122,'Woozie','Büyüğümüzün arabası önden gidiyor. Motor sesleri çoğaldı...','Triad arabasını koru: saldıran iki Da Nang arabasını durdur.','Yalnızca bir motor sesi kaldı. Güzel.','Büyüğümüzü kaybettik! Yeni bir araba yola çıktı.'),
  KSIFRE('-..-',(-2200,650),'Woozie','Sokağın başındaki kapıcı işaret bekler. Kulağım sende.','İşaretli yerde kornayla ritmi çal: uzun, kısa, kısa, uzun.','Kapıcı eğildi. Duydum.','Ritim bozuk. Kapıcı duymazdan geldi.'),
  BUL(COMELEN,(-2204,644),'Woozie','Haberci hep çömelir. Ben bile fark etmiştim.','Çömelerek bekleyen haberciyi bul ve E\'ye bas.','Haberci: "Ara sokağa dikkat."','Haberci kayboldu.')),arac={405:560})
D(54,Z('F4_T0',
  AVLA(475,122,'Woozie','Da Nang gözcüsü otoparkı bildirmeye gidiyor. Sustur onu.','Da Nang gözcüsünün arabasına çarp ve onu durdur.','Gözcü durdu.','Gözcü hâlâ yolda!'),
  SINYAL(150,0,0,None,'Woozie','Gözcü kaçarken vericiyi yola atmış. Sinyali bul.','Telefonun sinyal göstergesiyle vericinin yerini bul.','Verici sende. Alarm da bununla açılıyormuş.','Sinyal zayıfladı.'),
  HAFIZA(7,(-1427.49,-286.99,5.0,206.3),'Woozie','Otoparkın girişinde alarm paneli var. Işıkları sırayla yanarmış.','Otoparktaki panele git ve ışıkların sırasını ok tuşlarıyla tekrarla.','Alarm kapalı, araba içeride seni bekliyor.','Alarm yeniden kuruldu.'),to=(-1409,-303)))
D(56,Z('WZI2_1',
  HAT(3,None,'Woozie','Dinleme cihazını ayarla. Doğru sesi ben söylerim.','Okları kullanıp mavi dalgayı mor dalgayla üst üste getir, 3 kez.','Kristal gibi. Artık fısıltıyı bile duyar.','Cızırtı. Bir daha.'),
  YUK(140,(-1700,1300),'Woozie','Cihaz bir kelebek kadar hassas. Sarsma.','Cihazı limana kadar sert dönmeden, çarpmadan götür.','Cihaz sağlam.','Cihaz bozuldu. Yedeğini ayarladım.'),
  NABIZ(16,None,'Woozie','Uzun süre suyun altında kalacaksın. Nefesini hazırla.','Kalp atışı çizgiye gelince Enter ya da Boşluk: 16 atış.','Kalbin sakin, ciğerlerin dolu.','Nefesin kesildi, baştan.')))
D(57,saat=1)
D(59,Z('SYN2_60',
  GELEN('jizzy','TELEFON','Jizzy arıyor, kulüpte bir sorun var.','Telefonu T ile aç, Enter\'la yanıtla.','DJ kulübün yolunda saldırıya uğramış.','Jizzy alındı. Tekrar arıyor.'),
  KORU(28,249,5,5,(-2590,1330),'Jizzy','DJ\'im orada! Ona dokunan kulübüme dokunmuş sayılır!','DJ\'i koru: saldıran 5 kişiyi durdur.','DJ kurtuldu, kulübe kendi gidiyor.','DJ dayak yedi. Kulüp yenisini yolladı.'),
  ATLAT(575,249,'Jizzy','Şimdi de senin peşindeler! Onları kapıma getirme!','Peşindeki arabayı atlat: aranı iyice aç.','Peşin temiz, kulübe gel.','Hâlâ peşindeler!'),to=(-2623,1410)))
D(60,arac={492:405})
D(61,Z('SYN4_12',
  HATER(163,3,2,IP,'Kapıdaki korumalar seni tanıdı!','2 korumayı yere ser.','Kapı temiz. Ama bir duman yükseliyor...','Korumalar ayakta!'),
  REIS('duman',None,IP,'Jizzy\'nin görünmeyen adamı bu. Arkanı kolla!','Duman\'ı yen: kaybolunca arkana dön, belirince hemen vur!','Duman dağıldı.','Duman yeniden toplandı!','H'),
  KILIT(4,(-2661.7,1425.5,22.9,195),IP,'Çatıdaki kapı kilitli.','Kulübün çatısına çık ve kapının kilidini aç: çubuk yeşildeyken Enter.','Kapı açıldı, çatıdan girebilirsin.','Kilit başa sardı.'),at=3356))
D(62,hava=YAGMUR)
D(63,Z('SYN7_01',
  SIFRE(4,7,(-2155.95,645.35,51.37,90),'Woozie','Ateşleyici benim dükkânda. Kapısı dört haneli, sayıları göremem.','Woozie\'nin kapısında 1-6 arası 4 farklı rakam gir. Yeşil doğru yer, sarı yanlış yer.','Kapı açıldı, ateşleyici sende.','Kapı kilitlendi, sıfırlanıyor.'),
  YUK(150,(-1695.5,1032.1),'Woozie','Ateşleyici elinde. Tıkırtıyı duyuyorum, hızlanmasın.','Ateşleyiciyi bomba dükkânına kadar sarsmadan götür.','Tıkırtı sakin.','Tıkırtı hızlandı! Durulsun, baştan.'),
  KABLO(5,None,'Woozie','Son bir bağlantı kaldı. Renkleri sana bırakıyorum.','İpuçlarını oku ve kabloları rakam tuşlarıyla doğru sırada kes.','Ateşleyici hazır, araba dükkânda.','Yanlış kablo! Sistem kendini sıfırladı.'),to=(-1688,1035)))
D(64,Z('SYN5_02',
  SORU('pier_cesar','Cesar','Dur kardeş, ateş etmeden önce konuşalım.','Cesar\'ı dinle ve 1, 2, 3 tuşlarıyla yanıt ver.','Üç nişancı var. Sıralarını ezberlemen gerek.','Cesar başını salladı. Baştan anlat.'),
  HAFIZA(7,None,'Cesar','Hep aynı sırayla bakıyorlar kardeş. Ezberle!','Nişancıların bakış sırasını ok tuşlarıyla tekrarla.','Artık ne zaman bakmadıklarını biliyorsun.','Sırayı kaçırdın.'),
  NABIZ(18,None,'Cesar','Elin titremesin kardeş. Nefesini ayarla.','Kalp atışı çizgiye gelince Enter ya da Boşluk: 18 atış.','Elin taş gibi. Çatıyı temizle!','Elin titredi, baştan.')),silah={32:28})
D(65,arac={521:581})
D(66,Z('DRI2_25',
  KONUS('saglikci',276,(-2606.6,602.5),0,'Toreno','T-Bone iyi görünmüyor. Hastanenin önünde bekle, bir tanıdığım var.','Hastanenin önündeki sağlık görevlisiyle konuş, polisi karıştırmasın.','Pansuman tamam. On dakikan var.','Sağlıkçı korktu.'),
  ROTA(150,20,5,'T-Bone','Hızlı git... ama ölmeyeyim!','Süre bitmeden 5 kırmızı noktadan sırayla geç.','T-Bone hâlâ küfrediyor, demek ki iyi.','T-Bone bayıldı! Uyandı, baştan.'),
  SORU('toreno_kizgin','Toreno','Bir dakika. Sen kimsin?','Toreno\'yu dinle ve 1, 2, 3 tuşlarıyla yanıt ver.','Toreno ikna oldu. Kulübe!','Toreno sana güvenmedi. Baştan!'),to=(-2623,1410)))
D(67,Z('STL1_06',
  POLIS(2,'Cesar','Arabanın sahibi polise haber vermiş kardeş!','2 yıldızdan kurtul: gözden kaybol ya da Pay \'n\' Spray\'e gir.','Sirenler uzaklaştı.','Polis hâlâ peşinde!'),
  HAT(2,None,'Cesar','Torpidoda takip cihazı var. Sinyalini boz!','Okları kullanıp mavi dalgayı mor dalgayla üst üste getir, 2 kez.','Cihaz artık Meksika\'yı gösteriyor.','Cihaz yine bağlandı.'),
  PARK((-2004,240),'Cesar','Garaja yakınız. Dar yere sığacak mı, bir bak.','Dört ışığın ortasına düz park et ve dur. Çizik yok!','Sığıyor. Garaja gel kardeş.','Dikkat kardeş, kapıyı çizdin!'),to=(-2031,178)))
D(68,Z('STE2_01',
  TUSLA('galeri','Cesar','Galeriyi ara: 555 %s. Müşteri gibi konuş kardeş.','Telefonu aç, 4 rakamı çevir ve alarmın yerini öğren.','Alarm kutusu arka duvarda.','Satıcı kuşkulandı. Öbür hattı ara.'),
  DINLE('galeri_ic',147,17,20,(-1632,1192),'Cesar','Çalışanlar molada kardeş. Bir şey kaçırma.','Çalışanlara 6-11 metre uzakta dur, dinle ve soruyu yanıtla.','Güvenlik kahvede, alarm sahipsiz.','Seni fark ettiler ya da yanlış anladın.'),
  KABLO(4,(-1648.21,1214.29,6.19,135),'Cesar','Alarm kutusu arka duvarda. Yanlış keseni bütün şehir duyar.','İpuçlarını oku ve kabloları rakam tuşlarıyla doğru sırada kes.','Alarm sustu, arabalar bizi bekliyor.','Alarm öttü! Kapandı, tekrar dene.'),to=(-1632,1207)))
D(69,Z('ST4_43',
  KONUS('liman_isci',153,(-1628,68),5,'Cesar','Vincin anahtarı bu adamda kardeş.','Liman işçisiyle konuş ve vincin anahtarını al.','Anahtar tamam. Ama zırhlı bir araç yaklaşıyormuş.','İşçi levyeye sarıldı!'),
  DENGE(20,None,'Cesar','Vinç dediğin denge işidir. Bir prova yap.','A / D ile iğneyi yeşil bölgede toplam 20 saniye tut.','Ellerin vinç gibi.','Yük düştü! Baştan.'),
  REIS('nakliye',(-1739,28),'Cesar','Zırhlı nakliye liman yolunda! O konteyneri alırlarsa biteriz!','Zırhlı Nakliye\'yi durdur: mayınlardan kaç, motoru kızınca çarp!','Yol temiz, şimdi vince.','Nakliye hâlâ yolda!','Z')))
# ================================================================ desert =======================================================
D(75,saat=18)
D(77,Z('AIR1_13',
  AVLA(490,286,'Toreno','Bir ajan o tepeyi bildirmeye gidiyor. Durdur.','Ajanın arabasına çarp ve onu durdur.','Ajan sustu.','Ajan hâlâ yolda!'),
  FOTO(286,166,2,(-455,2244),'Toreno','Kampta kim var bilmek istiyorum. Yüzler, ajan. Yüzler.','Telefonla 2 ajanın fotoğrafını çek. Fazla yaklaşma.','Bunlardan biri Kartal. Lanet olsun.','Ajanlar yer değiştirdi.'),
  REIS('kartal',None,'Toreno','Kartal havan topuyla gelir. Kırmızı çemberde durma!','Ajan Kartal\'ı yen: çemberlerden çık, doldururken vur!','Tepe sahipsiz. Helikopter yolda.','Kartal hâlâ nişan alıyor!','A'),at=3349,to=(-429,2226)))
D(80,saat=21)
# ================================================================ Las Venturas =================================================
D(84,hava=YAGMUR)
D(85,Z('PD_16',
  BUL(VOLTADA,(831,853),'Woozie','Ocağın ustası sinirliyken volta atar. Ayak sesinden bilirim.','Bir ileri bir geri yürüyen adamı bul ve E\'ye bas.','Usta seni görünce ocağa doğru yürüdü.','Usta kalabalığa karıştı.'),
  GOLGE(27,26,None,'Woozie','Onu izle. Dönerse taş kesil.','Ustayı yaya olarak 26 saniye izle. Dönünce kıpırdama!','Dinamit deposunun kapısına gitti.','Usta seni sezdi!'),
  SIFRE(4,7,(810.6,848.1,9.17,114.5),'Woozie','Kapıda dört haneli kilit. Rakamları göremem ama sayarım.','1-6 arası 4 farklı rakam. Yeşil doğru yer, sarı yanlış yer.','Depo açık, dinamitler ocakta.','Kilit sıfırlandı.')))
D(86,Z('CA3_1',
  AVLA(482,124,'Woozie','Sahte fişleri taşıyan minibüs yolda. Paramı istiyorum.','Sahte fiş minibüsüne çarp ve onu durdur.','Bu fişler kumarhaneye giremeyecek.','Minibüs hâlâ yolda!'),
  YAYA(124,None,'Woozie','Telefondan duyuyorum, şoför koşuyor! Bırakma onu!','Kaçan şoförü yaya olarak yakala.','Fabrikanın krokisi cebindeymiş.','Şoför bir daha göründü!'),
  KUR(3,DINAMIT,3,(1052,2069),'Woozie','Fabrikadan çıkarken işine yarar. Üç yere tuzak koy.','3 kırmızı işarette E\'yi basılı tut ve tuzakları yerleştir.','Her şey hazır, şimdi içeri.','Tuzak yerinden oynadı!'),at=2910,post=1,to=(1057,2089)))
D(88,Z('CAS4_01',
  YAKIT(44,4,'Rosenberg','Benzin bitiyor! Dur, öndeki kamyon bidon düşürüyor! TOPLA!','Yakıt bitmeden yoldaki 4 bidonu topla.','Depo dolu, çöle devam.','Çölde kaldın! Yedek bidonla baştan.','Z'),
  KONUS('peyote',159,(-412,1678),0,'Rosenberg','Onları en son çölde bir ihtiyar görmüş. Sor, ne olur!','Yaşlı çölcüyle konuş ve Paul ile Maccer\'ı sor.','Birinin telefonu hâlâ açıkmış.','İhtiyar seni serap sandı.'),
  SINYAL(120,0,0,(-713.75,2327.75),'Rosenberg','Paul\'ün telefonu çalıyor! Sinyali bul!','Telefonun sinyal göstergesiyle telefonu bul.','Telefon bir kaktüsün dibindeymiş. Onlar yakında.','Sinyal çölde kayboldu.'),at=5016,post=1,to=(-735,2398)))
D(89,Z('CAS5_00',
  TUSLA('hastane','Woozie','Hastane danışması 555 %s. Endişeli bir kuzen gibi konuş.','Telefonu aç, 4 rakamı çevir ve Johnny\'yi sor.','Üç ambulans birden çıkmış. Bu iyi değil.','Danışma kapattı, öbür hattı ara.'),
  YANYANA(416,274,7,'Woozie','Bir ambulans yolda. Yanına yaklaş, içerideki sesi dinleyelim.','Ambulansın tam yanında toplam 7 saniye git. Çarpma!','Bunda yalnızca radyo çalıyor. Johnny bunda değil.','Ambulansı kaçırdın.'),
  ROTA(180,24,7,'Woozie','Öbürleri hastaneye dönüyor. Onlardan önce var!','Süre bitmeden 7 kırmızı noktadan sırayla geç.','Yetiştin, hastane önünde.','Geç kaldın, bir tur daha.')))
D(90,Z('CAS6_10',
  SORU('rosenberg','Rosenberg','Durum kötü! Çok kötü! Konuş benimle!','Rosenberg\'i sakinleştirecek yanıtları ver.','Rosenberg nefes alıyor.','Rosenberg çığlık attı. Baştan!'),
  NABIZ(18,None,'Rosenberg','Kalbim! Say, benimle birlikte say!','Rosenberg\'in kalp atışı çizgiye gelince Enter ya da Boşluk.','Nabız normal. Neredeyse.','Kalbi yine hızlandı!'),
  REIS('kasap',(971,2150),'Rosenberg','O KASAP! Mezbahanın kasabı! Ben arabada kalıyorum!','Kasap Toni\'yi yen: koşunca yana çekil, sersemleyince vur!','Kasap dükkânı kapattı. Mezbaha seni bekliyor.','Kasap satırını biliyor!','H'),at=713,to=(967,2161)))
D(91,Z('CAS9_08',
  SIZ(125,28,3,(1712,1640),'Salvatore','Uçağın anahtarı girişteki servis hangarında. Çevresinde Forelli\'nin adamları var.','Nöbetçilerin sarı ışığına girmeden işarete var. Eğilmek yardım eder.','Gölge gibiydin.','Nöbetçiler seni bekliyor.'),
  KILIT(4,(1689.75,1646.24,9.82,0),'Salvatore','Servis hangarının kilidi pahalıdır. Kilit ama sonuçta.','Servis hangarının kapısına yürü ve kilidi aç: çubuk yeşildeyken Enter.','Uçağın anahtarı sende.','Kilit başa sardı.'),
  HAFIZA(7,None,'Salvatore','Uçağın kalkış sırasını ezberle. Havada sorma şansın yok.','Kontrol ışıklarının sırasını ok tuşlarıyla tekrarla.','Kalkışa hazırsın, uçak pistin öbür ucundaki hangarda.','Yanlış düğme! Baştan.')))
D(92,Z('CM10_1',
  ARA('salvatore',IP,'Salvatore son bir şey söylemek istiyor.','Telefonu T ile aç, rehberde Salvatore Leone\'yi bul ve ara.','Az konuş, çok dinle.','Salvatore kapattı. Tekrar ara, dikkatli ol.'),
  DEVRIYE(490,286,3,(1719,1468),'Salvatore','Federaller havaalanı yolunda. Seni tanımasınlar.','Ajan araçlarının çemberine girmeden işarete var.','Kimse seni görmedi.','Federaller plakanı aldı!'),
  KSIFRE('-.-',(1724,1673),'Salvatore','Kapıdaki adam ritmi bekliyor.','İşaretli yerde kornayla ritmi çal: uzun, kısa, uzun.','Kapı açıldı, jet pistin ucunda.','Kapıcı başını çevirdi.')))
D(93,saat=19,arac={402:560})
D(94,saat=12)
D(97,Z('HEI3_33',
  GELEN('woozie_kart','TELEFON','Woozie arıyor.','Telefonu T ile aç, Enter\'la yanıtla.','Önce dinle, sonra bul.','Woozie iç çekti, tekrar arıyor.'),
  DINLE('krupiye',171,172,20,(2159,1679),'Woozie','İki krupiye molada. Ben olsam gözümü kapatıp dinlerdim.','Krupiyelere 6-11 metre uzakta dur, dinle ve soruyu yanıtla.','Kart Millie\'de, arkadaşı onu bekliyor.','Sustular ya da yanlış anladın.'),
  BUL(VOLTADA,(2155,1669),'Woozie','Millie\'nin arkadaşını bul. Ne yaptığını duydun.','Duyduğun tarife uyan kişiyi bul ve E\'ye bas.','Millie içeride, kumarhaneye gir.','Yanlış kişiler. Tarifi düşün.'),to=(2169,1662)))
D(98,Z('HEI2_90',
  YUK(150,(1733,1304),'Woozie','Bagajda baraj patlatacak kadar patlayıcı var. Nazik ol.','Patlayıcıları havaalanı yolundaki boş arsaya kadar sarsmadan götür.','Patlayıcılar uyuyor.','Biri uyandı! Sakinleştirdik, baştan.'),
  KABLO(5,None,'Woozie','Birinin sayacı çalışıyor. Tık, tık, tık...','İpuçlarını oku ve kabloları rakam tuşlarıyla doğru sırada kes.','Sayaç durdu. Hayır... Başka bir tane var!','Yanlış kablo! Sayaç sıfırlandı.'),
  KAC(75,15,'Woozie','Onu kurtaramayız. KOŞ!','15 saniyede patlayıcıdan en az 75 metre uzaklaş!','Kalanlar yeter. Şimdi havaalanına.','Çok yakındın! Bir sayaç daha tıkırdıyor.'),to=(1717,1602)))
D(99,saat=22)
D(100,saat=5)
D(101,Z('HM9_2',
  HAT(4,None,'Zero','Güvenlik kamerasını ele geçiriyorum. Dalgayı sen tuttur!','Okları kullanıp mavi dalgayı mor dalgayla üst üste getir, 4 kez.','Kamerada artık dünün görüntüsü var!','Berkley! Kesin Berkley! Tekrar dene.'),
  SIFRE(4,6,(2149.0,1605.3,1005.17,188.7),'Zero','Kartlı kapının bir de şifresi var! Dört hane, ama vaktim yok!','1-6 arası 4 farklı rakam. Yeşil doğru yer, sarı yanlış yer.','Şifre tamam, şimdi kartı okut.','Kapı kilitlendi, sıfırlıyorum.'),at=6311))
# ================================================================ back in Los Santos ===========================================
D(102,arac={603:402})
D(104,Z('MAN3_05',
  ARA('kendl','Sweet','Kendl\'ı ara. Sesimi duyarsa ağlarım, sen konuş.','Telefonu T ile aç, rehberde Kendl\'ı bul ve müjdeyi ver.','Kendl mutfağa koştu.','Kendl kapattı, tekrar ara.'),
  SELFI('Sweet','Dur, in arabadan. Özgürlüğün ilk fotoğrafı bu!','Arabadan in, telefonu aç ve bir selfie çek.','Bu kare duvara asılacak.','Poz bozuldu, bir daha!'),
  KOVALA(566,103,2,45,'Sweet','Döndüğümü duymuşlar. Hoş geldin partisi!','45 saniye dayan ya da Ballas arabalarını patlat.','Sweet: "Özgürlüğün tadı bu."','Ballas hâlâ peşinizde!','Z')))
D(106,Z('GM1_1',
  SORGU(103,0,(2209,-1532),'Sweet','Şu Ballas B Dup\'ın yerini biliyor. Konuştur ama öldürme.','Yumruklarınla direncini kır. Silah kullanma, sağ lazım.','B Dup\'ı "Davul" koruyormuş.','Ölüler konuşmaz! Bir tane daha bulduk.'),
  SIZ(102,28,3,(2042,-1142),'Sweet','Glen Park\'ın arkasından dolaş. Uyandırma onları.','Nöbetçilerin sarı ışığına girmeden işarete var.','Kimse uyanmadı.','Nöbetçiler uyandı.'),
  REIS('davul',(1992,-1168),'Sweet','Zurna Cemal\'in abisi! Kardeşinin hesabını soracak!','Davul Kemal\'i yen: önce korumalarını indir, sonra ona vur.','Zurna da sustu, davul da. Sıra Glen Park\'ta!','Davul hâlâ çalıyor!','H'),to=(1968,-1157)))
D(107,Z('GR2_09',
  ARA('bigbear','Sweet','Big Bear ayağa kalkmış. Ara, adam toplasın.','Telefonu T ile aç, rehberde Big Bear\'ı bul ve ara.','On iki kişi geliyor!','Big Bear anlamadı, tekrar ara.'),
  PAKET(SANDIK,4,'Sweet','Bizimkiler kaldırımda bekliyor. Silahları at!','Kırmızı işaretlerin yanından geçerken E ile sandık at: 4 isabet.','Grove yeniden silahlı.','Sandıklar yola saçıldı!'),
  KORU(106,102,28,6,(2110,-1648),'Sweet','Bizim çocuk yaralı! Ballas onu bitirmeden yetiş!','Yaralı Grove üyesini koru: saldıran 6 Ballas üyesini durdur.','Çocuk kurtuldu. Şimdi Idlewood\'u alalım.','Çocuğu kaybettik... Biri daha yardım istiyor!'),to=(2002,-1613)))
D(108,Z('R1_01',
  AVLA(413,30,'Sweet','Yağmacılar mahallenin eşyalarını kaçırıyor!','Yağmacıların minibüsüne çarp ve onu durdur.','Eşyalar mahallede kaldı.','Minibüs kaçıyor!'),
  YANGIN(3,4,(2370,-1177),'Sweet','Yangın çıkmış! Söndürmezsek bütün sokak gider.','4 kırmızı işarette E\'yi basılı tut ve alevleri söndür.','Yangın söndü, komşular evlerine dönüyor.','Alevler yeniden yükseldi!'),
  DEVRIYE(566,103,3,(2420,-1640),'Sweet','Çeteler yolları tutmuş. Kavga etme, süzül.','Çete arabalarının çemberine girmeden işarete var.','Mahalle göründü.','Çete seni fark etti!'),at=1705,to=(2505,-1670)))
D(109,Z('R2_13',
  GELEN('cesar_istasyon','TELEFON','Cesar arıyor, arkada silah sesleri var.','Telefonu T ile aç, Enter\'la yanıtla.','Yolu açmak sana kaldı.','Hat kesildi, Cesar tekrar arıyor.'),
  SAVUN(109,30,50,(1790,-1950),'Cesar','Köşeyi tut kardeş, bizimkiler geçene kadar!','Işık çemberinin içinde kal ve 50 saniye dayan.','Veteranolar geçti! Ama Çelik geliyor...','Köşe düştü! Toparlan kardeş.','A'),
  REIS('celik',None,'Cesar','Çelik bu! Mermi sekiyor kardeş, kutuları topla!','Çelik\'i yen: 3 mermi kutusuna dokun, zırhı delinince vur!','Çelik eridi. İstasyonda buluşalım.','Çelik hâlâ dimdik!','H')))
D(110,Z('RM4_2',
  GELEN('tenpenny_son','TELEFON','Tenpenny arıyor...','Telefonu T ile aç, Enter\'la yanıtla.','Aynada farlar var!','Tenpenny güldü ve tekrar aradı.'),
  KOVALA(566,104,2,50,'Sweet','Big Smoke bütün adamlarını yollamış!','50 saniye dayan ya da Ballas arabalarını patlat.','Hepsi bu mu? ...Hayır. Yer titriyor.','Hâlâ peşimizdeler!'),
  REIS('tank',None,'Sweet','Tenpenny\'nin zırhlısı! Çiğneyip geçecek bizi!','Kara Manda\'yı durdur: mayınlardan kaç, motoru kızınca çarp!','Yol açık. Sıra Big Smoke\'ta.','Kara Manda hâlâ homurdanıyor!','Z')))
