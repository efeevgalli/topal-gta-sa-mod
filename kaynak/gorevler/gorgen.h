/* made by gen.py */
typedef struct{unsigned char r,g,b;}BYTE3;
static const char* const k11[]={"INTRO2K"};
static const BEAT b11[]={{-1,0,K_SAY,0,C_ANY,0,6,0,0,0,0.0f,0.0f,0.0f,0.0f,"\xddPUCU","G\xf6revlerde yan\xfdndakiler senden ek i\xfeler isteyecek.","Hepsi iste\xf0""e ba\xf0l\xfd: yapamazsan g\xf6rev bozulmaz. Ge\xe7mek i\xe7in K tu\xfeuna bas.","","",0},
 {0,1,K_TASK,T_HOP,C_BIKE,0,8,4,0,0,0.0f,0.0f,0.0f,0.0f,"Sweet","Bisiklete binmeyi unutmad\xfdn, de\xf0il mi?","BMX ile 4 kez z\xfdpla: ikinci ate\xfe tu\xfeunu bas\xfdl\xfd tut, sonra b\xfdrak.","Sweet: \"Unutmam\xfd\xfes\xfdn.\"","Olsun, bisiklet unutulmaz derler.",5}};
static const char* const k12[]={"HOOD2_A","INT2_O"};
static const BEAT b12[]={{0,0,K_TASK,T_CLEAN,C_DRIVE,0,4,20,35,0,0.0f,0.0f,0.0f,0.0f,"Ryder","Arabam yeni y\xfdkand\xfd, bir \xe7izik g\xf6r\xfcrsem y\xfcr\xfcrs\xfcn.","35 saniye boyunca arabay\xfd hi\xe7""bir yere \xe7""arpmadan s\xfcr.","Ryder etkilendi ama belli etmiyor.","Ryder \xe7izi\xf0i g\xf6rd\xfc. Yand\xfdn.",8},
 {1,1,K_TASK,T_COL,C_DRIVE,0,4,1582,6,0,0.0f,0.0f,0.0f,0.8f,"Ryder","Adam pizzalar\xfd pe\xfeimizden f\xfdrlatt\xfd! Ziyan olmas\xfdn.","Yola sa\xe7\xfdlan 6 pizza kutusunun \xfczerinden ge\xe7ip topla.","Ak\xfe""am yeme\xf0i haz\xfdr.","Pizzalar kargalara kald\xfd.",8}};
static const char* const k13[]={"HOOD3_A","HOOD3_B","SWE1_B"};
static const BEAT b13[]={{0,0,K_TASK,T_HONK,C_DRIVE,0,4,7,0,0,0.0f,0.0f,0.0f,0.0f,"Sweet","Mahalle seni \xf6zledi, bir selam ver.","Yolda giderken 7 kez korna \xe7""al.","B\xfct\xfcn mahalle pencereye \xe7\xfdkt\xfd.","",5},
 {1,1,K_HELP,0,C_DRIVE,0,5,5,0,0,0.0f,0.0f,0.0f,0.0f,"Sweet","Bu \xfe""ark\xfdy\xfd bir daha duyarsam arabadan inerim.","","","",0},
 {2,2,K_TASK,T_COL,C_DRIVE,0,4,365,6,0,0.0f,0.0f,0.0f,0.8f,"Sweet","Kutular bagajdan yuvarland\xfd! Boyas\xfdz d\xf6nmeyelim.","Yola d\xfc\xfe""en 6 sprey kutusunu topla.","Boya tamam, duvarlar d\xfc\xfe\xfcns\xfcn.","Kutular yuvarland\xfd gitti.",8}};
static const char* const k14[]={"SW1B_B","SW1B_F"};
static const BEAT b14[]={{0,0,K_TASK,T_TOP,C_DRIVE,0,4,120,0,0,0.0f,0.0f,0.0f,0.0f,"Ryder","Torbac\xfd ka\xe7madan yeti\xfe""emezsin, iddiaya var\xfdm.","Arabayla 120 km/s h\xfdza ula\xfe.","Ryder iddiay\xfd kaybetti.","",5},
 {1,1,K_TASK,T_THUGS,C_FOOT,'H',6,7,5,2,0.0f,0.0f,0.0f,0.0f,"Ryder","Torbac\xfdn\xfdn iki arkada\xfe\xfd geliyor, haz\xfdr ol!","Torbac\xfdn\xfdn iki adam\xfdn\xfd yere ser.","Ryder: \"Onlar zaten \xfds\xfdnmayd\xfd.\"","Adamlar s\xfdk\xfdl\xfdp gitti.",10}};
static const char* const k15[]={"TWAR2_C","SWE3_B","TW2_Z"};
static const BEAT b15[]={{0,0,K_TASK,T_COL,C_DRIVE,0,4,2703,3,0,0.0f,0.0f,0.0f,0.8f,"Big Smoke","\xd6nden biraz bir \xfe""eyler at\xfd\xfet\xfdrsam? Yolda \xfc\xe7 tane g\xf6rd\xfcm.","Yoldaki 3 hamburgeri Big Smoke i\xe7in topla.","Big Smoke: \"Bu sadece ba\xfelang\xfd\xe7t\xfd.\"","Big Smoke a\xe7 kald\xfd. Bunu unutmaz.",8},
 {1,1,K_HELP,0,C_DRIVE,0,3,0,0,0,0.0f,0.0f,0.0f,0.0f,"Ryder","Motora k\xfc\xe7\xfck bir ayar \xe7""ektim. Bas gaza!","","","",0},
 {2,2,K_TASK,T_DRIFT,C_CAR,0,4,6,0,0,0.0f,0.0f,0.0f,0.0f,"Ryder","Bagaj dolu, Big Smoke dolu. Kayd\xfdr bakal\xfdm!","El freniyle kayd\xfdr: toplam 6 saniye drift yap.","Big Smoke kolas\xfdn\xfd d\xf6kt\xfc ama alk\xfd\xfelad\xfd.","",10}};
static const char* const k16[]={"SWE2_A","SWE2_D"};
static const BEAT b16[]={{0,0,K_TASK,T_NEAR,C_DRIVE,0,4,6,0,0,0.0f,0.0f,0.0f,0.0f,"Big Smoke","Emmet kap\xfdy\xfd kapatmadan yeti\xfe""elim.","H\xfdzl\xfd giderken 6 araban\xfdn dibinden \xe7""arpmadan ge\xe7.","Emmet kap\xfdy\xfd a\xe7\xfdk b\xfdrakm\xfd\xfe zaten.","",15},
 {1,1,K_TASK,T_RAMP,C_DRIVE,0,4,1633,0,0,0.0f,0.0f,0.0f,0.0f,"Big Smoke","\xddleride bir rampa var. Ben g\xf6rmedim say, bas gaza.","Yoldaki rampaya h\xfdzlan ve rampadan u\xe7.","Big Smoke u\xe7tu. Tarihe ge\xe7ti.","Rampay\xfd s\xf6k\xfcp g\xf6t\xfcrd\xfcler.",10}};
static const char* const k17[]={"SWE4_01","SWE4_03","SWE4_14"};
static const BEAT b17[]={{0,0,K_TASK,T_SPEED,C_DRIVE,0,4,80,17,0,0.0f,0.0f,0.0f,0.0f,"Ryder","Bagaj silah, koltuk kalabal\xfdk, gaza bas!","Toplam 17 saniye boyunca 80 km/s \xfcst\xfcnde kal.","Sweet kemerini takt\xfd.","",8},
 {1,1,K_TASK,T_REACH,C_ANY,0,2,25,0,0,2075.0f,-1831.0f,13.0f,0.0f,"Sweet","Polis pe\xfeimizde! Boyac\xfd kapanmadan yeti\xfe.","S\xfcre bitmeden Pay 'n' Spray'e var.","Boyac\xfd: \"Yine mi sen?\"","Boyac\xfd \xe7""aya gitmi\xfe, yine de a\xe7\xfdk b\xfdrakt\xfd.",10},
 {2,2,K_TASK,T_HONK,C_DRIVE,0,4,6,0,0,0.0f,0.0f,0.0f,0.0f,"Sweet","D\xf6n\xfcyoruz! Mahalle duysun.","Eve d\xf6nerken 6 kez korna \xe7""al.","Grove Street ayakta.","",5}};
static const char* const k18[]={"SW5_A2","SW5_J","SW5_I"};
static const BEAT b18[]={{0,0,K_TASK,T_REACH,C_ANY,0,3,60,0,0,2775.0f,-1942.0f,15.0f,0.0f,"Sweet","Etraf\xfdm\xfd sard\xfdlar, \xe7""abuk ol!","S\xfcre bitmeden Sweet'in oldu\xf0u binaya var.","Sweet: \"Tam zaman\xfdnda.\"","Sweet sab\xfdrl\xfd \xe7\xfdkt\xfd, h\xe2l\xe2 bekliyor.",10},
 {1,1,K_TASK,T_KILL,C_ANY,'A',2,4,45,0,0.0f,0.0f,0.0f,0.0f,"Sweet","Merdivenler kalabal\xfdk, temizleyerek gel!","45 saniyede 4 d\xfc\xfeman indir.","Merdiven p\xfdr\xfdl p\xfdr\xfdl.","",8},
 {2,2,K_HELP,0,C_DRIVE,0,2,1,0,0,0.0f,0.0f,0.0f,0.0f,"Sweet","Arabay\xfd toparlad\xfdm, bizi eve g\xf6t\xfcr.","","","",0}};
static const char* const k19[]={"S6_01","S6_03"};
static const BEAT b19[]={{0,0,K_TASK,T_HONK,C_DRIVE,0,4,6,0,0,0.0f,0.0f,0.0f,0.0f,"Sweet","Al\xe7""ak araba dedi\xf0in sesiyle gelir.","Garaja giderken 6 kez korna \xe7""al.","B\xfct\xfcn sokak d\xf6nd\xfc bakt\xfd.","",5},
 {1,1,K_TASK,T_CLEAN,C_DRIVE,0,4,20,40,0,0.0f,0.0f,0.0f,0.0f,"Cesar","Bulu\xfemaya \xe7izik arabayla gelen giremez, karde\xfe.","Al\xe7""ak arabay\xfd 40 saniye boyunca hi\xe7""bir yere \xe7""arpma.","Cesar kaportaya bak\xfdp ba\xfe\xfdn\xfd sallad\xfd.","Cesar \xe7izi\xf0i parma\xf0\xfdyla g\xf6sterdi.",8}};
static const char* const k20[]={"TWAR612","TWAR654","TWAR636","TWAR641","TWAR646"};
static const BEAT b20[]={{0,0,K_TASK,T_HEAD,C_ANY,0,4,2,60,0,0.0f,0.0f,0.0f,0.0f,"Sweet","Sayg\xfd b\xf6yle kazan\xfdl\xfdr.","60 saniyede 2 d\xfc\xfeman\xfd kafadan vur.","Ballas \xfe""apka takmaya ba\xfelad\xfd.","",15},
 {1,1,K_HELP,0,C_DRIVE,0,5,6,0,0,0.0f,0.0f,0.0f,0.0f,"Sweet","Arka sokaktan git, oralar bombo\xfe.","","","",0},
 {2,2,K_BAR,0,C_ANY,0,0,0,98,0,0.0f,0.0f,0.0f,0.0f,"","","KANE","","",0},
 {3,3,K_BAR,0,C_ANY,0,0,0,98,0,0.0f,0.0f,0.0f,0.0f,"","","KANE","","",0},
 {4,4,K_TASK,T_ESCAPE,C_DRIVE,0,8,412,102,1,0.0f,0.0f,0.0f,0.0f,"Sweet","Ballas pe\xfeimize tak\xfdld\xfd! Kaybettir \xfeunlar\xfd.","Pe\xfeindeki arabay\xfd atlat: aran\xfd iyice a\xe7.","Arkadaki farlar s\xf6nd\xfc.","Takip eden benzini bitirip d\xf6nd\xfc.",15}};
static const char* const k21[]={"CM2_3","CM2_16"};
static const BEAT b21[]={{0,0,K_TASK,T_COL,C_DRIVE,'M',4,2041,4,0,0.0f,0.0f,0.0f,0.8f,"Sweet","Glen Park bo\xfe elle gezilecek yer de\xf0il.","Yol \xfcst\xfcne b\xfdrak\xfdlan 4 mermi kutusunu topla.","Cepler doldu.","Kutular yerinde kald\xfd.",8},
 {1,1,K_TASK,T_BOSS,C_FOOT,'A',6,103,5,610,0.0f,0.0f,0.0f,0.0f,"Sweet","Dikkat! Ballas'\xfdn sopal\xfd reisi Zurna Cemal arkandan geliyor.","Zurna Cemal'i yere ser.","Zurna sustu.","Cemal akort yapmaya gitti.",20}};
static const char* const k22[]={"CRA1_01","CRA1_05"};
static const BEAT b22[]={{0,0,K_TASK,T_REACH,C_ANY,0,4,45,0,0,2351.0f,-1170.0f,28.0f,0.0f,"Tenpenny","Molotoflar \xfds\xfdn\xfdyor, acele et.","S\xfcre bitmeden \xe7""ete evine var.","Tenpenny saatine bakt\xfd, sustu.","Tenpenny homurdand\xfd ama ev h\xe2l\xe2 yerinde.",10},
 {1,1,K_SAY,0,C_ANY,0,1,0,0,0,0.0f,0.0f,0.0f,0.0f,"\xddPUCU","K\xfdz\xfd kurtar: yang\xfdn t\xfcp\xfcn\xfc al, \xf6n\xfcndeki aleve s\xfdk.","","","",0}};
static const char* const k23[]={"CSH3_1","CSH3_13","CSH3_54"};
static const BEAT b23[]={{0,0,K_TASK,T_NEAR,C_DRIVE,0,4,6,0,0,0.0f,0.0f,0.0f,0.0f,"Tenpenny","Toplant\xfd seni beklemez. Ben hi\xe7 beklemem.","H\xfdzl\xfd giderken 6 araban\xfdn dibinden \xe7""arpmadan ge\xe7.","Trafikten alk\xfd\xfe geldi.","",15},
 {1,1,K_TASK,T_KILL,C_ANY,'H',3,5,60,0,0.0f,0.0f,0.0f,0.0f,"Tenpenny","Depodan kimse elini kolunu sallayarak \xe7\xfdkmas\xfdn.","60 saniyede 5 d\xfc\xfeman indir.","","",8},
 {2,2,K_BAR,0,C_ANY,0,0,0,101,0,0.0f,0.0f,0.0f,0.0f,"","","S\xddLAH T\xdc""CCARI","","",0},
 {2,3,K_HELP,0,C_DRIVE,0,2,0,0,0,0.0f,0.0f,0.0f,0.0f,"Tenpenny","Elinden ka\xe7\xfdr\xfdrsan fatura sana \xe7\xfdkar. Gazla!","","","",0}};
static const char* const k24[]={"GUNS130","GUNS134","GUNS124"};
static const BEAT b24[]={{0,0,K_TASK,T_CLEAN,C_DRIVE,0,4,20,35,0,0.0f,0.0f,0.0f,0.0f,"Ryder","Sessiz s\xfcr, albay\xfdn uykusu hafifmi\xfe.","Kamyonu 35 saniye boyunca hi\xe7""bir yere \xe7""arpmadan s\xfcr.","Albay \xf6""b\xfcr taraf\xfdna d\xf6nd\xfc.","Albay bir g\xf6z\xfcn\xfc a\xe7t\xfd.",8},
 {1,1,K_SAY,0,C_ANY,0,1,0,0,0,0.0f,0.0f,0.0f,0.0f,"Ryder","\xde\xfe\xfet! E\xf0ilerek y\xfcr\xfc, albay uyanmas\xfdn.","","","",0},
 {2,2,K_TASK,T_COL,C_DRIVE,0,4,1271,3,0,0.0f,0.0f,0.0f,0.8f,"Ryder","Kasadan \xfc\xe7 sand\xfdk d\xfc\xfet\xfc! Geri d\xf6n demiyorum, \xf6n\xfcne bak.","Yola d\xfc\xfe""en 3 silah sand\xfd\xf0\xfdn\xfd topla.","Sand\xfdklar tam, Ryder sakin.","\xdc\xe7 sand\xfdk \xfe""ehrin hediyesi oldu.",8}};
static const char* const k25[]={"RYD3_Z","RYD3_M","RYD3101"};
static const BEAT b25[]={{0,0,K_HELP,0,C_DRIVE,0,5,5,0,0,0.0f,0.0f,0.0f,0.0f,"Ryder","Trene kadar ayn\xfd \xfe""ark\xfdy\xfd dinleyemem, de\xf0i\xfetir \xfeunu.","","","",0},
 {1,1,K_TASK,T_KILL,C_ANY,0,2,3,35,0,0.0f,0.0f,0.0f,0.0f,"Ryder","Vagos treni soyuyor! \xddndir \xfeunlar\xfd.","35 saniyede 3 Vagos \xfcyesi indir.","Vagos raydan \xe7\xfdkt\xfd.","",8},
 {2,2,K_HELP,0,C_DRIVE,0,3,6,0,0,0.0f,0.0f,0.0f,0.0f,"Ryder","Arka yolu kimse bilmez, oradan ka\xe7""al\xfdm.","","","",0}};
static const char* const k26[]={"RY2_02","RY2_59","RY2_66"};
static const BEAT b26[]={{0,0,K_TASK,T_SPEED,C_DRIVE,0,4,90,14,0,0.0f,0.0f,0.0f,0.0f,"Ryder","Askerler erken yatar, uyanmadan girelim.","Toplam 14 saniye boyunca 90 km/s \xfcst\xfcnde kal.","","",8},
 {1,1,K_TASK,T_KILL,C_ANY,'A',4,4,70,0,0.0f,0.0f,0.0f,0.0f,"Ryder","N\xf6""bet\xe7iler selam vermiyor. Kaba herifler.","70 saniyede 4 asker indir.","K\xfd\xfela horlamaya devam etti.","",8},
 {2,2,K_HELP,0,C_ANY,0,2,3,0,0,0.0f,0.0f,0.0f,0.0f,"Ryder","Depodan iki yelek ald\xfdm, biri senin.","","","",0}};
static const char* const k27[]={"SMK1_02","SMK1_10","SMK1_13"};
static const BEAT b27[]={{0,0,K_TASK,T_NEAR,C_DRIVE,0,4,4,0,0,0.0f,0.0f,0.0f,0.0f,"Big Smoke","OG Loc kap\xfd""da bekliyor, rap s\xf6ylemeye ba\xfelamadan yeti\xfe""elim.","H\xfdzl\xfd giderken 4 araban\xfdn dibinden \xe7""arpmadan ge\xe7.","Hen\xfcz ikinci k\xfdtadayd\xfd, kurtard\xfdn.","",15},
 {1,1,K_TASK,T_COL,C_DRIVE,0,4,2894,4,0,0.0f,0.0f,0.0f,0.8f,"OG Loc","S\xf6zlerim camdan u\xe7tu! Onlar benim hayat\xfdm!","Yola u\xe7""an 4 rap defterini topla.","Maalesef s\xf6zler kurtuldu.","D\xfcnya bir alb\xfcmden kurtuldu.",8},
 {2,2,K_TASK,T_WHEEL,C_BIKE,0,4,4,0,0,0.0f,0.0f,0.0f,0.0f,"OG Loc","Ben y\xfdld\xfdz\xfdm, s\xfdradan gidemem! \xdeov yap!","Motorla \xf6n tekeri kald\xfdr: toplam 4 saniye tek teker git.","OG Loc'un sesi bir oktav inceldi.","",15}};
static const char* const k28[]={"SMK2_2","SMK2_17"};
static const BEAT b28[]={{0,0,K_TASK,T_COL,C_DRIVE,0,4,2703,5,0,0.0f,0.0f,0.0f,0.8f,"Big Smoke","Beyin i\xe7in protein laz\xfdm. Be\xfe tane yeter.","Yoldaki 5 hamburgeri topla.","Big Smoke: \"Dokuz olsa iyiydi.\"","Big Smoke camdan bak\xfdp i\xe7 \xe7""ekti.",8},
 {1,1,K_HELP,0,C_ANY,0,1,4,0,0,0.0f,0.0f,0.0f,0.0f,"Big Smoke","Derin bir nefes al, her \xfe""ey yava\xfelas\xfdn.","","","",0}};
static const char* const k29[]={"SMK3_1","SMK3_3","SMO3_MC","SMK3_22"};
static const BEAT b29[]={{-1,0,K_SAY,0,C_ANY,0,5,0,0,0,0.0f,0.0f,0.0f,0.0f,"Big Smoke","Basit i\xfe: trenin yan\xfdnda git, gerisini ben hallederim.","","","",0},
 {0,1,K_TASK,T_SPEED,C_DRIVE,0,4,85,14,0,0.0f,0.0f,0.0f,0.0f,"Big Smoke","Is\xfdnma turu. Trenden h\xfdzl\xfd olmam\xfdz laz\xfdm.","Toplam 14 saniye boyunca 85 km/s \xfcst\xfcnde kal.","","",8},
 {1,2,K_TASK,T_SPEED,C_DRIVE,'N',3,60,25,0,0.0f,0.0f,0.0f,0.0f,"Big Smoke","Trenin yan\xfdndan ayr\xfdlma, g\xf6zl\xfc\xf0\xfcm\xfc tak\xfdyorum.","Toplam 25 saniye boyunca 60 km/s \xfcst\xfcnde kal, trenin yan\xfdnda git.","Big Smoke g\xf6zl\xfc\xf0\xfc takt\xfd: art\xfdk \xe7ok daha isabetli!","Big Smoke g\xf6zl\xfc\xf0\xfcn\xfc bulamad\xfd.",8},
 {2,3,K_SAY,0,C_ANY,0,0,0,0,0,0.0f,0.0f,0.0f,0.0f,"Big Smoke","Tek yapmam\xfdz gereken o treni takip etmekti...","","","",0},
 {3,4,K_TASK,T_WHEEL,C_BIKE,0,4,4,0,0,0.0f,0.0f,0.0f,0.0f,"Big Smoke","Madem d\xf6n\xfcyoruz, \xfe\xfdk d\xf6nelim.","Motorla \xf6n tekeri kald\xfdr: toplam 4 saniye tek teker git.","Big Smoke arkada dua ediyor.","",15}};
static const char* const k30[]={"DGS1_1","SMO4_BG"};
static const BEAT b30[]={{0,0,K_TASK,T_CONE,C_DRIVE,0,4,1238,7,0,0.0f,0.0f,0.0f,0.35f,"Big Smoke","Yol \xe7""al\xfd\xfemas\xfd var ama ortada \xe7""al\xfd\xfe""an yok.","Yoldaki 7 trafik konisini devir.","Yol a\xe7\xfdld\xfd, \xfe""ehir te\xfe""ekk\xfcr ediyor.","Koniler yerinde, mesai s\xfcr\xfcyor.",8},
 {1,1,K_TASK,T_KILL,C_ANY,'H',2,5,70,0,0.0f,0.0f,0.0f,0.0f,"Big Smoke","Sadece i\xfe demi\xfetim, de\xf0il mi?","70 saniyede 5 d\xfc\xfeman indir.","Mesai bitti.","",8}};
static const char* const k31[]={"MUS1_5","MUS1_19"};
static const BEAT b31[]={{0,0,K_TASK,T_REACH,C_ANY,0,4,60,0,0,333.0f,-1800.0f,5.0f,0.0f,"OG Loc","Parti ba\xfel\xfdyor, ses sistemi laz\xfdm!","S\xfcre bitmeden plaj partisine var.","DJ tam pla\xf0\xfd de\xf0i\xfetiriyordu.","Parti uzun s\xfcr\xfcyor, sorun yok.",10},
 {1,1,K_TASK,T_COL,C_DRIVE,0,4,2226,4,0,0.0f,0.0f,0.0f,0.8f,"OG Loc","Hoparl\xf6rler arkadan d\xf6k\xfcl\xfcyor!","Yola d\xfc\xfe""en 4 m\xfczik setini topla.","Kom\xfeular \xfeik\xe2yete haz\xfdrlan\xfdyor.","OG Loc mikrofonsuz da ba\xf0\xfdrabiliyor.",8}};
static const char* const k32[]={"STP2_1","STP2_3","STP2_30"};
static const BEAT b32[]={{0,0,K_TASK,T_DRIFT,C_CAR,0,4,6,0,0,0.0f,0.0f,0.0f,0.0f,"OG Loc","Villaya giden yol virajl\xfd. Bo\xfe""a gitmesin.","El freniyle kayd\xfdr: toplam 6 saniye drift yap.","Asfalt a\xf0lad\xfd.","",10},
 {1,1,K_SAY,0,C_ANY,0,1,0,0,0,0.0f,0.0f,0.0f,0.0f,"\xddPUCU","G\xf6lgede dur, muhaf\xfdzlar seni g\xf6remez.","","","",0},
 {2,2,K_TASK,T_COL,C_DRIVE,0,4,2894,6,0,0.0f,0.0f,0.0f,0.8f,"Madd Dogg","Defterim! En az\xfdndan sayfalar\xfdn\xfd geri ver!","Yola u\xe7""an 6 kafiye sayfas\xfdn\xfd topla.","Kafiyeler g\xfcvende, kafa kar\xfd\xfe\xfdk.","R\xfczg\xe2r art\xfdk rap yap\xfdyor.",8}};
static const char* const k33[]={"STP3_02","STP3_26"};
static const BEAT b33[]={{0,0,K_TASK,T_REACH,C_ANY,0,4,60,0,0,806.0f,-1620.0f,13.0f,0.0f,"OG Loc","\xdeof\xf6r hamburgerini bitirmek \xfczere, ko\xfe!","S\xfcre bitmeden hamburgerciye var.","Adam daha patatese ge\xe7memi\xfe.","\xdeof\xf6r tatl\xfd da s\xf6ylemi\xfe, rahats\xfdn.",10},
 {1,1,K_TASK,T_KILL,C_ANY,0,2,2,35,0,0.0f,0.0f,0.0f,0.0f,"OG Loc","\xde""ahit istemiyorum, imaj\xfdm var!","35 saniyede 2 d\xfc\xfeman indir.","","",8}};
static const char* const k34[]={"STP4_02","STP4_03","STP4_04"};
static const BEAT b34[]={{0,0,K_TASK,T_KILL,C_ANY,'A',3,8,80,0,0.0f,0.0f,0.0f,0.0f,"Sweet","Davetsiz misafirler pastaya dokunamaz!","80 saniyede 8 d\xfc\xfeman indir.","Pasta kurtuldu.","",8},
 {1,1,K_TASK,T_HEAD,C_ANY,0,4,2,45,0,0.0f,0.0f,0.0f,0.0f,"Sweet","K\xf6pr\xfc""dekiler manzaraya dalm\xfd\xfe, uyand\xfdr \xfeunlar\xfd.","45 saniyede 2 d\xfc\xfeman\xfd kafadan vur.","Manzara a\xe7\xfdld\xfd.","",15},
 {2,2,K_TASK,T_NOHURT,C_ANY,0,2,30,35,0,0.0f,0.0f,0.0f,0.0f,"Sweet","Yeni ti\xfe\xf6rt\xfcn\xfc deldirme!","35 saniye boyunca en fazla 30 can kaybet.","Ti\xfe\xf6rt sa\xf0lam, sen sa\xf0lam.","",10}};
static const char* const k35[]={0};
static const BEAT b35[]={{0}};
static const char* const k36[]={"CES1_04"};
static const BEAT b36[]={{0,0,K_TASK,T_HONK,C_DRIVE,0,4,6,0,0,0.0f,0.0f,0.0f,0.0f,"Cesar","Geldi\xf0ini herkes duysun, karde\xfe.","Yar\xfd\xfe""a giderken 6 kez korna \xe7""al.","Rakipler \xe7oktan gerildi.","",5}};
static const char* const k37[]={"LAF1_3","LAF1_6","LAF1_5"};
static const BEAT b37[]={{0,0,K_TASK,T_CLEAN,C_DRIVE,0,4,20,35,0,0.0f,0.0f,0.0f,0.0f,"Big Smoke","Tak\xfdm elbisem yeni, sarsma.","35 saniye boyunca hi\xe7""bir yere \xe7""arpmadan s\xfcr.","Big Smoke'un kravat\xfd bile kaymad\xfd.","Big Smoke kravat\xfdn\xfd d\xfczeltiyor, bozuldu.",8},
 {1,1,K_TASK,T_KILL,C_ANY,'A',3,6,70,0,0.0f,0.0f,0.0f,0.0f,"Sweet","SWAT otele kahvalt\xfdya gelmi\xfe!","70 saniyede 6 d\xfc\xfeman indir.","Kahvalt\xfd iptal.","",8},
 {2,2,K_BAR,0,C_ANY,0,0,0,40,1,0.0f,0.0f,0.0f,0.0f,"","","SWAT HEL\xddKOPTER\xdd","","",0}};
static const char* const k38[]={"LA1_31"};
static const BEAT b38[]={{0,0,K_TASK,T_KILL,C_ANY,'H',3,6,70,0,0.0f,0.0f,0.0f,0.0f,"Cesar","Karde\xfein i\xe7in. Pes etme!","70 saniyede 6 Ballas \xfcyesi indir.","K\xf6pr\xfcn\xfcn alt\xfd sessizle\xfeti.","",8}};
static const char* const k39[]={"BCR1_18","BCR1_08","BCR1_13","BCR1_17"};
static const BEAT b39[]={{0,0,K_TASK,T_SPEED,C_DRIVE,0,4,70,21,0,0.0f,0.0f,0.0f,0.0f,"Tenpenny","Da\xf0 yolu uzun, ben sab\xfdrs\xfdz\xfdm.","Toplam 21 saniye boyunca 70 km/s \xfcst\xfcnde kal.","Tenpenny saatini cebine koydu.","",8},
 {1,1,K_BAR,0,C_ANY,0,0,0,284,0,0.0f,0.0f,0.0f,0.0f,"","","MUHB\xddR","","",0},
 {2,2,K_BAR,0,C_ANY,0,0,0,284,0,0.0f,0.0f,0.0f,0.0f,"","","MUHB\xddR","","",0},
 {3,3,K_TASK,T_AIRT,C_DRIVE,0,4,35,0,0,0.0f,0.0f,0.0f,0.0f,"Tenpenny","Foto\xf0raf\xfd getir. Nas\xfdl geldi\xf0in umurumda de\xf0il.","T\xfcmseklerden u\xe7: havada toplam 3,5 saniye kal.","Kartallar selam verdi.","",10}};
static const char* const k41[]={"CAT108","CAT112"};
static const BEAT b41[]={{0,0,K_HELP,0,C_DRIVE,0,2,0,0,0,0.0f,0.0f,0.0f,0.0f,"Catalina","Daha h\xfdzl\xfd! DAHA HIZLI!","","","",0},
 {1,1,K_TASK,T_AIRT,C_DRIVE,0,4,25,0,0,0.0f,0.0f,0.0f,0.0f,"Catalina","U\xe7ur \xfeunu, yoksa ben s\xfcrerim!","T\xfcmseklerden u\xe7: havada toplam 2,5 saniye kal.","Catalina ilk kez sustu.","",10}};
static const char* const k42[]={"CAT2_16","CAT2_19"};
static const BEAT b42[]={{0,0,K_TASK,T_KILL,C_ANY,'A',3,4,60,0,0.0f,0.0f,0.0f,0.0f,"Catalina","\xde""erif d\xfc""ello istiyor galiba. Ver gitsin!","60 saniyede 4 polis indir.","\xde""erif y\xfdld\xfdz\xfdn\xfd b\xfdrakt\xfd.","",8},
 {1,1,K_TASK,T_NOHURT,C_ANY,0,2,35,30,0,0.0f,0.0f,0.0f,0.0f,"Catalina","Sak\xfdn \xf6lme! \xd6l\xfcrsen seni gebertirim!","30 saniye boyunca en fazla 35 can kaybet.","Catalina biraz hayal k\xfdr\xfdkl\xfd\xf0\xfdna u\xf0rad\xfd.","",10}};
static const char* const k43[]={"CAT3_05","CAT3_02"};
static const BEAT b43[]={{0,0,K_TASK,T_HONK,C_DRIVE,0,4,8,0,0,0.0f,0.0f,0.0f,0.0f,"Catalina","Kamyoncu gibi s\xfcr! Bast\xfdr \xfeu kornay\xfd!","Tankerle giderken 8 kez korna \xe7""al.","B\xfct\xfcn kamyoncular kar\xfe\xfdl\xfdk verdi.","",5},
 {1,1,K_SAY,0,C_ANY,0,1,0,0,0,0.0f,0.0f,0.0f,0.0f,"\xddPUCU","Dorseyi sert virajda d\xfc\xfe\xfcrme, yava\xfe d\xf6n.","","","",0}};
static const char* const k44[]={"CAT4_42","CAT4_13"};
static const BEAT b44[]={{0,0,K_SAY,0,C_ANY,0,1,0,0,0,0.0f,0.0f,0.0f,0.0f,"\xddPUCU","Patlay\xfd""c\xfdy\xfd b\xfdrak ve hemen uzakla\xfe.","","","",0},
 {1,1,K_HELP,0,C_DRIVE,0,2,1,0,0,0.0f,0.0f,0.0f,0.0f,"Catalina","Bu araba daha \xf6lmedi! Toparlad\xfdm, s\xfcr!","","","",0},
 {1,2,K_TASK,T_AIRT,C_DRIVE,0,16,20,0,0,0.0f,0.0f,0.0f,0.0f,"Catalina","Saklanmadan \xf6nce bir kere u\xe7madan olmaz.","T\xfcmseklerden u\xe7: havada toplam 2 saniye kal.","Catalina alk\xfd\xfelad\xfd. Korkutucu.","",10}};
static const char* const k46[]={"TRU1_4","TRU1_5"};
static const BEAT b46[]={{0,0,K_TASK,T_NOHURT,C_ANY,0,3,30,45,0,0.0f,0.0f,0.0f,0.0f,"The Truth","\xc7ift\xe7iler pek misafirperver de\xf0il, dostum.","45 saniye boyunca en fazla 30 can kaybet.","Hi\xe7 \xe7izik yok say\xfdl\xfdr.","",10},
 {1,1,K_TASK,T_COL,C_DRIVE,0,4,1453,6,0,0.0f,0.0f,0.0f,0.8f,"The Truth","Tarlan\xfdn ruhu saman balyalar\xfdnda, dostum.","Bi\xe7""erd\xf6verle 6 saman balyas\xfdn\xfdn \xfczerinden ge\xe7.","Balyalar evrene kar\xfd\xfet\xfd.","Balyalar meditasyona devam ediyor.",8}};
static const char* const k47[]={"TRU2_02","TRU2_12"};
static const BEAT b47[]={{0,0,K_SAY,0,C_ANY,0,1,0,0,0,0.0f,0.0f,0.0f,0.0f,"The Truth","R\xfczg\xe2ra dikkat, dostum: duman\xfdn i\xe7inde uzun kalma.","","","",0},
 {1,1,K_TASK,T_COL,C_DRIVE,0,8,325,7,0,0.0f,0.0f,0.0f,0.8f,"The Truth","Yolda \xe7i\xe7""ekler a\xe7m\xfd\xfe. Toplarsak minib\xfcs mutlu olur.","San Fierro yolunda 7 \xe7i\xe7""ek demeti topla.","Minib\xfcs mutlu. Ger\xe7""ekten.","\xc7i\xe7""ekler \xf6zg\xfcr kald\xfd.",8},
 {1,2,K_HELP,0,C_DRIVE,0,70,5,0,0,0.0f,0.0f,0.0f,0.0f,"The Truth","Evren ba\xfeka bir frekansta \xe7""al\xfdyor, dostum.","","","",0},
 {1,3,K_TASK,T_RIVAL,C_DRIVE,0,125,448,155,0,-2031.0f,178.0f,28.0f,0.0f,"Kurye Necati","Pizzay\xfd San Fierro'ya senden \xf6nce g\xf6t\xfcr\xfcr\xfcm!","Kurye Necati'den \xf6nce San Fierro'daki garaja var.","Necati pizzay\xfd sana \xfdsmarlad\xfd.","Necati bah\xfei\xfei kapt\xfd.",20}};
static const char* const k48[]={0};
static const BEAT b48[]={{0}};
static const char* const k49[]={"GAR1_22"};
static const BEAT b49[]={{0,0,K_TASK,T_COL,C_DRIVE,0,8,1355,4,0,0.0f,0.0f,0.0f,0.8f,"The Truth","Garaja malzeme laz\xfdm, yolda d\xf6rt sand\xfdk g\xf6rd\xfcm.","Yoldaki 4 malzeme sand\xfd\xf0\xfdn\xfd topla.","Garaj \xfe""ekilleniyor.","Sand\xfdklar kendi yoluna gitti, dostum.",8},
 {0,1,K_HELP,0,C_DRIVE,0,80,6,0,0,0.0f,0.0f,0.0f,0.0f,"The Truth","Yollar a\xe7\xfdld\xfd. Evren bizi seviyor, dostum.","","","",0}};
static const char* const k50[]={"GAR2_05","GAR2_36"};
static const BEAT b50[]={{0,0,K_SAY,0,C_ANY,0,1,0,0,0,0.0f,0.0f,0.0f,0.0f,"\xddPUCU","Sar\xfd dozerin anahtar\xfd \xfcst\xfcnde, kul\xfc""beleri onunla y\xfdk.","","","",0},
 {1,1,K_TASK,T_HONK,C_DRIVE,0,4,4,0,0,0.0f,0.0f,0.0f,0.0f,"Kendl","Geri geri giderken \xe7""alar ya hani. D\xfd\xfdt d\xfd\xfdt.","Beton kamyonuyla 4 kez korna \xe7""al.","\xdd\xfe g\xfcvenli\xf0i tamam.","",5}};
static const char* const k51[]={"VAL_A27","VAL_15","VAL_51"};
static const BEAT b51[]={{0,0,K_SAY,0,C_ANY,0,1,0,0,0,0.0f,0.0f,0.0f,0.0f,"\xddPUCU","Savc\xfdn\xfdn arabas\xfd mavi Merit. Gelince onu sen teslim al.","","","",0},
 {1,1,K_TASK,T_CLEAN,C_DRIVE,0,4,10,40,0,0.0f,0.0f,0.0f,0.0f,"Tenpenny","O araba savc\xfdn\xfdn, emanet gibi s\xfcr.","40 saniye boyunca hi\xe7""bir yere \xe7""arpmadan s\xfcr.","Savc\xfd bah\xfei\xfe bile b\xfdrak\xfdrd\xfd.","Savc\xfd \xe7izi\xf0i fark edecek!",8},
 {2,2,K_TASK,T_DRIFT,C_CAR,0,4,7,0,0,0.0f,0.0f,0.0f,0.0f,"Tenpenny","\xdd\xfein bitti, toz ol.","El freniyle kayd\xfdr: toplam 7 saniye drift yap.","Vale \xfcniformas\xfd a\xf0l\xfdyor.","",10}};
static const char* const k52[]={"SCR2_02","SCR2_18","SCR2_05"};
static const BEAT b52[]={{0,0,K_TASK,T_SPEED,C_DRIVE,0,6,110,28,0,0.0f,0.0f,0.0f,0.0f,"Tenpenny","Trene yeti\xfe""emezsen hi\xe7 gelme.","Toplam 28 saniye boyunca 110 km/s \xfcst\xfcnde kal.","Makinist sayg\xfd d\xfc""d\xfc\xf0\xfc \xe7""ald\xfd.","",8},
 {1,1,K_SAY,0,C_ANY,0,1,0,0,0,0.0f,0.0f,0.0f,0.0f,"\xddPUCU","Fazla yakla\xfema, aynadan seni g\xf6r\xfcr.","","","",0},
 {2,2,K_TASK,T_KILL,C_ANY,0,1,2,35,0,0.0f,0.0f,0.0f,0.0f,"Tenpenny","\xddki hedef var, ikisi de konu\xfemas\xfdn.","35 saniyede iki hedefi de indir.","Salyangoz evine \xe7""ekildi.","",8}};
static const char* const k53[]={"WZ1_1","WZ1_B1","WZ1_39"};
static const BEAT b53[]={{0,0,K_TASK,T_CLEAN,C_DRIVE,0,4,20,35,0,0.0f,0.0f,0.0f,0.0f,"Woozie","G\xf6zlerim g\xf6rm\xfcyor olabilir ama \xe7""arpt\xfd\xf0\xfdn\xfd duyar\xfdm.","35 saniye boyunca hi\xe7""bir yere \xe7""arpmadan s\xfcr.","Woozie: \"Yumu\xfe""ak bir s\xfcr\xfc\xfe. Be\xf0""endim.\"","Woozie: \"Duvard\xfd o, de\xf0il mi?\"",8},
 {1,1,K_TASK,T_KILL,C_ANY,'H',2,5,70,0,0.0f,0.0f,0.0f,0.0f,"Woozie","Sa\xf0""dalar m\xfd, soldalar m\xfd? Sen hepsini hallet.","70 saniyede 5 d\xfc\xfeman indir.","Woozie g\xfcl\xfcms\xfcyor, tam kar\xfe\xfdya bakarak.","",8},
 {2,2,K_HELP,0,C_DRIVE,0,5,1,0,0,0.0f,0.0f,0.0f,0.0f,"Woozie","Arabay\xfd toparlatt\xfdm. G\xf6rmedim ama eminim.","","","",0}};
static const char* const k54[]={"F4_T0","F4_T8"};
static const BEAT b54[]={{0,0,K_TASK,T_TOP,C_DRIVE,0,4,160,0,0,0.0f,0.0f,0.0f,0.0f,"Ran Fa Li","...","Arabayla veya motorla 160 km/s h\xfdza ula\xfe.","Ran Fa Li ba\xfe\xfdn\xfd hafif\xe7""e sallad\xfd.","Ran Fa Li hi\xe7""bir \xfe""ey demedi.",5},
 {1,1,K_HELP,0,C_DRIVE,0,3,0,0,0,0.0f,0.0f,0.0f,0.0f,"Woozie","Arkandan motor sesleri geliyor. Ben olsam h\xfdzlan\xfdrd\xfdm.","","","",0}};
static const char* const k55[]={"DRV6_19","DRV6_2"};
static const BEAT b55[]={{0,0,K_TASK,T_NEAR,C_DRIVE,0,4,7,0,0,0.0f,0.0f,0.0f,0.0f,"Woozie","Yem dedi\xf0in dikkat \xe7""eker.","H\xfdzl\xfd giderken 7 araban\xfdn dibinden \xe7""arpmadan ge\xe7.","B\xfct\xfcn g\xf6zler sende.","",15},
 {1,1,K_SAY,0,C_ANY,0,1,0,0,0,0.0f,0.0f,0.0f,0.0f,"\xddPUCU","Kap\xfdlar\xfd koru: motorlar\xfdn yan\xfdna gelmesine izin verme.","","","",0}};
static const char* const k56[]={"WZI2_1","WZI2_5","WZI2_32"};
static const BEAT b56[]={{0,0,K_TASK,T_SPEED,C_DRIVE,0,4,100,21,0,0.0f,0.0f,0.0f,0.0f,"Woozie","Sa\xe7\xfdn\xfd \xfdslatmadan \xf6nce r\xfczg\xe2r als\xfdn.","Toplam 21 saniye boyunca 100 km/s \xfcst\xfcnde kal.","","",8},
 {1,1,K_SAY,0,C_ANY,0,1,0,0,0,0.0f,0.0f,0.0f,0.0f,"\xddPUCU","Derin nefes al, t\xfcnel uzun. Oksijen \xe7ubu\xf0una bak.","","","",0},
 {2,2,K_SAY,0,C_ANY,0,1,0,0,0,0.0f,0.0f,0.0f,0.0f,"\xddPUCU","Cihaz yerinde. G\xf6r\xfcnmeden geri y\xfcz.","","","",0}};
static const char* const k57[]={"WUZ4_05","BRIDGE"};
static const BEAT b57[]={{0,0,K_TASK,T_HEAD,C_ANY,0,2,2,45,0,0.0f,0.0f,0.0f,0.0f,"Woozie","Konteynerin n\xf6""bet\xe7isi sert bak\xfdyormu\xfe. Bana \xf6yle dediler.","45 saniyede 2 d\xfc\xfeman\xfd kafadan vur.","Art\xfdk bakm\xfdyor.","",15},
 {1,1,K_TASK,T_NOHURT,C_ANY,'H',2,40,45,0,0.0f,0.0f,0.0f,0.0f,"Woozie","K\xf6pr\xfc \xfcst\xfc kalabal\xfdk, kendini koru.","45 saniye boyunca en fazla 40 can kaybet.","Kaptan k\xf6\xfek\xfc senin.","",10}};
static const char* const k58[]={"SYN1_13","SYN1_12"};
static const BEAT b58[]={{0,0,K_TASK,T_RIVAL,C_DRIVE,0,8,586,247,0,-2110.0f,-2420.0f,31.0f,0.0f,"Kurye Necati","Angel Pine'a sipari\xfe var. Yolu ben daha iyi bilirim.","Kurye Necati'den \xf6nce Angel Pine'a var.","Necati: \"Motor so\xf0uktu.\"","Necati y\xfdld\xfdz\xfd be\xfe verdi, kendine.",20},
 {1,1,K_SAY,0,C_ANY,0,1,0,0,0,0.0f,0.0f,0.0f,0.0f,"Cesar","Yak\xfdnla\xfet\xfdr karde\xfe, y\xfczleri net istiyorum.","","","",0}};
static const char* const k59[]={"SYN2_01","SYN2_19","SYN2_60"};
static const BEAT b59[]={{0,0,K_TASK,T_DRIFT,C_CAR,0,4,7,0,0,0.0f,0.0f,0.0f,0.0f,"Jizzy","Limuzin gibi araba, kayd\xfdrmazsan ay\xfdp.","El freniyle kayd\xfdr: toplam 7 saniye drift yap.","M\xfc\xfeteri puan\xfd: 5 y\xfdld\xfdz.","",10},
 {1,1,K_TASK,T_SPEED,C_DRIVE,0,3,90,21,0,0.0f,0.0f,0.0f,0.0f,"Jizzy","Otele yeti\xfe, oyalanma!","Toplam 21 saniye boyunca 90 km/s \xfcst\xfcnde kal.","","",8},
 {2,2,K_TASK,T_RAMP,C_DRIVE,0,4,1633,0,0,0.0f,0.0f,0.0f,0.0f,"Jizzy","Benim kap\xfdma u\xe7""arak gelinir.","Yoldaki rampaya h\xfdzlan ve rampadan u\xe7.","Jizzy kap\xfd""da alk\xfd\xfelad\xfd.","Rampay\xfd park cezas\xfd diye \xe7""ektiler.",10}};
static const char* const k60[]={"SYN3_1","SYN3_2","SYN3_7"};
static const BEAT b60[]={{0,0,K_TASK,T_NEAR,C_DRIVE,0,4,6,0,0,0.0f,0.0f,0.0f,0.0f,"T-Bone","Ekip uyuyor, \xfeof\xf6r uyan\xfdk olsun.","H\xfdzl\xfd giderken 6 araban\xfdn dibinden \xe7""arpmadan ge\xe7.","","",15},
 {1,1,K_TASK,T_CARS,C_ANY,0,3,2,70,0,0.0f,0.0f,0.0f,0.0f,"T-Bone","Roketatar elinde, barikat \xf6n\xfcnde. Hesap basit.","70 saniyede 2 ara\xe7 patlat.","Barikat art\xfdk hurdal\xfdk.","",10},
 {2,2,K_SAY,0,C_ANY,0,1,0,0,0,0.0f,0.0f,0.0f,0.0f,"T-Bone","Son barikat! Minib\xfcs\xfc bekletme.","","","",0}};
static const char* const k61[]={"SYN4_20","SYN4_99","SYN4_33"};
static const BEAT b61[]={{0,0,K_TASK,T_TOP,C_DRIVE,0,4,150,0,0,0.0f,0.0f,0.0f,0.0f,"Cesar","Jizzy'nin kul\xfc""b\xfcne yava\xfe gidilmez, karde\xfe.","Arabayla veya motorla 150 km/s h\xfdza ula\xfe.","","",5},
 {1,1,K_BAR,0,C_ANY,0,0,0,39,0,0.0f,0.0f,0.0f,0.0f,"","","JIZZY","","",0},
 {2,2,K_SAY,0,C_ANY,0,1,0,0,0,0.0f,0.0f,0.0f,0.0f,"\xddPUCU","Jizzy'nin telefonunu yerden al.","","","",0}};
static const char* const k62[]={"SYN6_01","SYN6_20","SYN6_13"};
static const BEAT b62[]={{0,0,K_HELP,0,C_DRIVE,0,1,0,0,0,0.0f,0.0f,0.0f,0.0f,"Cesar","Helikopter kalk\xfdyor karde\xfe, bas!","","","",0},
 {1,1,K_BAR,0,C_ANY,0,0,0,149,1,0.0f,0.0f,0.0f,0.0f,"","","TORENO'NUN HEL\xddKOPTER\xdd","","",0},
 {2,2,K_BAR,0,C_ANY,0,0,0,149,1,0.0f,0.0f,0.0f,0.0f,"","","TORENO'NUN HEL\xddKOPTER\xdd","","",0},
 {2,3,K_SAY,0,C_ANY,0,1,0,0,0,0.0f,0.0f,0.0f,0.0f,"\xddPUCU","Ni\xfe""an al: pervaneye de\xf0il, g\xf6vdeye.","","","",0}};
static const char* const k63[]={"SYN7_03","SYN7_52","SYN7_39"};
static const BEAT b63[]={{0,0,K_TASK,T_CLEAN,C_DRIVE,0,4,10,35,0,0.0f,0.0f,0.0f,0.0f,"Woozie","Bagajda BOMBA var. G\xf6remiyorum ama t\xfdk\xfdrt\xfds\xfdn\xfd duyuyorum.","35 saniye boyunca hi\xe7""bir yere \xe7""arpmadan s\xfcr.","Woozie nefes ald\xfd.","Woozie kulaklar\xfdn\xfd kapatt\xfd.",8},
 {1,1,K_TASK,T_KILL,C_ANY,'A',2,5,70,0,0.0f,0.0f,0.0f,0.0f,"Woozie","Laboratuvar kapan\xfdyor, son servis.","70 saniyede 5 d\xfc\xfeman indir.","","",8},
 {2,2,K_TASK,T_AIRT,C_DRIVE,0,4,20,0,0,0.0f,0.0f,0.0f,0.0f,"Woozie","San Fierro yoku\xfelar\xfd bo\xfeuna m\xfd var?","Yoku\xfelardan u\xe7: havada toplam 2 saniye kal.","Araba \xfeik\xe2yet\xe7i, sen de\xf0ilsin.","",10}};
static const char* const k64[]={"SYN5_02","SYN5_06","SYN5_08","SYN5_12","SYN5_07"};
static const BEAT b64[]={{0,0,K_TASK,T_HEAD,C_ANY,'A',3,3,70,0,0.0f,0.0f,0.0f,0.0f,"Cesar","\xc7""at\xfdlar senin, karde\xfe.","70 saniyede 3 d\xfc\xfeman\xfd kafadan vur.","\xc7""at\xfd tertemiz.","",15},
 {1,1,K_BAR,0,C_ANY,0,0,0,35,0,0.0f,0.0f,0.0f,0.0f,"","","T-BONE","","",0},
 {2,2,K_BAR,0,C_ANY,0,0,0,34,0,0.0f,0.0f,0.0f,0.0f,"","","RYDER","","",0},
 {3,3,K_BAR,0,C_ANY,0,0,0,34,0,0.0f,0.0f,0.0f,0.0f,"","","RYDER","","",0},
 {4,4,K_SAY,0,C_ANY,0,1,0,0,0,0.0f,0.0f,0.0f,0.0f,"Cesar","Arkada\xfe dedi\xf0in b\xf6yle olmaz. Pe\xfeini b\xfdrakma.","","","",0}};
static const char* const k65[]={"DRV3_11","DRV3_10"};
static const BEAT b65[]={{0,0,K_TASK,T_CONE,C_DRIVE,0,4,1238,7,0,0.0f,0.0f,0.0f,0.35f,"T-Bone","Yolun ortas\xfdna koni dizmi\xfeler. D\xfcmd\xfcz ge\xe7.","Yoldaki 7 trafik konisini devir.","Belediye istifa etti.","Koniler zafer kazand\xfd.",8},
 {1,1,K_TASK,T_WHEEL,C_BIKE,0,4,6,0,0,0.0f,0.0f,0.0f,0.0f,"T-Bone","Paketler tamam, \xfeov zaman\xfd.","Motorla \xf6n tekeri kald\xfdr: toplam 6 saniye tek teker git.","Paketler de sen de havada.","",15}};
static const char* const k66[]={"DRI2_18","DRI2_12","DRI2_24"};
static const BEAT b66[]={{0,0,K_HELP,0,C_DRIVE,0,4,0,0,0,0.0f,0.0f,0.0f,0.0f,"T-Bone","Telefonun \xfe""arj\xfd bitiyor, yeti\xfememiz laz\xfdm!","","","",0},
 {1,1,K_TASK,T_KILL,C_ANY,'A',1,4,45,0,0.0f,0.0f,0.0f,0.0f,"T-Bone","Toreno i\xe7""eride, yol a\xe7!","45 saniyede 4 d\xfc\xfeman indir.","","",8},
 {2,2,K_TASK,T_ESCAPE,C_DRIVE,0,12,415,124,1,0.0f,0.0f,0.0f,0.0f,"Toreno","Havaliman\xfdndan beri arkam\xfdzda bir araba var.","Pe\xfeindeki arabay\xfd atlat: aran\xfd iyice a\xe7.","Toreno dikiz aynas\xfdna bakmay\xfd b\xfdrakt\xfd.","Takip\xe7i s\xfdk\xfdld\xfd, eve d\xf6nd\xfc.",15}};
static const char* const k67[]={"STL1_03","STL1_06"};
static const BEAT b67[]={{0,0,K_HELP,0,C_DRIVE,0,3,6,0,0,0.0f,0.0f,0.0f,0.0f,"Cesar","Yollar\xfd a\xe7t\xfdrd\xfdm karde\xfe, ka\xe7\xfdrma onu.","","","",0},
 {1,1,K_TASK,T_CLEAN,C_DRIVE,0,4,20,40,0,0.0f,0.0f,0.0f,0.0f,"Cesar","Araba sat\xfdl\xfdk, dikkat et.","40 saniye boyunca hi\xe7""bir yere \xe7""arpmadan s\xfcr.","Al\xfd""c\xfd \xfeimdiden haz\xfdr.","Fiyat d\xfc\xfet\xfc.",8}};
static const char* const k68[]={"STE2_02","STE2_05"};
static const BEAT b68[]={{0,0,K_TASK,T_NEAR,C_DRIVE,0,5,7,0,0,0.0f,0.0f,0.0f,0.0f,"Cesar","Bana ayak uydur, karde\xfe.","H\xfdzl\xfd giderken 7 araban\xfdn dibinden \xe7""arpmadan ge\xe7.","Cesar dikiz aynas\xfdndan g\xf6z k\xfdrpt\xfd.","",15},
 {1,1,K_TASK,T_DRIFT,C_CAR,0,4,9,0,0,0.0f,0.0f,0.0f,0.0f,"Cesar","Galeriden \xe7\xfdkan araban\xfdn garantisi var m\xfd?","El freniyle kayd\xfdr: toplam 9 saniye drift yap.","Garanti bitti.","",10}};
static const char* const k69[]={"ST4_43","ST4_T01","ST4_26"};
static const BEAT b69[]={{0,0,K_TASK,T_HONK,C_DRIVE,0,4,6,0,0,0.0f,0.0f,0.0f,0.0f,"Cesar","Limana geldi\xf0imizi gemiler duysun.","Limana giderken 6 kez korna \xe7""al.","Bir y\xfck gemisi cevap verdi.","",5},
 {1,1,K_SAY,0,C_ANY,0,1,0,0,0,0.0f,0.0f,0.0f,0.0f,"\xddPUCU","M\xfdknat\xfds\xfd yava\xfe indir ve arabay\xfd ortala.","","","",0},
 {2,2,K_TASK,T_CLEAN,C_DRIVE,0,4,20,40,0,0.0f,0.0f,0.0f,0.0f,"Cesar","O araba gemiyle geldi, \xe7izikle gitmesin.","40 saniye boyunca hi\xe7""bir yere \xe7""arpmadan s\xfcr.","","",8}};
static const char* const k70[]={"STE5_11","STE5_07"};
static const BEAT b70[]={{0,0,K_TASK,T_TOP,C_DRIVE,0,4,170,0,0,0.0f,0.0f,0.0f,0.0f,"Cesar","O araban\xfdn hakk\xfdn\xfd ver, karde\xfe.","Arabayla 170 km/s h\xfdza ula\xfe.","Radar yeni rekoru yazd\xfd.","",5},
 {1,1,K_SAY,0,C_ANY,0,1,0,0,0,0.0f,0.0f,0.0f,0.0f,"\xddPUCU","Araban\xfdn \xf6n\xfcne ge\xe7 ve dikenleri yoluna b\xfdrak.","","","",0}};
static const char* const k71[]={0};
static const BEAT b71[]={{0}};
static const char* const k72[]={0};
static const BEAT b72[]={{0}};
static const char* const k73[]={0};
static const BEAT b73[]={{0}};
static const char* const k74[]={0};
static const BEAT b74[]={{0}};
static const char* const k75[]={"DES1_44"};
static const BEAT b75[]={{0,0,K_TASK,T_AIRT,C_DRIVE,0,3,80,0,0,0.0f,0.0f,0.0f,0.0f,"Toreno","O tekerler yere de\xf0mesin diye yap\xfdlm\xfd\xfe.","T\xfcmseklerden u\xe7: havada toplam 8 saniye kal.","\xc7\xf6l faresi alk\xfd\xfelad\xfd.","",10}};
static const char* const k76[]={"TOR1_10","TOR1_06","TOR1_11"};
static const BEAT b76[]={{0,0,K_SAY,0,C_ANY,0,1,0,0,0,0.0f,0.0f,0.0f,0.0f,"Cesar","T\xfdr\xfdn soluna yana\xfe ve h\xfdz\xfdn\xfd sabitle, atl\xfdyorum!","","","",0},
 {1,1,K_TASK,T_SPEED,C_DRIVE,0,4,80,28,0,0.0f,0.0f,0.0f,0.0f,"Toreno","Kamyoncu gibi de\xf0il, ajan gibi s\xfcr.","T\xfdrla toplam 28 saniye boyunca 80 km/s \xfcst\xfcnde kal.","Toreno: \"Fena de\xf0il.\"","",8},
 {2,2,K_TASK,T_HONK,C_DRIVE,0,4,7,0,0,0.0f,0.0f,0.0f,0.0f,"Toreno","T\xfdr dedi\xf0in ses \xe7\xfdkar\xfdr.","T\xfdrla 7 kez korna \xe7""al.","Kamyoncular telsizde seni konu\xfeuyor.","",5}};
static const char* const k77[]={"AIR1_13","AIR1_06","AIR1_10"};
static const BEAT b77[]={{0,0,K_TASK,T_AIRT,C_DRIVE,0,4,35,0,0,0.0f,0.0f,0.0f,0.0f,"Toreno","\xc7\xf6lde asfalt arayan \xfcz\xfcl\xfcr.","T\xfcmseklerden u\xe7: havada toplam 3,5 saniye kal.","","",10},
 {1,1,K_SAY,0,C_ANY,0,1,0,0,0,0.0f,0.0f,0.0f,0.0f,"\xddPUCU","Roketi helikopterin kendisine de\xf0il, gidece\xf0i yere at.","","","",0},
 {2,2,K_HELP,0,C_DRIVE,0,3,1,0,0,0.0f,0.0f,0.0f,0.0f,"Toreno","Araban\xfd uydudan onard\xfdm. Nas\xfdl yapt\xfd\xf0\xfdm\xfd sorma.","","","",0}};
static const char* const k78[]={0};
static const BEAT b78[]={{0}};
static const char* const k79[]={"DES6_09","DES6_10"};
static const BEAT b79[]={{0,0,K_SAY,0,C_ANY,0,1,0,0,0,0.0f,0.0f,0.0f,0.0f,"Toreno","Al\xe7""aktan u\xe7 ama o kadar da al\xe7""aktan de\xf0il!","","","",0},
 {1,1,K_TASK,T_RING,C_FLY,0,4,0,5,0,0.0f,0.0f,0.0f,0.0f,"Toreno","G\xf6ky\xfcz\xfcne sana k\xfc\xe7\xfck bir parkur \xe7izdim.","D\xf6n\xfc\xfe yolunda 5 \xfd\xfe\xfdk halkas\xfdn\xfdn i\xe7inden ge\xe7.","Toreno: \"Uydudan g\xfczel g\xf6r\xfcnd\xfc.\"","Halkalar bulutlara kar\xfd\xfet\xfd.",10}};
static const char* const k80[]={"DES9_44","DES9_A9"};
static const BEAT b80[]={{0,0,K_TASK,T_SPEED,C_DRIVE,0,2,90,8,0,0.0f,0.0f,0.0f,0.0f,"Toreno","U\xe7""ak kalk\xfdyor, sen h\xe2l\xe2 d\xfc\xfe\xfcn\xfcyorsun!","Motorla toplam 8 saniye boyunca 90 km/s \xfcst\xfcnde kal.","","",8},
 {1,1,K_SAY,0,C_ANY,0,1,0,0,0,0.0f,0.0f,0.0f,0.0f,"\xddPUCU","Patlay\xfd""c\xfdlar\xfdn yan\xfdnda ate\xfe etme, yumruk veya b\xfd\xe7""ak kullan.","","","",0}};
static const char* const k81[]={"DST8_19","DST8_42","DST8_35"};
static const BEAT b81[]={{0,0,K_SAY,0,C_ANY,0,1,0,0,0,0.0f,0.0f,0.0f,0.0f,"The Truth","I\xfe\xfdklar\xfdn ritmini izle, dostum.","","","",0},
 {1,1,K_TASK,T_KILL,C_ANY,'A',4,6,95,0,0.0f,0.0f,0.0f,0.0f,"The Truth","Gizlilik buraya kadar. Koridorlar seni \xe7""a\xf0\xfdr\xfdyor.","95 saniyede 6 asker indir.","Uzayl\xfd g\xf6rmedik ama uzayl\xfdlar seni g\xf6rd\xfc.","",8},
 {2,2,K_TASK,T_RING,C_FLY,0,4,0,6,0,0.0f,0.0f,0.0f,0.0f,"The Truth","G\xf6ky\xfcz\xfcnde halkalar g\xf6r\xfcyorum. Sen de g\xf6r\xfcyor musun?","Havadaki 6 \xfd\xfe\xfdk halkas\xfdn\xfdn i\xe7inden ge\xe7.","The Truth g\xf6zya\xfelar\xfdn\xfd tutamad\xfd.","Halkalar s\xf6nd\xfc, manzara kald\xfd.",10}};
static const char* const k82[]={"DE10_06","DE10_04"};
static const BEAT b82[]={{0,0,K_SAY,0,C_ANY,0,1,0,0,0,0.0f,0.0f,0.0f,0.0f,"\xddPUCU","Sand\xfdklar\xfd yukar\xfd""dan vur, trenin \xf6n\xfcne d\xfc\xfeme.","","","",0},
 {1,1,K_TASK,T_RING,C_FLY,0,4,0,6,0,0.0f,0.0f,0.0f,0.0f,"The Truth","Kavanozu \xe7""alkalama. \xc7""alkalarsan da \xfe\xfdk \xe7""alkala.","D\xf6n\xfc\xfe yolunda 6 \xfd\xfe\xfdk halkas\xfdn\xfdn i\xe7inden ge\xe7.","Ye\xfeil s\xfdv\xfd k\xf6p\xfcrd\xfc ama sa\xf0lam.","",10}};
static const char* const k83[]={0};
static const BEAT b83[]={{0}};
static const char* const k84[]={"CAS1_11","CAS1_03"};
static const BEAT b84[]={{0,0,K_SAY,0,C_ANY,0,1,0,0,0,0.0f,0.0f,0.0f,0.0f,"Woozie","Kaputta bir misafirin varm\xfd\xfe. R\xfczg\xe2r nas\xfdl oradan?","","","",0},
 {1,1,K_TASK,T_CLEAN,C_DRIVE,0,4,20,35,0,0.0f,0.0f,0.0f,0.0f,"Woozie","Adam konu\xfetu i\xfete, art\xfdk nazik ol.","35 saniye boyunca hi\xe7""bir yere \xe7""arpmadan s\xfcr.","Misafir te\xfe""ekk\xfcr etti. Galiba.","Misafir bir de bu \xe7\xfdkt\xfd diyor.",8}};
static const char* const k85[]={"PD_16","PD_28"};
static const BEAT b85[]={{0,0,K_TASK,T_DRIFT,C_CAR,0,4,7,0,0,0.0f,0.0f,0.0f,0.0f,"Woozie","Ta\xfe oca\xf0\xfd yolu m\xfd""c\xfdrl\xfdym\xfd\xfe. Anlad\xfdn sen.","El freniyle kayd\xfdr: toplam 7 saniye drift yap.","","",10},
 {1,1,K_TASK,T_AIRT,C_DRIVE,0,4,40,0,0,0.0f,0.0f,0.0f,0.0f,"Woozie","S\xfdrt\xfdnda dinamit, alt\xfdnda motor. Daha ne istersin?","Motorla t\xfcmseklerden u\xe7: havada toplam 4 saniye kal.","Dinamit bile heyecanland\xfd.","",10}};
static const char* const k86[]={"CA3_1","CA3_7","CA3_23"};
static const BEAT b86[]={{0,0,K_TASK,T_NEAR,C_DRIVE,0,4,7,0,0,0.0f,0.0f,0.0f,0.0f,"Woozie","Kumarhanede \xfe""ans, yolda beceri.","H\xfdzl\xfd giderken 7 araban\xfdn dibinden \xe7""arpmadan ge\xe7.","Krupiye da\xf0\xfdt\xfdyor: 21!","",15},
 {1,1,K_TASK,T_KILL,C_ANY,'A',3,6,95,0,0.0f,0.0f,0.0f,0.0f,"Woozie","Makineler de mafya da dursun.","95 saniyede 6 d\xfc\xfeman indir.","","",8},
 {2,2,K_TASK,T_CHASE,C_DRIVE,'Z',8,507,111,2,0.0f,0.0f,0.0f,65.0f,"Woozie","Arkandan iki araba sesi geliyor. K\xfdzg\xfdn sesler.","Mafya pe\xfeinde! 65 saniye dayan ya da arabalar\xfdn\xfd patlat.","Woozie: \"Sessizlik. G\xfczel.\"","Mafya pizza molas\xfd verdi.",15}};
static const char* const k87[]={0};
static const BEAT b87[]={{0}};
static const char* const k88[]={"CAS4_37","CAS4_16","CAS4_06"};
static const BEAT b88[]={{0,0,K_TASK,T_RAMP,C_DRIVE,0,4,1633,0,0,0.0f,0.0f,0.0f,0.0f,"The Truth","\xc7\xf6l\xfcn ortas\xfdnda bir rampa var. Kim koydu, sorma.","Yoldaki rampaya h\xfdzlan ve rampadan u\xe7.","Akbabalar yol verdi.","Rampay\xfd kum yuttu.",10},
 {1,1,K_TASK,T_COL,C_DRIVE,0,6,1950,7,0,0.0f,0.0f,0.0f,0.8f,"Maccer","\xc7""antam delinmi\xfe! Kaynaklar\xfdm\xfdz yola d\xf6k\xfcl\xfcyor!","Yola d\xfc\xfe""en 7 kasa i\xe7""ece\xf0i topla.","Maccer \xfe""ark\xfdya ba\xfelad\xfd. Ke\xfeke toplamasayd\xfdn.","Y\xfdlanlar bu gece e\xf0leniyor.",8},
 {2,2,K_TASK,T_RIVAL,C_DRIVE,0,8,586,247,0,2175.0f,1679.0f,10.0f,0.0f,"Kurye Necati","Las Venturas sipari\xfei bende, sen turist ta\xfe\xfd!","Kurye Necati'den \xf6nce kumarhaneye var.","Necati: \"R\xfczg\xe2r \xf6nden esti.\"","Necati \xe7""antadan konfeti \xe7\xfdkard\xfd.",20}};
static const char* const k89[]={"CAS5_00","CAS5_16"};
static const BEAT b89[]={{0,0,K_TASK,T_SPEED,C_DRIVE,0,4,120,17,0,0.0f,0.0f,0.0f,0.0f,"Woozie","Hastaya yeti\xfemen laz\xfdm, gaz serbest.","Toplam 17 saniye boyunca 120 km/s \xfcst\xfcnde kal.","","",8},
 {1,1,K_HELP,0,C_ANY,0,2,2,0,0,0.0f,0.0f,0.0f,0.0f,"Woozie","Mafyaya destek gelmi\xfe. Yele\xf0ini s\xfdk\xfd ba\xf0la.","","","",0}};
static const char* const k90[]={"CAS6_10","CAS6_EG","CAS6_EE","CAS6_EH","CAS6_EF","CAS6_EJ","CAS6_EK","CAS6_G5"};
static const BEAT b90[]={{0,0,K_TASK,T_CLEAN,C_DRIVE,0,4,20,35,0,0.0f,0.0f,0.0f,0.0f,"Rosenberg","Kalbim dayanmaz! Yava\xfe, yava\xfe, YAVA\xde!","35 saniye boyunca hi\xe7""bir yere \xe7""arpmadan s\xfcr.","Rosenberg nabz\xfdn\xfd \xf6l\xe7t\xfc: 180. \xddyile\xfeme var.","Rosenberg dava a\xe7\xfdyor.",8},
 {1,1,K_TASK,T_KILL,C_ANY,'H',2,6,70,0,0.0f,0.0f,0.0f,0.0f,"Rosenberg","Sen \xf6nde dur, ben arkada manevi destek olurum!","70 saniyede 6 d\xfc\xfeman indir.","","",8},
 {2,1,K_TASK,T_KILL,C_ANY,'H',2,6,70,0,0.0f,0.0f,0.0f,0.0f,"Rosenberg","Sen \xf6nde dur, ben arkada manevi destek olurum!","70 saniyede 6 d\xfc\xfeman indir.","","",8},
 {3,1,K_TASK,T_KILL,C_ANY,'H',2,6,70,0,0.0f,0.0f,0.0f,0.0f,"Rosenberg","Sen \xf6nde dur, ben arkada manevi destek olurum!","70 saniyede 6 d\xfc\xfeman indir.","","",8},
 {4,1,K_TASK,T_KILL,C_ANY,'H',2,6,70,0,0.0f,0.0f,0.0f,0.0f,"Rosenberg","Sen \xf6nde dur, ben arkada manevi destek olurum!","70 saniyede 6 d\xfc\xfeman indir.","","",8},
 {5,1,K_TASK,T_KILL,C_ANY,'H',2,6,70,0,0.0f,0.0f,0.0f,0.0f,"Rosenberg","Sen \xf6nde dur, ben arkada manevi destek olurum!","70 saniyede 6 d\xfc\xfeman indir.","","",8},
 {6,1,K_TASK,T_KILL,C_ANY,'H',2,6,70,0,0.0f,0.0f,0.0f,0.0f,"Rosenberg","Sen \xf6nde dur, ben arkada manevi destek olurum!","70 saniyede 6 d\xfc\xfeman indir.","","",8},
 {7,2,K_TASK,T_COL,C_DRIVE,0,4,2804,6,0,0.0f,0.0f,0.0f,0.8f,"Rosenberg","Etler d\xf6k\xfcl\xfcyor! Mangal var bu ak\xfe""am!","Yola d\xfc\xfe""en 6 par\xe7""a eti topla.","Mangal\xfdn ba\xfe\xfdna Rosenberg ge\xe7ti.","K\xf6pekler bayram ediyor.",8}};
static const char* const k91[]={"CAS9_08","CAS9_51","CAS9_41"};
static const BEAT b91[]={{0,0,K_TASK,T_CHASE,C_DRIVE,'Z',8,445,112,1,0.0f,0.0f,0.0f,60.0f,"Rosenberg","Mafya yolunu \xf6\xf0renmi\xfe. Ben s\xf6ylemedim, yemin ederim!","Mafya pe\xfeinde! 60 saniye dayan ya da arabalar\xfdn\xfd patlat.","Rosenberg: \"S\xf6ylemedim dedim ya!\"","",15},
 {1,1,K_SAY,0,C_ANY,0,1,0,0,0,0.0f,0.0f,0.0f,0.0f,"\xddPUCU","U\xe7""a\xf0\xfdn arkas\xfdna ge\xe7 ve halkaya gir. Yak\xfdt bitmeden!","","","",0},
 {2,2,K_TASK,T_RING,C_FLY,0,4,0,5,0,0.0f,0.0f,0.0f,0.0f,"Rosenberg","D\xf6n\xfc\xfete biraz g\xf6steri\xfe yap, moralim bozuk.","Havaalan\xfdna d\xf6nerken 5 \xfd\xfe\xfdk halkas\xfdn\xfdn i\xe7inden ge\xe7.","","",10}};
static const char* const k92[]={"CM10_2","CM10_19"};
static const BEAT b92[]={{0,0,K_TASK,T_HEAD,C_ANY,'A',4,4,95,0,0.0f,0.0f,0.0f,0.0f,"Rosenberg","Liberty City'nin en iyi restoran\xfd. Men\xfc: kur\xfeun.","95 saniyede 4 d\xfc\xfeman\xfd kafadan vur.","\xde""ef mutfa\xf0\xfd kapatt\xfd.","",15},
 {0,1,K_BAR,0,C_ANY,0,0,0,40,0,0.0f,0.0f,0.0f,0.0f,"","","FORELLI","","",0},
 {1,2,K_TASK,T_RING,C_FLY,0,4,0,5,0,0.0f,0.0f,0.0f,0.0f,"Rosenberg","Sa\xf0 salim d\xf6n. Cenaze masraf\xfdna bakmam.","Las Venturas'a d\xf6nerken 5 \xfd\xfe\xfdk halkas\xfdn\xfdn i\xe7inden ge\xe7.","","",10}};
static const char* const k93[]={"VCR1__1","VCR1_11","VCR1__8","VCR1__9"};
static const BEAT b93[]={{0,0,K_TASK,T_HEAD,C_ANY,0,3,3,70,0,0.0f,0.0f,0.0f,0.0f,"Tenpenny","Hayalet kasabada hayalet gibi \xe7""al\xfd\xfe.","70 saniyede 3 d\xfc\xfeman\xfd kafadan vur.","Kasaba yine sessiz.","",15},
 {1,1,K_BAR,0,C_ANY,0,0,0,80,0,0.0f,0.0f,0.0f,0.0f,"","","HEDEF","","",0},
 {2,2,K_BAR,0,C_ANY,0,0,0,80,0,0.0f,0.0f,0.0f,0.0f,"","","HEDEF","","",0},
 {3,3,K_SAY,0,C_ANY,0,1,0,0,0,0.0f,0.0f,0.0f,0.0f,"\xddPUCU","Hedefi helikopterle takip et.","","","",0}};
static const char* const k94[]={"VCR2__1"};
static const BEAT b94[]={{0,0,K_BAR,0,C_ANY,0,0,0,113,0,0.0f,0.0f,0.0f,0.0f,"","","PULASKI","","",0},
 {0,1,K_HELP,0,C_DRIVE,0,3,0,0,0,0.0f,0.0f,0.0f,0.0f,"\xddPUCU","Pulaski ka\xe7\xfdyor! Bu i\xfe bug\xfcn bitsin.","","","",0}};
static const char* const k95[]={"DOC2_X","DOC2_06"};
static const BEAT b95[]={{0,0,K_SAY,0,C_ANY,0,1,0,0,0,0.0f,0.0f,0.0f,0.0f,"\xddPUCU","Kamyoneti alt\xfdna \xe7""ek ve d\xfc\xfet\xfc\xf0\xfc yere g\xf6re kay.","","","",0},
 {1,1,K_SAY,0,C_ANY,0,1,0,0,0,0.0f,0.0f,0.0f,0.0f,"\xddPUCU","Yava\xfe git: \xe7""arpma ve t\xfcmseklerden uzak dur.","","","",0}};
static const char* const k96[]={"HEI1_9","HEI1_46","HEI1_29"};
static const BEAT b96[]={{0,0,K_SAY,0,C_ANY,0,1,0,0,0,0.0f,0.0f,0.0f,0.0f,"Woozie","Silah\xfdn\xfd g\xf6stermeden gez, turist gibi davran.","","","",0},
 {1,1,K_TASK,T_NOHURT,C_ANY,'H',2,35,40,0,0.0f,0.0f,0.0f,0.0f,"Woozie","\xc7\xfdk\xfd\xfe kalabal\xfdkm\xfd\xfe, kendini kolla!","40 saniye boyunca en fazla 35 can kaybet.","","",10},
 {2,2,K_TASK,T_ESCAPE,C_DRIVE,0,10,551,280,1,0.0f,0.0f,0.0f,0.0f,"Woozie","Pe\xfeinde sivil polis var. Motorunun sesinden tan\xfd""d\xfdm.","Pe\xfeindeki arabay\xfd atlat: aran\xfd iyice a\xe7.","Woozie: \"Motor sesi kesildi.\"","Mesai bitti, polis eve gitti.",15}};
static const char* const k97[]={"HEI3_33","HEI3_01"};
static const BEAT b97[]={{0,0,K_TASK,T_TOP,C_DRIVE,0,4,170,0,0,0.0f,0.0f,0.0f,0.0f,"Woozie","Kumarhaneye \xf6yle yava\xfe gidilmez.","Arabayla veya motorla 170 km/s h\xfdza ula\xfe.","","",5},
 {1,1,K_SAY,0,C_ANY,0,1,0,0,0,0.0f,0.0f,0.0f,0.0f,"\xddPUCU","Kart krupiyede: ne \xe7ok yakla\xfe ne de g\xf6zden ka\xe7\xfdr.","","","",0}};
static const char* const k98[]={"HEI2_90","HEI2_26","HEI2_53"};
static const BEAT b98[]={{0,0,K_TASK,T_CONE,C_DRIVE,0,4,1238,6,0,0.0f,0.0f,0.0f,0.35f,"Woozie","Havaalan\xfd yolu konilerle doluymu\xfe. Duyarak say.","Yoldaki 6 trafik konisini devir.","Woozie: \"Alt\xfd. Tam alt\xfd.\"","Koniler ayakta kald\xfd.",8},
 {1,1,K_TASK,T_RING,C_FLY,0,20,0,5,0,0.0f,0.0f,0.0f,0.0f,"Woozie","Baraj yukar\xfd""dan g\xfczelmi\xfe. Bana \xf6yle dediler.","Baraja u\xe7""arken 5 \xfd\xfe\xfdk halkas\xfdn\xfdn i\xe7inden ge\xe7.","","",10},
 {2,2,K_SAY,0,C_ANY,0,1,0,0,0,0.0f,0.0f,0.0f,0.0f,"\xddPUCU","Buradan sonras\xfd sessiz: n\xf6""bet\xe7ilere g\xf6r\xfcnme.","","","",0}};
static const char* const k99[]={"HEI4_06","HEI4_11"};
static const BEAT b99[]={{0,0,K_TASK,T_WHEEL,C_BIKE,0,4,6,0,0,0.0f,0.0f,0.0f,0.0f,"Woozie","Polis motoruyla \xfeov yapmak su\xe7 mu? Zaten \xe7""ald\xfdn.","Motorla \xf6n tekeri kald\xfdr: toplam 6 saniye tek teker git.","Trafik polisi defterini d\xfc\xfe\xfcrd\xfc.","",15},
 {1,1,K_HELP,0,C_DRIVE,0,2,0,0,0,0.0f,0.0f,0.0f,0.0f,"Zero","Kamyon gidiyor! Motorun ayar\xfdn\xfd kurcalad\xfdm, bas!","","","",0}};
static const char* const k100[]={"HM5_1","HM5_10","HM5_2"};
static const BEAT b100[]={{0,0,K_TASK,T_KILL,C_ANY,'A',12,5,70,0,0.0f,0.0f,0.0f,0.0f,"Woozie","Ordu deposu. Nazik insanlar de\xf0iller.","70 saniyede 5 asker indir.","","",8},
 {1,1,K_SAY,0,C_ANY,0,1,0,0,0,0.0f,0.0f,0.0f,0.0f,"\xddPUCU","Vinci yava\xfe indir, minib\xfcs\xfcn tam \xfcst\xfcnde dur.","","","",0},
 {2,2,K_SAY,0,C_ANY,0,1,0,0,0,0.0f,0.0f,0.0f,0.0f,"Zero","Alt\xfdnda kocaman bir banka minib\xfcs\xfc var. Binalara s\xfcrtme!","","","",0}};
static const char* const k101[]={"HM9_28","HM9_21","HM9_57","HM9_25"};
static const BEAT b101[]={{0,0,K_SAY,0,C_ANY,0,1,0,0,0,0.0f,0.0f,0.0f,0.0f,"Zero","Haftalard\xfdr buna haz\xfdrlan\xfdyoruz. Ba\xfel\xfdyoruz!","","","",0},
 {1,1,K_TASK,T_KILL,C_ANY,'A',3,5,70,0,0.0f,0.0f,0.0f,0.0f,"Woozie","Koridorlar a\xe7\xfdls\xfdn!","70 saniyede 5 d\xfc\xfeman indir.","","",8},
 {2,2,K_TASK,T_NOHURT,C_ANY,'H',3,40,50,0,0.0f,0.0f,0.0f,0.0f,"Woozie","Kasadan \xe7\xfdkana kadar sapasa\xf0lam kal.","50 saniye boyunca en fazla 40 can kaybet.","Kasa senin, sa\xf0l\xfdk senin.","",10},
 {3,3,K_SAY,0,C_ANY,0,1,0,0,0,0.0f,0.0f,0.0f,0.0f,"\xddPUCU","\xc7""at\xfd""dan atla ve para\xfe\xfct\xfcn\xfc a\xe7may\xfd unutma.","","","",0}};
static const char* const k102[]={"MAN1_04","MAN1_13","MAN1_23"};
static const BEAT b102[]={{0,0,K_TASK,T_KILL,C_ANY,'A',2,6,70,0,0.0f,0.0f,0.0f,0.0f,"Madd Dogg","\xc7""at\xfdmda parti var ve ben davetli de\xf0ilim!","70 saniyede 6 d\xfc\xfeman indir.","","",8},
 {1,1,K_TASK,T_HEAD,C_ANY,'H',3,4,95,0,0.0f,0.0f,0.0f,0.0f,"Madd Dogg","Villa 4 art\xfd 1, temizlik sende.","95 saniyede 4 d\xfc\xfeman\xfd kafadan vur.","Anahtar teslim.","",15},
 {2,2,K_HELP,0,C_DRIVE,0,2,0,0,0,0.0f,0.0f,0.0f,0.0f,"Madd Dogg","Evimi alan adam ka\xe7\xfdyor! B\xfdrakma pe\xfeini!","","","",0}};
static const char* const k103[]={"MAN2_23","MAN2_35","MAN2_26"};
static const BEAT b103[]={{0,0,K_SAY,0,C_ANY,0,1,0,0,0,0.0f,0.0f,0.0f,0.0f,"Toreno","Gemide g\xfcr\xfclt\xfc yapma.","","","",0},
 {1,1,K_SAY,0,C_ANY,0,1,0,0,0,0.0f,0.0f,0.0f,0.0f,"Toreno","Kuyru\xf0una gir, kilitlen, g\xf6nder!","","","",0},
 {2,2,K_TASK,T_RING,C_FLY,0,4,0,6,0,0.0f,0.0f,0.0f,0.0f,"Toreno","Jet senin, g\xf6ky\xfcz\xfc senin. G\xf6ster kendini.","\xc7\xf6le d\xf6nerken 6 \xfd\xfe\xfdk halkas\xfdn\xfdn i\xe7inden ge\xe7.","Ses duvar\xfd y\xfdk\xfdld\xfd.","",10}};
static const char* const k104[]={"MAN3_05","MAN3_22","MAN3_31"};
static const BEAT b104[]={{0,0,K_TASK,T_HONK,C_DRIVE,0,4,8,0,0,0.0f,0.0f,0.0f,0.0f,"Sweet","Eve d\xf6n\xfcyorum. B\xfct\xfcn mahalle duysun!","Sweet ile d\xf6nerken 8 kez korna \xe7""al.","Grove Street bayram yeri.","",5},
 {1,1,K_TASK,T_KILL,C_ANY,'A',3,7,95,0,0.0f,0.0f,0.0f,0.0f,"Sweet","Mahalle geri al\xfdnacak!","95 saniyede 7 d\xfc\xfeman indir.","","",8},
 {2,2,K_TASK,T_DANCE,C_FOOT,0,5,6,0,0,0.0f,0.0f,0.0f,0.0f,"Sweet","Kazand\xfdk! Dans etmeden b\xfdrakmam.","Arabadan in, d\xfcz yerde dur ve J tu\xfeuna bas.","Sweet de ritim tuttu.","",5}};
static const char* const k105[]={"MAN5_G0","MAN5_G5"};
static const BEAT b105[]={{0,0,K_TASK,T_COL,C_DRIVE,0,4,367,4,0,0.0f,0.0f,0.0f,0.8f,"Madd Dogg","Set ekibi kameralar\xfd yola d\xfc\xfe\xfcrm\xfc\xfe!","Yoldaki 4 kameray\xfd topla.","Klip art\xfdk d\xf6rt a\xe7\xfd""dan.","Klip telefonla \xe7""ekilecek.",8},
 {1,1,K_HELP,0,C_DRIVE,0,3,0,0,0,0.0f,0.0f,0.0f,0.0f,"Madd Dogg","Kafiyelerim ka\xe7\xfdyor! Yeti\xfe \xfeuna!","","","",0},
 {1,2,K_BAR,0,C_ANY,0,0,0,39,1,0.0f,0.0f,0.0f,0.0f,"","","OG LOC'UN ARACI","","",0}};
static const char* const k106[]={"GM1_1","GM1_3","GM1_9"};
static const BEAT b106[]={{0,0,K_TASK,T_HONK,C_DRIVE,0,4,4,0,0,0.0f,0.0f,0.0f,0.0f,"Sweet","Glen Park'a geldi\xf0imizi bilsinler.","Yolda 4 kez korna \xe7""al.","","",5},
 {1,1,K_TASK,T_KILL,C_ANY,'A',3,8,95,0,0.0f,0.0f,0.0f,0.0f,"Sweet","Piknik alan\xfd yeniden bizim!","95 saniyede 8 Ballas \xfcyesi indir.","Semaver kuruldu.","",8},
 {2,2,K_TASK,T_HEAD,C_ANY,'H',2,3,60,0,0.0f,0.0f,0.0f,0.0f,"Sweet","Kap\xfd""dakiler i\xe7""eri davet etmiyor.","60 saniyede 3 d\xfc\xfeman\xfd kafadan vur.","Kap\xfd a\xe7\xfdk.","",15}};
static const char* const k107[]={"GR2_09","GR2_05","GR2_10","GR2_11"};
static const BEAT b107[]={{0,0,K_TASK,T_KILL,C_ANY,'A',4,8,95,0,0.0f,0.0f,0.0f,0.0f,"Sweet","Idlewood uyans\xfdn!","95 saniyede 8 d\xfc\xfeman indir.","","",8},
 {1,1,K_TASK,T_BOSS,C_FOOT,'Z',14,104,22,740,0.0f,0.0f,0.0f,0.0f,"Sweet","Dikkat! Zurna Cemal'in abisi Davul Kemal geldi.","Davul Kemal'i yere ser.","Davul da patlad\xfd.","Kemal d\xfc\xf0\xfcne yeti\xfemesi gerekti\xf0ini hat\xfdrlad\xfd.",20},
 {2,2,K_TASK,T_HEAD,C_ANY,'H',4,4,80,0,0.0f,0.0f,0.0f,0.0f,"Sweet","Bir mahalle daha. Bu sefer kafadan.","80 saniyede 4 d\xfc\xfeman\xfd kafadan vur.","","",15},
 {3,3,K_HELP,0,C_DRIVE,0,5,5,0,0,0.0f,0.0f,0.0f,0.0f,"Sweet","Bu ak\xfe""am kutlama var. M\xfczi\xf0i de\xf0i\xfetir!","","","",0}};
static const char* const k108[]={"R1_01"};
static const BEAT b108[]={{0,0,K_TASK,T_COL,C_DRIVE,0,4,1518,6,0,0.0f,0.0f,0.0f,0.8f,"Sweet","Millet televizyonlar\xfd yola b\xfdrak\xfdp ka\xe7m\xfd\xfe.","Yola d\xfc\xfe""en 6 televizyonu topla.","Sahiplerine geri verilecek. S\xf6z.","Televizyonlar ya\xf0mac\xfdya kald\xfd.",8}};
static const char* const k109[]={"R2_13","R2_03","R2_06"};
static const BEAT b109[]={{0,0,K_HELP,0,C_DRIVE,0,5,6,0,0,0.0f,0.0f,0.0f,0.0f,"Cesar","Arka sokaklar bo\xfe karde\xfe, oradan gel.","","","",0},
 {1,1,K_TASK,T_KILL,C_ANY,'A',3,7,95,0,0.0f,0.0f,0.0f,0.0f,"Cesar","Mahallemi geri al\xfdyoruz, karde\xfe!","95 saniyede 7 Vagos \xfcyesi indir.","Cesar mahalle anahtar\xfdn\xfd uzatt\xfd.","",8},
 {2,2,K_TASK,T_NOHURT,C_ANY,'H',2,40,45,0,0.0f,0.0f,0.0f,0.0f,"Cesar","Bizi kollarken kendini de unutma.","45 saniye boyunca en fazla 40 can kaybet.","","",10}};
static const char* const k110[]={"RM4_6","RM4_23","RM4_21","RM4_24"};
static const BEAT b110[]={{-1,0,K_SAY,0,C_ANY,0,6,0,0,0,0.0f,0.0f,0.0f,0.0f,"Sweet","Buraya kadar geldik. Bitirelim \xfeu i\xfei.","","","",0},
 {0,1,K_SAY,0,C_ANY,0,1,0,0,0,0.0f,0.0f,0.0f,0.0f,"\xddPUCU","Tanka bin: o kap\xfd ba\xfeka t\xfcrl\xfc a\xe7\xfdlmaz.","","","",0},
 {1,2,K_TASK,T_KILL,C_ANY,'A',3,7,115,0,0.0f,0.0f,0.0f,0.0f,"Sweet","Birinci kat, ikinci kat, durmak yok!","115 saniyede 7 d\xfc\xfeman indir.","","",8},
 {2,3,K_TASK,T_HEAD,C_ANY,'H',3,4,115,0,0.0f,0.0f,0.0f,0.0f,"Sweet","Yukar\xfd \xe7\xfdkt\xfdk\xe7""a ni\xfe""anc\xfdlar iyile\xfeiyor. Sen daha iyisin.","115 saniyede 4 d\xfc\xfeman\xfd kafadan vur.","","",15},
 {3,4,K_BAR,0,C_ANY,0,0,1,520,0,0.0f,0.0f,0.0f,0.0f,"","","BIG SMOKE","","",0}};
static const char* const k111[]={"RM4_38","RM4_35"};
static const BEAT b111[]={{0,0,K_SAY,0,C_ANY,0,2,0,0,0,0.0f,0.0f,0.0f,0.0f,"\xddPUCU","Her yer yan\xfdyor! \xc7\xfdk\xfd\xfe""a ko\xfe, oyalanma.","","","",0},
 {1,1,K_SAY,0,C_ANY,0,1,0,0,0,0.0f,0.0f,0.0f,0.0f,"\xddPUCU","Yang\xfdn t\xfcp\xfcn\xfc al, \xf6n\xfcndeki alevi s\xf6nd\xfcr.","","","",0}};
static const char* const k112[]={"RM4_41","RM4_43","RM4_49"};
static const BEAT b112[]={{0,0,K_SAY,0,C_ANY,0,1,0,0,0,0.0f,0.0f,0.0f,0.0f,"\xddPUCU","Sweet merdivende as\xfdl\xfd! Alt\xfdndan ayr\xfdlma.","","","",0},
 {1,1,K_SAY,0,C_ANY,0,0,0,0,0,0.0f,0.0f,0.0f,0.0f,"\xddPUCU","Yakla\xfe ve onu yakala!","","","",0},
 {2,2,K_SAY,0,C_ANY,0,1,0,0,0,0.0f,0.0f,0.0f,0.0f,"Sweet","Tenpenny'yi sana b\xfdrak\xfdyorum.","","","",0}};
#define NMIS 100
static const MIS mis[NMIS]={
{"INTRO1","INTRO_1","Big Smoke",k11,1,b11,2,0,0}/*11*/,
{"INTRO2","INTRO_2","Ryder",k12,2,b12,2,0,0}/*12*/,
{"SWEET1","SWEET_1","Tagging up Turf",k13,3,b13,3,0,0}/*13*/,
{"SWEET1B","SWEET1B","Cleaning the Hood",k14,2,b14,2,0,0}/*14*/,
{"SWEET3","SWEET_3","Drive-thru",k15,3,b15,3,0,0}/*15*/,
{"SWEET2","SWEET_2","Nines and AK's",k16,2,b16,2,0,0}/*16*/,
{"SWEET4","SWEET_4","Drive-By",k17,3,b17,3,0,0}/*17*/,
{"HOODS5","SWEET_5","Sweet's Girl",k18,3,b18,3,0,0}/*18*/,
{"SWEET6","SWEET_6","Cesar Vialpando",k19,2,b19,2,0,0}/*19*/,
{"SWEET7","SWEET_7","Los Sepulcros",k20,5,b20,5,0,0}/*20*/,
{"CRASH4","CRASH_2","Doberman",k21,2,b21,2,0,0}/*21*/,
{"CRASH1","CRASH_1","Burning Desire",k22,2,b22,2,0,0}/*22*/,
{"DRUGS3","CRASH_3","Gray Imports",k23,3,b23,4,0,0}/*23*/,
{"GUNS1","RYDER_1","Home Invasion",k24,3,b24,3,1,0}/*24*/,
{"RYDER3","RYDER_3","Catalyst",k25,3,b25,3,0,0}/*25*/,
{"RYDER2","RYDER_2","Robbing Uncle Sam",k26,3,b26,3,0,0}/*26*/,
{"TWAR7","SMOKE_1","OG Loc",k27,3,b27,3,0,0}/*27*/,
{"SMOKE2","SMOKE_2","Running Dog",k28,2,b28,2,0,0}/*28*/,
{"SMOKE3","SMOKE_3","Wrong Side of the Tracks",k29,4,b29,5,0,0}/*29*/,
{"DRUGS1","SMOKE_4","Just Business",k30,2,b30,2,0,0}/*30*/,
{"MUSIC1","STRAP_1","Life's a Beach",k31,2,b31,2,0,0}/*31*/,
{"MUSIC2","STRAP_2","Madd Dogg's Rhymes",k32,3,b32,3,1,0}/*32*/,
{"MUSIC3","STRAP_3","Management Issues",k33,2,b33,2,0,0}/*33*/,
{"MUSIC5","STRAP_4","House Party",k34,3,b34,3,0,0}/*34*/,
{"CPRACE","CESAR_1","High Stakes, Low-rider",k35,0,b35,0,0,0}/*35*/,
{"CESAR1","","Cesar Vialpando",k36,1,b36,1,0,0}/*36*/,
{"DRUGS4","LA1FIN1","Reuniting the Families",k37,3,b37,3,0,0}/*37*/,
{"LA1FIN2","LA1FIN2","The Green Sabre",k38,1,b38,1,1,0}/*38*/,
{"BCRASH1","BCRASH1","Badlands",k39,4,b39,4,0,1}/*39*/,
{"CAT1","CAT_1","Local Liquor Store",k41,2,b41,2,0,1}/*41*/,
{"CAT2","CAT_2","Small Town Bank",k42,2,b42,2,0,1}/*42*/,
{"CAT3","CAT_3","Tanker Commander",k43,2,b43,2,0,1}/*43*/,
{"CAT4","CAT_4","Against All Odds",k44,2,b44,3,0,1}/*44*/,
{"TRUTH1","TRUTH_1","Body Harvest",k46,2,b46,2,0,1}/*46*/,
{"TRUTH2","TRUTH_2","Are you going to San Fierro?",k47,2,b47,4,0,1}/*47*/,
{"BCESAR4","BCESAR4","Wu Zi Mu",k48,0,b48,0,0,1}/*48*/,
{"GARAG1","GAR_1","Wear Flowers in your Hair",k49,1,b49,2,0,2}/*49*/,
{"DECON","GAR_2","Deconstruction",k50,2,b50,2,0,2}/*50*/,
{"SCRASH3","SCRA_1","555 WE TIP",k51,3,b51,3,0,2}/*51*/,
{"SCRASH2","SCRA_2","Snail Trail",k52,3,b52,3,0,2}/*52*/,
{"WUZI1","WUZI_1","Mountain Cloud Boys",k53,3,b53,3,0,2}/*53*/,
{"FARLIE4","FAR_4","Ran Fa Li",k54,2,b54,2,0,2}/*54*/,
{"DRIV6","FAR_5","Lure",k55,2,b55,2,0,2}/*55*/,
{"WUZI2","WUZI_2","Amphibious Assault",k56,3,b56,3,1,2}/*56*/,
{"WUZI5","WUZI_4","The Da Nang Thang",k57,2,b57,2,0,2}/*57*/,
{"SYN1","SYND_1","Photo Opportunity",k58,2,b58,2,0,2}/*58*/,
{"SYN2","SYND_2","Jizzy",k59,3,b59,3,0,2}/*59*/,
{"SYN3","SYND_3","Outrider",k60,3,b60,3,0,2}/*60*/,
{"SYND4","SYND_4","Ice Cold Killa",k61,3,b61,3,0,2}/*61*/,
{"SYN6","SYND_6","Toreno's Last Flight",k62,3,b62,4,0,2}/*62*/,
{"SYN7","SYND_7","Yay Ka-Boom-Boom",k63,3,b63,3,0,2}/*63*/,
{"SYN5","SYND_5","Pier 69",k64,5,b64,5,0,2}/*64*/,
{"DRIV2","FAR_2","T-Bone Mendez",k65,2,b65,2,0,2}/*65*/,
{"DRIV3","FAR_3","Mike Toreno",k66,3,b66,3,0,2}/*66*/,
{"STEAL1","STEAL_1","Zeroing In",k67,2,b67,2,0,2}/*67*/,
{"STEAL2","STEAL_2","Test Drive",k68,2,b68,2,0,2}/*68*/,
{"STEAL4","STEAL_4","Customs Fast Track",k69,3,b69,3,0,2}/*69*/,
{"STEAL5","STEAL_5","Puncture Wounds",k70,2,b70,2,0,2}/*70*/,
{"DSKOOL","24","Back to School",k71,0,b71,0,0,2}/*71*/,
{"ZERO1","ZERO_1","Air Raid",k72,0,b72,0,0,2}/*72*/,
{"ZERO2","ZERO_2","Supply Lines...",k73,0,b73,0,0,2}/*73*/,
{"ZERO4","ZERO_4","New Model Army",k74,0,b74,0,0,2}/*74*/,
{"TORENO1","DESERT1","Monster",k75,1,b75,1,0,2}/*75*/,
{"TORENO2","DESERT2","Highjack",k76,3,b76,3,0,2}/*76*/,
{"DES3","DESERT3","Interdiction",k77,3,b77,3,0,2}/*77*/,
{"DESERT4","DESERT4","Verdant Meadows",k78,0,b78,0,0,2}/*78*/,
{"DESERT6","DESERT6","N.O.E.",k79,2,b79,2,0,2}/*79*/,
{"DESERT9","DESERT9","Stowaway",k80,2,b80,2,0,2}/*80*/,
{"MAF4","DESERT8","Black Project",k81,3,b81,3,1,2}/*81*/,
{"DES10","DESER10","Green Goo",k82,2,b82,2,0,2}/*82*/,
{"DESERT5","DESERT5","Learning to Fly",k83,0,b83,0,0,2}/*83*/,
{"CASINO1","CASINO1","Fender Ketchup",k84,2,b84,2,0,3}/*84*/,
{"CASINO2","CASEEN2","Explosive Situation",k85,2,b85,2,0,3}/*85*/,
{"CASINO3","CASINO3","You've had your Chips",k86,3,b86,3,0,3}/*86*/,
{"CASINO7","CASINO7","Fish in a Barrel",k87,0,b87,0,0,3}/*87*/,
{"CASINO4","CASINO4","Don Peyote",k88,3,b88,3,0,3}/*88*/,
{"CASINO5","CASINO5","Intensive Care",k89,2,b89,2,0,3}/*89*/,
{"CASINO6","CASINO6","The Meat Business",k90,8,b90,8,0,3}/*90*/,
{"CASINO9","CASINO9","Freefall",k91,3,b91,3,0,3}/*91*/,
{"CASIN10","CASIN10","Saint Mark's Bistro",k92,2,b92,3,0,3}/*92*/,
{"VCRASH1","VCRASH1","Misappropriation",k93,4,b93,4,0,3}/*93*/,
{"VCR2","VCRASH2","High Noon",k94,1,b94,2,0,3}/*94*/,
{"DOC2","DOC_2","Madd Dogg",k95,2,b95,2,1,3}/*95*/,
{"HEIST1","HEIST_1","Architectural Espionage",k96,3,b96,3,0,3}/*96*/,
{"HEIST3","HEIST_3","Key to her Heart",k97,2,b97,2,1,3}/*97*/,
{"HEIST2","HEIST_2","Dam and Blast",k98,3,b98,3,1,3}/*98*/,
{"HEIST4","HEIST_4","Cop Wheels",k99,2,b99,2,0,3}/*99*/,
{"HEIST5","HEIST_5","Up, Up and Away!",k100,3,b100,3,0,3}/*100*/,
{"HEIST9","HEIST_9","Breaking the Bank at Caligula's",k101,4,b101,4,0,3}/*101*/,
{"MANSIO1","MAN_1","A Home In The Hills",k102,3,b102,3,0,3}/*102*/,
{"MANSIO2","MAN_2","Vertical Bird",k103,3,b103,3,0,3}/*103*/,
{"MANSIO3","MAN_3","Home Coming",k104,3,b104,3,0,4}/*104*/,
{"MANSON5","MAN_5","Cut Throat Business",k105,2,b105,3,0,4}/*105*/,
{"GROVE1","GROVE_1","Beat Down on B Dup",k106,3,b106,3,0,4}/*106*/,
{"GROVE2","GROVE_2","Grove 4 Life",k107,4,b107,4,0,4}/*107*/,
{"RIOT1","RIOT_1","Riot",k108,1,b108,1,0,4}/*108*/,
{"RIOT2","RIOT_2","Los Desperados",k109,3,b109,3,0,4}/*109*/,
{"FINALEA","","End Of The Line",k110,4,b110,5,0,4}/*110*/,
{"FINALEB","","End Of The Line",k111,2,b111,2,1,4}/*111*/,
{"FINALEC","RIOT_4","End Of The Line",k112,3,b112,3,0,4}/*112*/};
#define NMB 63
static const BEAT mb[NMB]={
{-1,-1,K_TASK,T_ESCAPE,C_DRIVE,0,0,566,102,1,0.0f,0.0f,0.f,0.0f,"Ryder","Arkam\xfdzda Ballas var, onlar\xfd evime g\xf6t\xfcremeyiz!","Pe\xfeindeki Ballas arabas\xfdn\xfd atlat: aran\xfd iyice a\xe7.","Kimse kalmad\xfd, \xfeimdi eve.","",0},
{-1,-1,K_TASK,T_STOP,C_ANY,0,0,105,0,0,0.0f,0.0f,0.f,200.0f,"Sweet","Boyam\xfdz bitiyor, bizim \xe7ocuk yolda yenisini verecek.","Grove \xfcyesinin yan\xfdnda dur ve yeni boyalar\xfd al.","Boyalar tamam, Ballas duvarlar\xfdna devam.","",0},
{-1,-1,K_TASK,T_STOP,C_ANY,'A',0,106,0,0,0.0f,0.0f,0.f,130.0f,"Ryder","Torbac\xfdn\xfdn evine haz\xfdrl\xfdks\xfdz girmeyelim.","Grove \xfcyesinin yan\xfdna git ve \xe7""elik yele\xf0i al.","Yelek sende, \xfeimdi torbac\xfdn\xfdn evine.","",0},
{-1,-1,K_TASK,T_STOP,C_ANY,'Z',0,0,0,0,1941.0f,-1773.0f,0.f,0.0f,"Sweet","Depo bo\xfe. Bu a\xe7l\xfdkla bir de arabay\xfd itmeyelim.","\xd6nce Idlewood benzinli\xf0ine u\xf0ra ve arabay\xfd durdur.","Depo doldu. Big Smoke h\xe2l\xe2 a\xe7.","",0},
{-1,-1,K_TASK,T_CHASE,C_DRIVE,0,0,566,102,1,0.0f,0.0f,0.f,45.0f,"Big Smoke","Silah sesini Ballas da duymu\xfe, geliyorlar!","45 saniye dayan ya da Ballas arabas\xfdn\xfd patlat.","At\xfd\xfe dersi i\xfe""e yarad\xfd. \xdeimdi eve.","",0},
{-1,-1,K_TASK,T_TAIL,C_DRIVE,0,0,492,107,30,0.0f,0.0f,0.f,0.0f,"Sweet","G\xf6zc\xfcm\xfcz Ballas'\xfdn yerini biliyor, arabas\xfdn\xfd takip et.","G\xf6zc\xfcn\xfcn arabas\xfdn\xfd 30 saniye takip et: \xe7""arpma, uzakla\xfema.","Yeri \xf6\xf0rendik. \xdeimdi Ballas d\xfc\xfe\xfcns\xfcn.","G\xf6zc\xfcy\xfc kaybettik, yolu kendimiz buluruz.",0},
{-1,-1,K_TASK,T_STOP,C_ANY,0,0,0,0,0,2485.0f,-1668.0f,0.f,0.0f,"Sweet","Cesar beklesin, \xf6nce mahalle arabay\xfd g\xf6rs\xfcn.","Al\xe7""ak arabay\xfd Grove Street'e g\xf6t\xfcr ve durdur.","B\xfct\xfcn mahalle arabaya hayran kald\xfd.","",0},
{-1,-1,K_TASK,T_COL,C_DRIVE,0,0,325,4,0,0.0f,0.0f,0.f,0.8f,"Sweet","Cenazeye eli bo\xfe gidilmez.","Yoldaki 4 \xe7i\xe7""ek demetini al.","\xc7i\xe7""ekler tamam, \xfeimdi mezarl\xfd\xf0""a.","\xc7i\xe7""ekler kald\xfd, vakit yok.",0},
{-1,-1,K_TASK,T_HUNT,C_DRIVE,0,0,566,102,100,0.0f,0.0f,0.f,0.0f,"Tenpenny","Ballas g\xf6zc\xfcs\xfc Glen Park'a haber g\xf6t\xfcr\xfcyor. Yeti\xfemesin!","Ballas g\xf6zc\xfcs\xfcn\xfcn arabas\xfdna \xe7""arp ve onu durdur.","G\xf6zc\xfc durdu, Glen Park'\xfdn haberi yok.","G\xf6zc\xfc ka\xe7t\xfd, Glen Park seni bekliyor.",0},
{-1,-1,K_TASK,T_THUGS,C_ANY,0,0,103,22,3,0.0f,0.0f,0.f,0.0f,"\xddPUCU","Glen Park'\xfdn n\xf6""bet\xe7ileri seni g\xf6rd\xfc!","3 Ballas n\xf6""bet\xe7isini yere ser.","N\xf6""bet\xe7iler yok, \xfeimdi b\xf6lgeyi ele ge\xe7ir.","",0},
{-1,-1,K_TASK,T_CHASE,C_DRIVE,0,0,467,108,1,0.0f,0.0f,0.f,45.0f,"Tenpenny","Vagos molotoflar\xfd ald\xfd\xf0\xfdn\xfd g\xf6rd\xfc. Oyalanma.","45 saniye dayan ya da Vagos arabas\xfdn\xfd patlat.","Pe\xfein temiz, \xfeimdi \xe7""ete evine.","",0},
{-1,-1,K_TASK,T_HUNT,C_DRIVE,0,0,405,111,100,0.0f,0.0f,0.f,0.0f,"Pulaski","Rus kurye bulu\xfeman\xfdn yerini biliyor.","Rus kuryenin arabas\xfdna \xe7""arp ve onu durdur.","Kurye konu\xfetu: bulu\xfema limandaki depoda.","Kurye ka\xe7t\xfd ama y\xf6n\xfc belli: limandaki depo.",0},
{-1,-1,K_TASK,T_STOP,C_ANY,0,0,106,0,0,0.0f,0.0f,0.f,200.0f,"Ryder","Deponun anahtar\xfd bizim \xe7ocukta, \xf6nce onu alal\xfdm.","Grove \xfcyesinin yan\xfdnda dur ve deponun anahtar\xfdn\xfd al.","Anahtar sende, \xfeimdi depoya.","",0},
{-1,-1,K_TASK,T_CHASE,C_DRIVE,0,0,467,109,1,0.0f,0.0f,0.f,45.0f,"Ryder","Vagos sand\xfdklar\xfd geri istiyor!","45 saniye dayan ya da Vagos arabas\xfdn\xfd patlat.","Sand\xfdklar bizde kald\xfd.","",0},
{-1,-1,K_TASK,T_STOP,C_ANY,0,0,287,0,0,0.0f,0.0f,0.f,200.0f,"Ryder","Bir asker bize deponun plan\xfdn\xfd satacak.","Askerin yan\xfdnda dur ve deponun plan\xfdn\xfd al.","Plan belli: \xf6nce \xf6n kap\xfd, sonra depo kap\xfds\xfd.","",0},
{-1,-1,K_TASK,T_STOP,C_ANY,0,0,13,0,0,0.0f,0.0f,0.f,200.0f,"OG Loc","Bir hayran\xfdm yolda bekliyor, onu k\xfdramam!","K\xfdz\xfdn yan\xfdnda dur, OG Loc imza versin.","K\xfdz, OG Loc'u ba\xfekas\xfd sanm\xfd\xfe.","",0},
{-1,-1,K_TASK,T_STOP,C_ANY,0,0,0,0,0,2404.0f,-1891.0f,0.f,0.0f,"Big Smoke","Toplant\xfdya a\xe7 gidilmez. \xd6nce Cluckin' Bell!","Willowfield'daki Cluckin' Bell'in \xf6n\xfcnde dur.","Big Smoke sipari\xfeini ald\xfd. Yine iki ki\xfeilik.","",0},
{-1,-1,K_TASK,T_COL,C_DRIVE,'A',0,1242,3,0,0.0f,0.0f,0.f,0.8f,"Big Smoke","Vagos silahl\xfd. Yelekleri yolda b\xfdrakt\xfdrd\xfdm.","Yoldaki 3 \xe7""elik yele\xf0i al.","Yelekler tamam, \xfeimdi istasyona.","Yeleksiz de olur... umar\xfdm.",0},
{-1,-1,K_TASK,T_ESCAPE,C_DRIVE,0,0,405,111,1,0.0f,0.0f,0.f,0.0f,"Big Smoke","Ruslar bizi izliyor, bulu\xfemaya kadar gelmesinler.","Pe\xfeindeki Rus arabas\xfdn\xfd atlat: aran\xfd iyice a\xe7.","\xddzimizi kaybettiler.","",0},
{-1,-1,K_TASK,T_ESCAPE,C_DRIVE,0,0,439,18,1,0.0f,0.0f,0.f,0.0f,"OG Loc","Partinin sahibi minib\xfcs\xfcn\xfcn pe\xfeine d\xfc\xfet\xfc!","Pe\xfeindeki arabay\xfd atlat: aran\xfd iyice a\xe7.","Parti bitti, m\xfczik bizde.","",0},
{-1,-1,K_TASK,T_STOP,C_ANY,0,0,14,0,0,0.0f,0.0f,0.f,200.0f,"OG Loc","Madd Dogg'un eski bah\xe7\xfdvan\xfd evi iyi bilir.","Bah\xe7\xfdvan\xfdn yan\xfdnda dur ve evin plan\xfdn\xfd al.","Arka kap\xfd hep a\xe7\xfdkm\xfd\xfe.","",0},
{-1,-1,K_TASK,T_THUGS,C_ANY,0,0,103,32,3,0.0f,0.0f,0.f,0.0f,"Sweet","Arka sokaktan da geliyorlar!","Arka sokaktan gelen 3 Ballas \xfcyesini yere ser.","Arka sokak temiz.","",0},
{-1,-1,K_TASK,T_TAIL,C_DRIVE,0,0,492,107,30,0.0f,0.0f,0.f,0.0f,"Sweet","Di\xf0""er Grove arabas\xfd \xf6nden gidiyor, ondan kopma.","Grove arabas\xfdn\xfd 30 saniye takip et: \xe7""arpma, uzakla\xfema.","Konvoy yolda, s\xfdradaki yer motel.","Konvoy da\xf0\xfdld\xfd, motelde bulu\xfeuruz.",0},
{-1,-1,K_TASK,T_STOP,C_ANY,0,0,161,0,0,0.0f,0.0f,0.f,170.0f,"Tenpenny","Muhbirin kul\xfc""besini g\xf6ren bir oduncu var.","Oduncunun yan\xfdnda dur ve kul\xfc""beyi sor.","Kul\xfc""be da\xf0\xfdn tepesinde, etraf\xfd ajan dolu.","",0},
{-1,-1,K_TASK,T_ESCAPE,C_DRIVE,0,0,599,283,1,0.0f,0.0f,0.f,0.0f,"Catalina","\xde""erif pe\xfeimizde, sak\xfdn evime g\xf6t\xfcrme!","Pe\xfeindeki \xfe""erif arabas\xfdn\xfd atlat: aran\xfd iyice a\xe7.","Catalina ilk kez susuyor.","",0},
{-1,-1,K_TASK,T_STOP,C_ANY,0,0,0,0,0,0.0f,0.0f,0.f,230.0f,"Catalina","Dorse sallan\xfdyor! Kenara \xe7""ek de bir bak.","\xdd\xfe""aretli yerde tankeri durdur ve dorseyi kontrol et.","Dorse sa\xf0lam, yola devam.","",0},
{-1,-1,K_TASK,T_STOP,C_ANY,0,0,158,0,0,0.0f,0.0f,0.f,200.0f,"The Truth","\xc7iftli\xf0in eski bek\xe7isi \xe7itin a\xe7\xfdk yerini biliyor, dostum.","Ya\xfel\xfd \xe7ift\xe7inin yan\xfdnda dur ve yolu sor.","Bi\xe7""erd\xf6ver arka tarladaym\xfd\xfe.","",0},
{-1,-1,K_TASK,T_STOP,C_ANY,0,0,0,0,0,0.0f,0.0f,0.f,230.0f,"The Truth","Motor k\xfdzd\xfd, dostum. Karavan biraz nefes als\xfdn.","\xdd\xfe""aretli yerde karavan\xfd durdur, motor so\xf0usun.","Motor da rahatlad\xfd, evren de.","",0},
{-1,-1,K_TASK,T_THUGS,C_ANY,0,0,260,5,3,0.0f,0.0f,0.f,0.0f,"\xddPUCU","\xdd\xfe\xe7iler \xfe""antiyeye yabanc\xfd sokmuyor!","Kar\xfe\xfdna \xe7\xfdkan 3 i\xfe\xe7iyi yere ser.","Yol a\xe7\xfdld\xfd, s\xfdra kul\xfc""belerde.","",0},
{-1,-1,K_TASK,T_STOP,C_ANY,0,0,189,0,0,0.0f,0.0f,0.f,180.0f,"\xddPUCU","Molaya \xe7\xfdkan bir vale otelin d\xfczenini biliyor.","Valenin yan\xfdnda dur ve otelin d\xfczenini sor.","Valeler arabalar\xfd yer alt\xfd otopark\xfdna g\xf6t\xfcr\xfcyormu\xfe.","",0},
{-1,-1,K_TASK,T_TAIL,C_DRIVE,0,0,445,118,30,0.0f,0.0f,0.f,0.0f,"Woozie","\xd6nc\xfc arabam\xfdz yolu biliyor, onu takip et.","\xd6nc\xfc arabay\xfd 30 saniye takip et: \xe7""arpma, uzakla\xfema.","Yol temiz, toplant\xfdya devam.","\xd6nc\xfcy\xfc kaybettik. Ben zaten g\xf6rmemi\xfetim.",0},
{-1,-1,K_TASK,T_HUNT,C_DRIVE,0,0,475,122,100,0.0f,0.0f,0.f,0.0f,"Woozie","Da Nang Boys arabam\xfdz\xfdn pe\xfeinde, g\xf6zc\xfcleri yolda.","Da Nang g\xf6zc\xfcs\xfcn\xfcn arabas\xfdna \xe7""arp ve onu durdur.","G\xf6zc\xfc durdu, araba seni bekliyor.","G\xf6zc\xfc ka\xe7t\xfd, otoparkta dikkatli ol.",0},
{-1,-1,K_TASK,T_HONK,C_DRIVE,0,0,3,0,0,0.0f,0.0f,0.f,0.0f,"Woozie","Motorcular as\xfdl arabay\xfd de\xf0il seni fark etmeli.","3 kez korna \xe7""al ve motorcular\xfdn dikkatini \xe7""ek.","Dikkatleri sende. \xdeimdi k\xfdrsala s\xfcr!","",0},
{-1,-1,K_TASK,T_STOP,C_DRIVE,0,0,0,0,60,0.0f,0.0f,0.f,240.0f,"Woozie","Dinleme cihaz\xfd \xe7ok hassas, sarsma.","Cihaz\xfd i\xfe""aretli yere \xe7""arpmadan g\xf6t\xfcr ve dur.","Cihaz sa\xf0lam, \xfeimdi limana.","Cihaz \xe7izildi ama h\xe2l\xe2 \xe7""al\xfd\xfe\xfdyor.",0},
{-1,-1,K_TASK,T_STOP,C_ANY,0,0,98,0,0,0.0f,0.0f,0.f,200.0f,"Cesar","Makinede film yok karde\xfe! Foto\xf0raf\xe7\xfd yolda bekliyor.","Foto\xf0raf\xe7\xfdn\xfdn yan\xfdnda dur ve film al.","Film tamam, \xfeimdi Angel Pine.","",0},
{-1,-1,K_TASK,T_CHASE,C_DRIVE,0,0,575,249,1,0.0f,0.0f,0.f,45.0f,"Jizzy","Rakibimin adamlar\xfd pe\xfeinde, kul\xfc""b\xfcme getirme!","45 saniye dayan ya da pe\xfeindeki arabay\xfd patlat.","Pe\xfein temiz, kul\xfc""be gel.","",0},
{-1,-1,K_TASK,T_COL,C_DRIVE,'A',0,1242,3,0,0.0f,0.0f,0.f,0.8f,"T-Bone","Barikatlar sa\xf0lam. Yola sana yelek b\xfdrakt\xfdrd\xfdm.","Yoldaki 3 \xe7""elik yele\xf0i al.","Yelekler tamam, minib\xfcse yeti\xfe.","Yeleksiz gidiyorsun demek.",0},
{-1,-1,K_TASK,T_THUGS,C_ANY,0,0,163,3,2,0.0f,0.0f,0.f,0.0f,"\xddPUCU","Kap\xfd""daki korumalar seni tan\xfd""d\xfd!","2 korumay\xfd yere ser.","Kap\xfd temiz, \xe7""at\xfd""dan girebilirsin.","",0},
{-1,-1,K_TASK,T_HUNT,C_DRIVE,0,0,482,174,100,0.0f,0.0f,0.f,0.0f,"Woozie","Laboratuvara malzeme ta\xfe\xfdyan minib\xfcs yolda.","Malzeme minib\xfcs\xfcne \xe7""arp ve onu durdur.","Malzeme gitmedi, s\xfdra laboratuvarda.","Minib\xfcs ka\xe7t\xfd, laboratuvar yine de patlayacak.",0},
{-1,-1,K_TASK,T_STOP,C_ANY,0,0,276,0,0,0.0f,0.0f,0.f,220.0f,"Toreno","T-Bone iyi g\xf6r\xfcnm\xfcyor, bir sa\xf0l\xfdk\xe7\xfd ayarlad\xfdm.","Sa\xf0l\xfdk g\xf6revlisinin yan\xfdnda dur, T-Bone'a baks\xfdn.","T-Bone: \"Sadece bir \xe7izik.\"","",0},
{-1,-1,K_TASK,T_ESCAPE,C_DRIVE,0,0,602,98,1,0.0f,0.0f,0.f,0.0f,"Cesar","Araban\xfdn sahibi pe\xfeinde karde\xfe!","Pe\xfeindeki arabay\xfd atlat: aran\xfd iyice a\xe7.","Sahibi vazge\xe7ti, garaja gel.","",0},
{-1,-1,K_TASK,T_STOP,C_ANY,0,0,147,0,0,0.0f,0.0f,0.f,180.0f,"Cesar","Galerideki adam\xfdm\xfdz alarm\xfd kapatacak.","Galeri \xe7""al\xfd\xfe""an\xfdn\xfdn yan\xfdnda dur ve onunla konu\xfe.","Alarm kapand\xfd, arabalar bizi bekliyor.","",0},
{-1,-1,K_TASK,T_STOP,C_ANY,0,0,153,0,0,0.0f,0.0f,0.f,200.0f,"Cesar","Vincin anahtar\xfdn\xfd bir liman i\xfe\xe7isi sat\xfdyor.","Liman i\xfe\xe7isinin yan\xfdnda dur ve vincin anahtar\xfdn\xfd al.","Anahtar tamam, \xfeimdi limana.","",0},
{-1,-1,K_TASK,T_STOP,C_ANY,0,0,50,0,0,0.0f,0.0f,0.f,220.0f,"Cesar","Bu plakayla garaja giremezsin karde\xfe.","Tamircinin yan\xfdnda dur, plakay\xfd de\xf0i\xfetirsin.","Plaka yeni, araba tan\xfdnmaz h\xe2lde.","",0},
{-1,-1,K_TASK,T_STOP,C_ANY,0,0,0,0,0,0.0f,0.0f,0.f,230.0f,"Cesar","B\xf6yle t\xfdrlara takip cihaz\xfd koyarlar karde\xfe.","\xdd\xfe""aretli yerde t\xfdr\xfd durdur ve takip cihaz\xfdn\xfd s\xf6k.","Cihaz s\xf6k\xfcld\xfc, izimizi bulamazlar.","",0},
{-1,-1,K_TASK,T_HUNT,C_DRIVE,0,0,490,286,100,0.0f,0.0f,0.f,0.0f,"Toreno","Bir ajan o tepeyi bildirmeye gidiyor. Durdur.","Ajan\xfdn arabas\xfdna \xe7""arp ve onu durdur.","Ajan sustu, tepeye \xe7\xfdk.","Ajan ka\xe7t\xfd, tepede kalabal\xfdk olacak.",0},
{-1,-1,K_TASK,T_TAIL,C_DRIVE,0,0,422,153,30,0.0f,0.0f,0.f,0.0f,"Woozie","Ocakta \xe7""al\xfd\xfe""an bir adam sana yolu g\xf6sterecek.","\xdd\xfe\xe7inin kamyonetini 30 saniye takip et: \xe7""arpma, uzakla\xfema.","Yolu \xf6\xf0rendin, ocak ileride.","\xdd\xfe\xe7iyi kaybettin, oca\xf0\xfd haritadan bul.",0},
{-1,-1,K_TASK,T_HUNT,C_DRIVE,0,0,482,112,100,0.0f,0.0f,0.f,0.0f,"Woozie","Sahte fi\xfeleri ta\xfe\xfdyan minib\xfcs yolda.","Sahte fi\xfe minib\xfcs\xfcne \xe7""arp ve onu durdur.","Bu fi\xfeler kumarhaneye giremeyecek.","Minib\xfcs ka\xe7t\xfd, fabrikay\xfd susturmak \xfe""art.",0},
{-1,-1,K_TASK,T_STOP,C_ANY,0,0,159,0,0,0.0f,0.0f,0.f,200.0f,"Rosenberg","Onlar\xfd en son \xe7\xf6lde bir ihtiyar g\xf6rm\xfc\xfe.","Ya\xfel\xfd adam\xfdn yan\xfdnda dur, Paul ile Maccer'\xfd sor.","\xc7\xf6lde ba\xf0\xfdra \xe7""a\xf0\xfdra dola\xfe\xfdyorlarm\xfd\xfe.","",0},
{-1,-1,K_TASK,T_STOP,C_ANY,0,0,275,0,0,0.0f,0.0f,0.f,180.0f,"Woozie","Bir sa\xf0l\xfdk\xe7\xfd hastanede garip adamlar g\xf6rm\xfc\xfe.","Sa\xf0l\xfdk g\xf6revlisinin yan\xfdnda dur ve Johnny'yi sor.","Johnny'nin yan\xfdndan ayr\xfdlm\xfdyorlarm\xfd\xfe.","",0},
{-1,-1,K_TASK,T_STOP,C_ANY,0,0,0,0,0,0.0f,0.0f,0.f,200.0f,"Rosenberg","Midem bulan\xfdyor, kenara \xe7""ek!","\xdd\xfe""aretli yerde dur, Rosenberg hava als\xfdn.","Rosenberg: \"L\xfctfen etten bahsetmeyin.\"","",0},
{-1,-1,K_TASK,T_STOP,C_ANY,0,0,61,0,0,0.0f,0.0f,0.f,220.0f,"Salvatore","Bir pilot hangar\xfdn anahtar\xfdn\xfd sat\xfdyor.","Pilotun yan\xfdnda dur ve hangar\xfdn anahtar\xfdn\xfd al.","Anahtar sende, u\xe7""ak hangarda.","",0},
{-1,-1,K_TASK,T_ESCAPE,C_DRIVE,0,0,445,111,1,0.0f,0.0f,0.f,0.0f,"Salvatore","Forelli'nin adamlar\xfd seni izliyor.","Pe\xfeindeki arabay\xfd atlat: aran\xfd iyice a\xe7.","Kimse g\xf6rmedi, \xfeimdi havaalan\xfdna.","",0},
{-1,-1,K_TASK,T_STOP,C_ANY,0,0,98,0,0,0.0f,0.0f,0.f,200.0f,"Woozie","Film \xf6nce bas\xfdlmal\xfd, foto\xf0raf\xe7\xfdm yolda.","Foto\xf0raf\xe7\xfdn\xfdn yan\xfdnda dur ve filmi bast\xfdr.","Planlar net \xe7\xfdkt\xfd. \xdeimdi Four Dragons'a.","",0},
{-1,-1,K_TASK,T_STOP,C_ANY,0,0,171,0,0,0.0f,0.0f,0.f,180.0f,"Woozie","Eski bir krupiye kart\xfd kimin ta\xfe\xfd""d\xfd\xf0\xfdn\xfd biliyor.","Krupiyenin yan\xfdnda dur ve kart\xfd sor.","Kart bir kad\xfdn krupiyedeymi\xfe.","",0},
{-1,-1,K_TASK,T_STOP,C_DRIVE,0,0,0,0,50,0.0f,0.0f,0.f,240.0f,"Woozie","Patlay\xfd""c\xfdlar bagajda, sak\xfdn \xe7""arpma.","Patlay\xfd""c\xfdlar\xfd i\xfe""aretli yere \xe7""arpmadan g\xf6t\xfcr ve dur.","Patlay\xfd""c\xfdlar sa\xf0lam, \xfeimdi havaalan\xfdna.","\xde""ans\xfdm\xfdz varm\xfd\xfe, patlamad\xfdlar.",0},
{-1,-1,K_TASK,T_STOP,C_ANY,0,0,0,0,0,2404.0f,-1891.0f,0.f,0.0f,"Sweet","Hapiste tek hayalim Cluckin' Bell'di.","Willowfield'daki Cluckin' Bell'in \xf6n\xfcnde dur.","Sweet: \"\xd6zg\xfcrl\xfc\xf0\xfcn tad\xfd bu.\"","",0},
{-1,-1,K_TASK,T_STOP,C_ANY,0,0,217,0,0,0.0f,0.0f,0.f,200.0f,"Madd Dogg","Klibe bu k\xfdyafetle \xe7\xfdkamam, terzim yolda.","Terzinin yan\xfdnda dur, Madd Dogg kost\xfcm\xfcn\xfc als\xfdn.","Madd Dogg haz\xfdr, kamera da haz\xfdr.","",0},
{-1,-1,K_TASK,T_HUNT,C_DRIVE,0,0,566,103,100,0.0f,0.0f,0.f,0.0f,"Sweet","B Dup'\xfdn g\xf6zc\xfcs\xfc haber vermeye gidiyor!","B Dup'\xfdn g\xf6zc\xfcs\xfcne \xe7""arp ve arabas\xfdn\xfd durdur.","B Dup hi\xe7""bir \xfe""ey bilmiyor.","B Dup geldi\xf0imizi biliyor.",0},
{-1,-1,K_TASK,T_CHASE,C_DRIVE,0,0,566,102,1,0.0f,0.0f,0.f,45.0f,"Sweet","Ballas geldi\xf0imizi \xf6\xf0renmi\xfe!","45 saniye dayan ya da Ballas arabas\xfdn\xfd patlat.","\xdeimdi Idlewood'u geri alal\xfdm.","",0},
{-1,-1,K_TASK,T_HUNT,C_DRIVE,0,0,413,30,100,0.0f,0.0f,0.f,0.0f,"Sweet","Ya\xf0mac\xfdlar mahallenin e\xfeyalar\xfdn\xfd ka\xe7\xfdr\xfdyor!","Ya\xf0mac\xfdlar\xfdn minib\xfcs\xfcne \xe7""arp ve onu durdur.","E\xfeyalar mahallede kald\xfd.","Ka\xe7t\xfdlar. \xd6nce eve d\xf6nelim.",0},
{-1,-1,K_TASK,T_STOP,C_ANY,'A',0,105,0,0,0.0f,0.0f,0.f,180.0f,"Cesar","Karde\xfe, Vagos a\xf0\xfdr silahl\xfd. Bizimki sana yelek getirdi.","Grove \xfcyesinin yan\xfdnda dur ve \xe7""elik yele\xf0i al.","Yelek tamam, istasyonda bulu\xfe""al\xfdm.","",0},
{-1,-1,K_TASK,T_CHASE,C_DRIVE,0,0,566,104,1,0.0f,0.0f,0.f,50.0f,"Sweet","Big Smoke geldi\xf0imizi biliyor, adamlar\xfdn\xfd yollam\xfd\xfe!","50 saniye dayan ya da Ballas arabas\xfdn\xfd patlat.","S\xfdra Big Smoke'ta.","",0}};
#define NGATE 64
static const GATE gates[NGATE]={
{1,0,12580,16,0,2473.0f,-1692.0f,{0xbc,0x00,0x09,0x49,0x4e,0x54,0x32,0x5f}},
{2,1,8007,20,0,2338.7f,-1500.3f,{0x8a,0x01,0x06,0xd7,0x2b,0x12,0x45,0x06}},
{3,2,7963,16,0,2171.0f,-1676.0f,{0xbc,0x00,0x09,0x53,0x57,0x31,0x42,0x5f}},
{4,3,3454,20,0,2404.1f,-1891.5f,{0x8a,0x01,0x06,0x9a,0x41,0x16,0x45,0x06}},
{5,4,17340,16,0,2066.5f,-1695.4f,{0xbc,0x00,0x09,0x53,0x57,0x45,0x32,0x5f}},
{6,5,22329,15,0,2075.0f,-1831.0f,{0xbb,0x00,0x09,0x53,0x57,0x45,0x34,0x5f}},
{8,6,7536,16,0,1793.1f,-1904.3f,{0xbc,0x00,0x09,0x53,0x36,0x5f,0x30,0x33}},
{9,7,10189,16,0,799.0f,-1074.0f,{0xbc,0x00,0x09,0x54,0x57,0x41,0x52,0x36}},
{10,8,2514,16,0,1968.0f,-1157.0f,{0xbc,0x00,0x09,0x43,0x4d,0x32,0x5f,0x33}},
{10,9,2809,16,0,1968.0f,-1157.0f,{0xbc,0x00,0x09,0x43,0x4d,0x32,0x5f,0x35}},
{11,10,2012,16,0,2351.9f,-1170.8f,{0xbc,0x00,0x09,0x43,0x52,0x41,0x31,0x5f}},
{12,11,894,20,0,2247.6f,-2202.1f,{0x8a,0x01,0x06,0x39,0x7a,0x0c,0x45,0x06}},
{13,12,25559,16,0,2742.0f,-2008.0f,{0xbb,0x00,0x09,0x47,0x55,0x4e,0x53,0x31}},
{14,13,16351,16,0,2451.0f,-1661.0f,{0xbc,0x00,0x09,0x52,0x59,0x44,0x33,0x31}},
{15,14,4604,20,0,2699.3f,-2395.0f,{0x8a,0x01,0x06,0xb1,0xb4,0x28,0x45,0x06}},
{16,15,21186,16,0,783.0f,-1630.0f,{0xbc,0x00,0x09,0x53,0x4d,0x4b,0x31,0x5f}},
{17,16,2336,14,0,0.0f,0.0f,{0x8a,0x01,0x02,0xb4,0x6b,0x02,0xb8,0x6b}},
{17,16,2806,16,0,0.0f,0.0f,{0xbc,0x00,0x09,0x53,0x4d,0x4b,0x32,0x5f}},
{18,17,1602,16,0,1783.2f,-1933.1f,{0xbc,0x00,0x09,0x53,0x4d,0x4b,0x33,0x5f}},
{19,18,1300,16,0,1722.6f,-1597.9f,{0xbc,0x00,0x09,0x44,0x47,0x53,0x31,0x5f}},
{20,19,5897,16,0,0.0f,0.0f,{0xbc,0x00,0x09,0x4d,0x55,0x53,0x31,0x5f}},
{21,20,689,16,0,1298.7f,-795.6f,{0xbc,0x00,0x09,0x53,0x54,0x50,0x32,0x5f}},
{23,21,13403,7,0,0.0f,0.0f,{0x50,0x00,0x01,0xee,0xbf,0xff,0xff,0xd6}},
{26,22,1897,20,0,2256.2f,-1146.9f,{0x8a,0x01,0x06,0xd3,0x03,0x0d,0x45,0x06}},
{28,23,4065,14,0,0.0f,0.0f,{0x8a,0x01,0x03,0x5f,0x00,0x03,0x60,0x00}},
{29,24,18162,14,0,867.0f,-30.0f,{0x8a,0x01,0x02,0xe8,0x07,0x02,0x00,0x08}},
{31,25,7925,16,0,0.0f,0.0f,{0xbb,0x00,0x09,0x43,0x41,0x54,0x33,0x5f}},
{33,26,745,16,0,-1047.0f,-1347.0f,{0xbc,0x00,0x09,0x54,0x52,0x55,0x31,0x5f}},
{34,27,9456,16,0,-2031.3f,178.5f,{0xbc,0x00,0x09,0x54,0x52,0x55,0x32,0x5f}},
{37,28,5210,16,0,0.0f,0.0f,{0xbb,0x00,0x09,0x47,0x41,0x52,0x32,0x5f}},
{38,29,620,16,0,-1748.0f,909.0f,{0xbb,0x00,0x09,0x56,0x41,0x4c,0x5f,0x35}},
{40,30,2760,16,0,0.0f,0.0f,{0xbb,0x00,0x09,0x57,0x5a,0x31,0x5f,0x31}},
{41,31,592,16,0,-1409.0f,-303.0f,{0xbc,0x00,0x09,0x46,0x34,0x5f,0x54,0x30}},
{42,32,996,20,0,-1963.8f,-2441.5f,{0x8a,0x01,0x06,0xe1,0x7a,0xf5,0xc4,0x06}},
{43,33,613,20,0,-1642.0f,1309.2f,{0x8a,0x01,0x06,0xd9,0x3f,0xcd,0xc4,0x06}},
{45,34,7926,16,0,-2110.0f,-2420.0f,{0xbb,0x00,0x09,0x53,0x59,0x4e,0x31,0x5f}},
{46,35,31268,16,0,-2623.0f,1410.0f,{0xbc,0x00,0x09,0x53,0x59,0x4e,0x32,0x5f}},
{47,36,2621,14,0,0.0f,0.0f,{0x8a,0x01,0x03,0x2a,0x00,0x03,0x2b,0x00}},
{48,37,3356,20,0,-2661.9f,1424.3f,{0x8a,0x01,0x06,0xca,0x5e,0x26,0xc5,0x06}},
{50,38,2695,16,0,-1688.0f,1035.0f,{0xbc,0x00,0x09,0x53,0x59,0x4e,0x37,0x5f}},
{53,39,11043,14,0,-2623.0f,1410.0f,{0x8a,0x01,0x03,0x3b,0x00,0x03,0x3c,0x00}},
{54,40,6070,16,0,-2031.0f,178.0f,{0xbc,0x00,0x09,0x53,0x54,0x4c,0x31,0x5f}},
{55,41,1171,16,0,-1632.0f,1207.0f,{0xbb,0x00,0x09,0x53,0x54,0x45,0x32,0x5f}},
{56,42,3022,20,0,-1585.6f,90.4f,{0x8a,0x01,0x06,0x2a,0x34,0xc6,0xc4,0x06}},
{57,43,2786,7,0,-2026.9f,179.1f,{0x50,0x00,0x01,0x49,0xeb,0xff,0xff,0xd6}},
{63,44,8259,20,0,-2016.5f,157.7f,{0x8a,0x01,0x06,0x00,0x10,0xfc,0xc4,0x06}},
{64,45,3349,23,0,-429.0f,2226.0f,{0xa5,0x00,0x05,0xd7,0x01,0x06,0xac,0x44}},
{72,46,977,20,0,811.2f,844.0f,{0x8a,0x01,0x06,0xa1,0xcb,0x4a,0x44,0x06}},
{73,47,2910,7,1,1057.0f,2089.0f,{0xb4,0x01,0x02,0x08,0x00,0x04,0x01,0xba}},
{75,48,5016,7,1,-735.0f,2398.0f,{0xb4,0x01,0x02,0x08,0x00,0x04,0x01,0xd6}},
{76,49,576,16,0,1604.2f,1838.8f,{0xbc,0x00,0x09,0x43,0x41,0x53,0x35,0x5f}},
{77,50,713,14,0,967.0f,2161.0f,{0xaa,0x05,0x0b,0x6e,0x01,0x09,0x43,0x41}},
{78,51,586,16,0,1707.8f,1606.6f,{0xbc,0x00,0x09,0x43,0x41,0x53,0x39,0x5f}},
{79,52,4237,16,0,1707.8f,1606.6f,{0xbc,0x00,0x09,0x43,0x4d,0x31,0x30,0x5f}},
{83,53,21489,20,0,1918.6f,958.3f,{0x8a,0x01,0x06,0xe2,0xd2,0xef,0x44,0x06}},
{84,54,2364,16,0,2169.0f,1662.0f,{0xbb,0x00,0x09,0x48,0x45,0x49,0x33,0x5f}},
{85,55,474,16,0,1717.0f,1602.0f,{0xbb,0x00,0x09,0x48,0x45,0x49,0x32,0x5f}},
{91,56,2157,16,0,0.0f,0.0f,{0xbc,0x00,0x09,0x4d,0x41,0x4e,0x33,0x5f}},
{92,57,1334,16,0,-12.0f,-1117.0f,{0xbc,0x00,0x09,0x4d,0x41,0x4e,0x35,0x5f}},
{93,58,4262,16,0,1968.0f,-1157.0f,{0xbc,0x00,0x09,0x47,0x4d,0x31,0x5f,0x31}},
{94,59,1884,16,0,2002.0f,-1613.0f,{0xbc,0x00,0x09,0x47,0x52,0x32,0x5f,0x30}},
{95,60,1705,7,0,2505.0f,-1670.0f,{0x50,0x00,0x01,0xa8,0xf3,0xff,0xff,0xd6}},
{96,61,2673,20,0,1774.9f,-1974.9f,{0x8a,0x01,0x06,0xcd,0xdc,0xdd,0x44,0x06}},
{97,62,1591,20,0,2507.8f,-1309.2f,{0x8a,0x01,0x06,0x1f,0xbd,0x1c,0x45,0x06}}};
#define NEDIT 158
static const EDIT edits[NEDIT]={
{0,2431,3,{0x05,0x9c,0x01},{0x05,0x36,0x02},0},
{0,2478,3,{0x05,0x9c,0x01},{0x05,0x36,0x02},0},
{0,2620,3,{0x05,0x9c,0x01},{0x05,0x36,0x02},0},
{0,18333,3,{0x05,0x9c,0x01},{0x05,0x36,0x02},0},
{4,4631,3,{0x05,0x9c,0x01},{0x05,0x36,0x02},0},
{4,4831,3,{0x05,0x9c,0x01},{0x05,0x36,0x02},0},
{4,4903,3,{0x05,0x9c,0x01},{0x05,0x36,0x02},0},
{4,5028,3,{0x05,0x9c,0x01},{0x05,0x36,0x02},0},
{4,5061,3,{0x05,0x9c,0x01},{0x05,0x36,0x02},0},
{4,5094,3,{0x05,0x9c,0x01},{0x05,0x36,0x02},0},
{4,5127,3,{0x05,0x9c,0x01},{0x05,0x36,0x02},0},
{4,5160,3,{0x05,0x9c,0x01},{0x05,0x36,0x02},0},
{4,5193,3,{0x05,0x9c,0x01},{0x05,0x36,0x02},0},
{4,5226,3,{0x05,0x9c,0x01},{0x05,0x36,0x02},0},
{4,5259,3,{0x05,0x9c,0x01},{0x05,0x36,0x02},0},
{4,5818,3,{0x05,0x9c,0x01},{0x05,0x36,0x02},0},
{4,6385,3,{0x05,0x9c,0x01},{0x05,0x36,0x02},0},
{4,6984,3,{0x05,0x9c,0x01},{0x05,0x36,0x02},0},
{4,7370,3,{0x05,0x9c,0x01},{0x05,0x36,0x02},0},
{4,13065,3,{0x05,0x9c,0x01},{0x05,0x36,0x02},0},
{7,959,3,{0x05,0x95,0x01},{0x05,0x36,0x02},0},
{7,1020,3,{0x05,0x95,0x01},{0x05,0x36,0x02},0},
{7,6003,3,{0x05,0x95,0x01},{0x05,0x36,0x02},0},
{7,6026,3,{0x05,0x95,0x01},{0x05,0x36,0x02},0},
{7,15584,3,{0x05,0x95,0x01},{0x05,0x36,0x02},0},
{12,245,3,{0x05,0xad,0x01},{0x05,0x9f,0x01},0},
{12,318,3,{0x05,0xad,0x01},{0x05,0x9f,0x01},0},
{12,2726,3,{0x05,0xad,0x01},{0x05,0x9f,0x01},0},
{12,2812,3,{0x05,0xad,0x01},{0x05,0x9f,0x01},0},
{12,15688,3,{0x05,0xad,0x01},{0x05,0x9f,0x01},0},
{12,19822,3,{0x05,0xad,0x01},{0x05,0x9f,0x01},0},
{17,1597,3,{0x05,0x95,0x01},{0x05,0xd3,0x01},0},
{17,6081,3,{0x05,0x95,0x01},{0x05,0xd3,0x01},0},
{17,6109,3,{0x05,0x95,0x01},{0x05,0xd3,0x01},0},
{17,7793,3,{0x05,0x95,0x01},{0x05,0xd3,0x01},0},
{17,11426,3,{0x05,0x95,0x01},{0x05,0xd3,0x01},0},
{19,17395,3,{0x05,0x30,0x02},{0x05,0xbd,0x01},0},
{19,17486,3,{0x05,0x30,0x02},{0x05,0xbd,0x01},0},
{19,20801,3,{0x05,0x30,0x02},{0x05,0xbd,0x01},0},
{19,20934,3,{0x05,0x30,0x02},{0x05,0xbd,0x01},0},
{19,20984,3,{0x05,0x30,0x02},{0x05,0xbd,0x01},0},
{19,21047,3,{0x05,0x30,0x02},{0x05,0xbd,0x01},0},
{19,26154,3,{0x05,0x30,0x02},{0x05,0xbd,0x01},0},
{19,26291,3,{0x05,0x30,0x02},{0x05,0xbd,0x01},0},
{19,28003,3,{0x05,0x30,0x02},{0x05,0xbd,0x01},0},
{19,28235,3,{0x05,0x30,0x02},{0x05,0xbd,0x01},0},
{19,28335,3,{0x05,0x30,0x02},{0x05,0xbd,0x01},0},
{19,33072,3,{0x05,0x30,0x02},{0x05,0xbd,0x01},0},
{19,33172,3,{0x05,0x30,0x02},{0x05,0xbd,0x01},0},
{19,33632,3,{0x05,0x30,0x02},{0x05,0xbd,0x01},0},
{19,34614,3,{0x05,0x30,0x02},{0x05,0xbd,0x01},0},
{19,34803,3,{0x05,0x30,0x02},{0x05,0xbd,0x01},0},
{19,36299,3,{0x05,0x30,0x02},{0x05,0xbd,0x01},0},
{19,42842,3,{0x05,0x30,0x02},{0x05,0xbd,0x01},0},
{19,42890,3,{0x05,0x30,0x02},{0x05,0xbd,0x01},0},
{19,44671,3,{0x05,0x30,0x02},{0x05,0xbd,0x01},0},
{19,44711,3,{0x05,0x30,0x02},{0x05,0xbd,0x01},0},
{19,52385,3,{0x05,0x30,0x02},{0x05,0xbd,0x01},0},
{40,1219,3,{0x05,0x95,0x01},{0x05,0x30,0x02},0},
{40,1303,3,{0x05,0x95,0x01},{0x05,0x30,0x02},0},
{40,7434,3,{0x05,0x95,0x01},{0x05,0x30,0x02},0},
{40,7457,3,{0x05,0x95,0x01},{0x05,0x30,0x02},0},
{40,9832,3,{0x05,0x95,0x01},{0x05,0x30,0x02},0},
{40,11585,3,{0x05,0x95,0x01},{0x05,0x30,0x02},0},
{40,12657,3,{0x05,0x95,0x01},{0x05,0x30,0x02},0},
{40,12711,3,{0x05,0x95,0x01},{0x05,0x30,0x02},0},
{40,17748,3,{0x05,0x95,0x01},{0x05,0x30,0x02},0},
{40,17825,3,{0x05,0x95,0x01},{0x05,0x30,0x02},0},
{40,22282,3,{0x05,0x95,0x01},{0x05,0x30,0x02},0},
{40,28251,3,{0x05,0x95,0x01},{0x05,0x30,0x02},0},
{47,6967,3,{0x05,0xec,0x01},{0x05,0x95,0x01},0},
{47,6989,3,{0x05,0xec,0x01},{0x05,0x95,0x01},0},
{47,7232,3,{0x05,0xec,0x01},{0x05,0x95,0x01},0},
{47,7255,3,{0x05,0xec,0x01},{0x05,0x95,0x01},0},
{47,7278,3,{0x05,0xec,0x01},{0x05,0x95,0x01},0},
{47,7473,3,{0x05,0xec,0x01},{0x05,0x95,0x01},0},
{47,7496,3,{0x05,0xec,0x01},{0x05,0x95,0x01},0},
{47,7519,3,{0x05,0xec,0x01},{0x05,0x95,0x01},0},
{47,7943,3,{0x05,0xec,0x01},{0x05,0x95,0x01},0},
{47,7966,3,{0x05,0xec,0x01},{0x05,0x95,0x01},0},
{47,7989,3,{0x05,0xec,0x01},{0x05,0x95,0x01},0},
{47,8413,3,{0x05,0xec,0x01},{0x05,0x95,0x01},0},
{47,8436,3,{0x05,0xec,0x01},{0x05,0x95,0x01},0},
{47,8459,3,{0x05,0xec,0x01},{0x05,0x95,0x01},0},
{47,16167,3,{0x05,0xec,0x01},{0x05,0x95,0x01},0},
{47,19266,3,{0x05,0xec,0x01},{0x05,0x95,0x01},0},
{51,1215,3,{0x05,0x74,0x01},{0x05,0x60,0x01},0},
{51,9179,2,{0x04,0x20},{0x04,0x1c},0},
{51,12285,2,{0x04,0x20},{0x04,0x1c},0},
{51,12346,2,{0x04,0x20},{0x04,0x1c},0},
{51,12407,2,{0x04,0x20},{0x04,0x1c},0},
{51,12468,2,{0x04,0x20},{0x04,0x1c},0},
{51,15217,2,{0x04,0x20},{0x04,0x1c},0},
{51,15845,2,{0x04,0x20},{0x04,0x1c},0},
{51,16509,2,{0x04,0x20},{0x04,0x1c},0},
{51,16578,2,{0x04,0x20},{0x04,0x1c},0},
{51,16647,2,{0x04,0x20},{0x04,0x1c},0},
{51,16716,2,{0x04,0x20},{0x04,0x1c},0},
{51,16826,2,{0x04,0x20},{0x04,0x1c},0},
{51,16922,2,{0x04,0x20},{0x04,0x1c},0},
{51,17018,2,{0x04,0x20},{0x04,0x1c},0},
{51,17114,2,{0x04,0x20},{0x04,0x1c},0},
{51,18220,2,{0x04,0x20},{0x04,0x1c},0},
{51,18354,2,{0x04,0x20},{0x04,0x1c},0},
{51,18453,2,{0x04,0x20},{0x04,0x1c},0},
{51,23440,3,{0x05,0x74,0x01},{0x05,0x60,0x01},0},
{51,23869,2,{0x04,0x20},{0x04,0x1c},0},
{51,23974,2,{0x04,0x20},{0x04,0x1c},0},
{51,24079,2,{0x04,0x20},{0x04,0x1c},0},
{51,24184,2,{0x04,0x20},{0x04,0x1c},0},
{51,24289,2,{0x04,0x20},{0x04,0x1c},0},
{51,24394,2,{0x04,0x20},{0x04,0x1c},0},
{51,24494,2,{0x04,0x20},{0x04,0x1c},0},
{51,24657,2,{0x04,0x20},{0x04,0x1c},0},
{51,24830,2,{0x04,0x20},{0x04,0x1c},0},
{51,25003,2,{0x04,0x20},{0x04,0x1c},0},
{51,25482,2,{0x04,0x20},{0x04,0x1c},0},
{51,25591,2,{0x04,0x20},{0x04,0x1c},0},
{51,25826,2,{0x04,0x20},{0x04,0x1c},0},
{51,25957,2,{0x04,0x20},{0x04,0x1c},0},
{51,26034,2,{0x04,0x20},{0x04,0x1c},0},
{51,26165,2,{0x04,0x20},{0x04,0x1c},0},
{51,26242,2,{0x04,0x20},{0x04,0x1c},0},
{51,26408,2,{0x04,0x20},{0x04,0x1c},0},
{52,796,3,{0x05,0x09,0x02},{0x05,0x45,0x02},0},
{52,828,3,{0x05,0x09,0x02},{0x05,0x45,0x02},0},
{52,1167,3,{0x05,0x09,0x02},{0x05,0x45,0x02},0},
{52,3580,3,{0x05,0x09,0x02},{0x05,0x45,0x02},0},
{52,3613,3,{0x05,0x09,0x02},{0x05,0x45,0x02},0},
{52,3646,3,{0x05,0x09,0x02},{0x05,0x45,0x02},0},
{52,3679,3,{0x05,0x09,0x02},{0x05,0x45,0x02},0},
{52,3785,3,{0x05,0x09,0x02},{0x05,0x45,0x02},0},
{52,12956,3,{0x05,0x09,0x02},{0x05,0x45,0x02},0},
{80,919,3,{0x05,0x92,0x01},{0x05,0x30,0x02},0},
{80,931,3,{0x05,0x92,0x01},{0x05,0x30,0x02},0},
{80,2795,3,{0x05,0x92,0x01},{0x05,0x30,0x02},0},
{80,2877,3,{0x05,0x92,0x01},{0x05,0x30,0x02},0},
{80,7091,3,{0x05,0x92,0x01},{0x05,0x30,0x02},0},
{80,7124,3,{0x05,0x92,0x01},{0x05,0x30,0x02},0},
{80,7157,3,{0x05,0x92,0x01},{0x05,0x30,0x02},0},
{80,8170,3,{0x05,0x92,0x01},{0x05,0x30,0x02},0},
{89,36691,3,{0x05,0x5b,0x02},{0x05,0x92,0x01},0},
{89,36710,3,{0x05,0x5b,0x02},{0x05,0x92,0x01},0},
{89,36760,3,{0x05,0x5b,0x02},{0x05,0x92,0x01},0},
{89,39367,3,{0x05,0x5b,0x02},{0x05,0x92,0x01},0},
{9,1287,5,{0x01,0x80,0xa9,0x03,0x00},{0x01,0xc0,0x4b,0x03,0x00},1},
{14,10542,5,{0x01,0x90,0x5f,0x01,0x00},{0x01,0x68,0x3c,0x01,0x00},1},
{37,14174,5,{0x01,0x20,0xbf,0x02,0x00},{0x01,0xd0,0x78,0x02,0x00},1},
{38,8368,5,{0x01,0xf0,0x49,0x02,0x00},{0x01,0x58,0x0f,0x02,0x00},1},
{46,8630,5,{0x01,0xc0,0xd4,0x01,0x00},{0x01,0xe0,0xa5,0x01,0x00},1},
{59,450,5,{0x01,0x50,0x34,0x03,0x00},{0x01,0x48,0xe2,0x02,0x00},1},
{61,9443,5,{0x01,0x00,0x53,0x07,0x00},{0x01,0x80,0x97,0x06,0x00},1},
{72,5807,5,{0x01,0xf0,0x49,0x02,0x00},{0x01,0x58,0x0f,0x02,0x00},1},
{86,1866,5,{0x01,0x80,0xfc,0x0a,0x00},{0x01,0x40,0xe3,0x09,0x00},1},
{88,927,5,{0x01,0x80,0xa9,0x03,0x00},{0x01,0xc0,0x4b,0x03,0x00},1},
{88,4575,5,{0x01,0x80,0xa9,0x03,0x00},{0x01,0xc0,0x4b,0x03,0x00},1},
{88,16991,5,{0x01,0xa0,0x68,0x06,0x00},{0x01,0x90,0xc4,0x05,0x00},1},
{98,588,5,{0x01,0xa0,0x68,0x06,0x00},{0x01,0x90,0xc4,0x05,0x00},1}};
static const signed char amb[NMIS][2]={{-1,-1},{-1,-1},{-1,-1},{-1,-1},{-1,-1},{-1,-1},{22,-1},{-1,8},{-1,-1},{-1,-1},{20,-1},{23,-1},{-1,-1},{-1,-1},{-1,-1},{-1,-1},{-1,-1},{-1,-1},{-1,-1},{-1,-1},{-1,-1},{23,-1},{-1,8},{-1,-1},{-1,-1},{21,-1},{-1,-1},{-1,8},{-1,9},{-1,-1},{-1,16},{-1,-1},{22,-1},{-1,-1},{-1,-1},{-1,-1},{-1,-1},{-1,-1},{-1,-1},{-1,9},{-1,-1},{-1,-1},{-1,-1},{-1,-1},{1,-1},{-1,-1},{-1,-1},{-1,-1},{-1,-1},{-1,8},{-1,-1},{-1,-1},{-1,-1},{-1,-1},{-1,-1},{-1,-1},{-1,-1},{-1,-1},{-1,-1},{-1,-1},{-1,-1},{-1,-1},{18,-1},{-1,-1},{-1,-1},{-1,-1},{-1,-1},{21,-1},{-1,-1},{-1,-1},{-1,-1},{-1,8},{-1,-1},{-1,-1},{-1,-1},{-1,-1},{-1,-1},{-1,-1},{-1,-1},{-1,-1},{19,-1},{12,-1},{-1,-1},{-1,-1},{-1,-1},{-1,-1},{22,-1},{5,-1},{-1,-1},{-1,-1},{-1,-1},{-1,-1},{-1,-1},{-1,-1},{-1,-1},{-1,-1},{-1,-1},{-1,-1},{-1,-1},{-1,-1}};
static const unsigned sig[NMIS]={0xDA70B6DBu,0xDA277E91u,0xFB57EEDFu,0x7CE02F46u,0xBD947BA4u,0x9F8A8A62u,0x05CD1621u,0xD3B88ED1u,0x4F5F25FCu,0xB148D2F3u,0x6AF90CE2u,0x90E852F8u,0x1D053F04u,0xCDA6AD4Du,0x85244BF7u,0xCC6CBFC8u,0xA864FBA9u,0x63C1A44Eu,0xC2C584AFu,0xF3A07BAAu,0xE2749E7Bu,0x7CDD09CFu,0x6830432Au,0x1156039Fu,0xD5D1D17Au,0x53FBF891u,0x84873951u,0xF03CDE9Fu,0x2610A5B1u,0x3B8EA9C6u,0x233BCD1Cu,0xF41CC13Fu,0xEBDB5262u,0xB354441Eu,0x960AB25Fu,0x46F8D2D2u,0x5AB4E529u,0xD54C396Cu,0x2670683Du,0x0F153D9Cu,0x1AD19BF3u,0xA7E28986u,0x7DBACF2Eu,0x97DC69F1u,0x167BEAD2u,0xC8CC5597u,0x7D078E44u,0x64A67CCFu,0x5C33A982u,0x786BA66Du,0x481BE126u,0x8C03B2E7u,0xD6BFE869u,0x633CAC03u,0xBD70BB1Bu,0xCD5EA13Bu,0x45FF6C41u,0x333D082Au,0xE5F30B60u,0xE874B67Fu,0xCEE094E0u,0xB9968C76u,0x8A28B61Eu,0x61F9858Du,0x2D2A7C9Eu,0x68B23E62u,0x87F4EFCCu,0x3E1C1FCBu,0x2677C440u,0xF106D64Eu,0x690BB05Cu,0x8AF40D6Fu,0x8D0C84C5u,0xA073E6DAu,0xEF6A413Au,0x7D5F64CBu,0xE6CB0B64u,0x59A1A777u,0x67B1B1C3u,0xE1206F18u,0x2A38300Bu,0x38D8658Eu,0x682547DFu,0xB1298743u,0xEC4057EAu,0x8D422998u,0xBAE553D0u,0xD6BB61D4u,0x4C6AB39Fu,0x2AFED717u,0x214CE87Bu,0x938535ECu,0xDD707D74u,0xC1007F93u,0x82B58445u,0x68736761u,0xCB781E06u,0x0B5D7F9Bu,0xC7CF6B7Bu,0x6E73797Fu};
static const unsigned foes[NMIS]={0x1EC0u,0x1EC0u,0x1EC0u,0x1EC0u,0x2001EC0u,0x1EC0u,0x1EC0u,0x1EC0u,0x1EC0u,0x1EC0u,0x1EC0u,0x1EC0u,0x1EC0u,0x1001EC0u,0x2001EC0u,0x1EC0u,0x1EC0u,0x1EC0u,0x1001EC0u,0x1EC0u,0x1EC0u,0x1001EC0u,0x1EC0u,0x1001EC0u,0x1EC0u,0x1EC0u,0x1EC0u,0x1EC0u,0x1EC0u,0x1EC0u,0x1EC0u,0x1EC0u,0x1EC0u,0x1001EC0u,0x1EC0u,0x1EC0u,0x1EC0u,0x1EC0u,0x1EC0u,0x1EC0u,0x1001EC0u,0x1001EC0u,0x1EC0u,0x2001EC0u,0x2001EC0u,0x1EC0u,0x1EC0u,0x1EC0u,0x1801EC0u,0x1EC0u,0x1001EC0u,0x2001EC0u,0x1EC0u,0x1EC0u,0x1EC0u,0x1EC0u,0x1EC0u,0x1EC0u,0x1EC0u,0x1EC0u,0x1EC0u,0x1EC0u,0x1EC0u,0x1EC0u,0x1EC0u,0x1EC0u,0x1EC0u,0x1001EC0u,0x1001EC0u,0x1EC0u,0x1EC0u,0x1EC0u,0x3001EC0u,0x1EC0u,0x1EC0u,0x1EC0u,0x1001EC0u,0x2001EC0u,0x1EC0u,0x1EC0u,0x1EC0u,0x1EC0u,0x1EC0u,0x1EC0u,0x1EC0u,0x1EC0u,0x1EC0u,0x1EC0u,0x1001EC0u,0x6001EC0u,0x2001EC0u,0x1EC0u,0x1EC0u,0x1EC0u,0x1EC0u,0x1EC0u,0x2001EC0u,0x1EC0u,0x1EC0u,0x1EC0u};
#define NWIN 5
#define NLOSE 3
static const char* const wintext[]={"Ek g\xf6rev tamam!","Tertemiz i\xfe.","Helal olsun.","Ustal\xfdk i\xfei.","Bunu herkes g\xf6rd\xfc."};
static const char* const losetext[]={"Olmad\xfd, as\xfdl g\xf6rev devam ediyor.","Bir dahaki sefere.","Olsun, yola devam."};
static const char* const effname[]={"Turbo","Tamir","\xc7""elik yelek","Can + z\xfdrh","A\xf0\xfdr \xe7""ekim","Radyo","Bo\xfe yol"};
static const char* const efftext[]={"Turbo: 20 saniye boyunca araban daha h\xfdzl\xfd!","Tamir: Araban s\xfd""f\xfdr gibi oldu.","\xc7""elik yelek: 15 saniye boyunca can\xfdn azalmaz.","Can + z\xfdrh: Can\xfdn ve z\xfdrh\xfdn doldu.","A\xf0\xfdr \xe7""ekim: 10 saniye boyunca her \xfe""ey yava\xfe.","Radyo: Kanal de\xf0i\xfeti.","Bo\xfe yol: 60 saniye boyunca yollarda trafik yok."};
