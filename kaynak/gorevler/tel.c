/* Topal's phone: opens over the game while walking or driving. Written in UTF-8, trc.py makes tel.c. Included by logic.c after oda.c: no game addresses in here */
static int is_sul(int veh); static void paint_sul(int veh,int look);       /* the four ready looks: 0 the model's own, 1..3 the paint jobs of the tuning garage */
static void photo(void); static int photo_state(void);               /* 1 working, 2 saved, 3 failed */
static void hand_(int want,int kind,float ang,int lp); static void hand_forget(void); static int hand_lens(float* cam,float* eye);  /* Topal takes the phone out of the pocket and holds it: 0 looks at it, 1 selfie, 2 at the ear */
static int svar(int gl,int i); static float fstat_(int id); static int istat(int id);
enum{ST=295,SR,SF,SF1=299,SF2,SG};                                         /* look | theme<<2 | quiet<<4 | golden look<<5 | no street events<<6 | no automatic save<<7; snake record; photos; found figures 0-24 and 25-49; Grove Street (see mahalle.src.c) */
#define NLOOK 5
static int fcount(int s); static const char* fig_clue(int* pay); static int fig_hinted(void);
static int save_ask(int want); static const char* save_why(int k); static char savename[8]="F6";      /* kayit.src.c: 0 it is possible now, else the number of the reason */
enum{B_TEL=16384,B_HAVA=32768,B_YILAN=65536,B_RENK=1<<22/*3 bits: looks of the Sultan that were paid for*/};
enum{A_EV,A_SUL,A_KUR,A_IS,A_TAK,A_REH,A_KAM,A_MUZ,A_HAV,A_YIL,A_ATA,A_PRO,A_AYA,NAPP};
static int opt_tel=1; static char telname[2]="T";
static const char* const APN[NAPP]={"","Sultan","Kurye","\xdd\xfeler","Taksi","Rehber","Kamera","M\xfczik","Hava","Y\xfdlan","Atari","Profil","Ayarlar"};
static struct{int on; int gm,gmw; unsigned t0,a0,tail; int app,sel,fz,bad; const char* msg; unsigned msgt; int msgok; int look; int call; unsigned callt; int cline; int selfie,pose; float ang,dist,yaw,pit,pitw; int lens; unsigned s0; int hid; unsigned shot,flash; int known,met; int mus,w,wsel,hsel; int tx; unsigned txt; int told; }P;
static struct{int st,car,ped,blip,held,look,moved; unsigned t,t1,t2; float best,r; }D;
static int look_(void){ int v=istat(ST); return v>>5&1?4:v&3; } static int theme_(void){ return istat(ST)>>2&3; } static int quiet_(void){ return istat(ST)>>4&1; }
static void setst(int sh,int m,int v){ sset(ST,(sget(ST)&~(m<<sh))|(v&m)<<sh); }
static void setlook(int k){ setst(5,1,k==4); if(k<4) setst(0,3,k); }
static void beep(int n){ if(!quiet_()) sound(n); }
static int busy(void){ return cm>=0||g.mission>=0||onmis(); }
static void ptell(const char* t,int ok){ P.msg=t; P.msgt=g.now; P.msgok=ok; beep(ok?1058:1085); }
static void pfreeze(int on){ if(on!=P.fz){ P.fz=on; ctrl(!on); } }
static void call_end(void){ P.call=0; }
static void hide_(int on){ if(on!=P.hid){ P.hid=on; op(0x337,"ii",g.ped,!on); } }
static void selfie_end(void){ if(!P.selfie) return; P.selfie=0; P.shot=0; hide_(0); P.pose=0; op(0x925,""); op(0x15A,""); op(0x2EB,""); pfreeze(0); }
static void app_leave(void){ if(P.app==A_ATA&&P.fz&&!A.over&&A.score>sget(SA)) sset(SA,A.score); call_end(); selfie_end(); pfreeze(0); }
static void tel_close(void){ app_leave(); if(P.on){ P.on=0; P.a0=g.now; P.tail=g.now+350; } }
static int unhide_;
static void tel_forget(void){ unhide_|=P.hid|P.fz<<1; if(P.mus) music(0); memset(&P,0,sizeof P); memset(&D,0,sizeof D); hand_forget(); }
/* ---- the Sultan: Necati drives it to the player ----------------------------------------------------------------------------- */
enum{DD_YOK,DD_BEKLE,DD_YOLDA,DD_DUR,DD_GELDI};
static const char* const LOOKN[NLOOK]={"Topal moru","Siyah - alt\xfdn","\xddnci beyaz\xfd","Neon","Alt\xfdn Sultan"}; static const short LOOKP[NLOOK]={0,120,60,80,0}, LOOKO[NLOOK]={0,2,3,1,4}/*look at each place of the page: the black one is the dearest, the golden one is the prize for all figures*/, LOOKI[NLOOK]={0,3,1,2,4}/*place of each look*/;   /* paid once, then free for ever */
static int lown(int k){ return !k||(k==4?fcount(-1)>=50:(bits()&B_RENK<<(k-1))!=0); }
static void lbuy(int k){ static char t[60]; if(k==4){ sprintf(t,"\xd6nce 50 gizli fig\xfcr\xfc bul: %d / 50.",fcount(-1)); ptell(t,0); return; } if(pts()<LOOKP[k]){ sprintf(t,"%d puan daha gerekiyor.",LOOKP[k]-pts()); ptell(t,0); return; } pts_add(-LOOKP[k]); bit(B_RENK<<(k-1),1); setlook(k); ptell("Bu renk art\xfdk senin!",1); }
static void d_release(void){ if(D.held&&D.car){ op(0x1C3,"i",D.car); D.held=0; } }
static void d_pedgo(void){ if(D.ped){ if(op(0xDF,"i",D.ped)) op(0x9B,"i",D.ped); else { if(!op(0x118,"i",D.ped)) op(0x5DE,"i",D.ped); op(0x1C2,"i",D.ped); } D.ped=0; } }
static void d_models(void){ if(D.st==DD_BEKLE){ tfree(560); tfree(155); } }
static int d_node(float A0,float R0,float* x,float* y,float* z,float* h){          /* a road node about R0 metres away, first behind the player */
    static const float K[8]={3.14f,2.5f,-2.5f,1.9f,-1.9f,1.1f,-1.1f,0}; int k,m; float r; for(m=0;m<3;m++) for(k=0;k<8;k++){ float c=cosf(K[k]+A0),s=sinf(K[k]+A0),R1=R0*(m==0?1.f:m==1?.7f:1.4f); if(node(g.x+(g.hx*c-g.hy*s)*R1,g.y+(g.hx*s+g.hy*c)*R1,g.z,x,y,z,h)&&(r=d2(*x,*y))>R0*.4f&&r<R0*2&&fabsf(*z-g.z)<22) return 1; } return 0; }
static void d_call(int look){
    float r; D.look=look; if(D.car&&op(0x56E,"i",D.car)&&!op(0x119,"i",D.car)){ float x,y,z; if(D.st>=DD_YOLDA&&D.st<=DD_DUR){ paint_sul(D.car,look); ptell("Necati yolda, rengi de\xf0i\xfeti.",1); return; }
        if(g.veh!=D.car){ op(0xAA,"iFFF",D.car,&x,&y,&z); r=d2(x,y); if(r<45&&fabsf(z-g.z)<12){ paint_sul(D.car,look); ptell("Sultan zaten yan\xfdnda, boyas\xfd yenilendi.",1); return; } unblip(&D.blip); op(0xA6,"i",D.car); D.car=0; D.held=0; } }
    if(D.st==DD_BEKLE){ ptell("Necati arabay\xfd \xe7\xfdkar\xfdyor.",1); return; }
    if(D.car){ unblip(&D.blip); d_release(); } d_pedgo(); memset(&D,0,sizeof D); D.st=DD_BEKLE; D.look=look; D.t=D.t2=g.now; ptell("Necati yola \xe7\xfdk\xfdyor.",1); }
static void d_fail(const char* t){ d_models(); unblip(&D.blip); d_pedgo(); d_release(); memset(&D,0,sizeof D); if(!busy()) sub("Kurye Necati",t,0); }
static void d_done(const char* t){ d_pedgo(); D.st=DD_GELDI; D.t=g.now; if(t) sub("Kurye Necati",t,0); }
static void sul_run(void){
    float x=0,y=0,z=0,h=0,r,v; int i;
    if(D.car&&!op(0x56E,"i",D.car)){ D.car=0; D.held=0; if(D.blip) unblip(&D.blip); if(D.st>=DD_YOLDA&&D.st<=DD_DUR){ d_fail("Araba ortadan kayboldu. Bir daha ararsan yenisini getiririm."); return; } D.st=0; }
    if(!D.st&&!D.car) return;
    if(D.car&&D.st==DD_GELDI){ int in=g.veh==D.car; if(D.held){ op(0xAA,"iFFF",D.car,&x,&y,&z); D.r=d2(x,y); if(in||D.r>320||busy()) d_release(); } else if(!in&&g.now>D.t2){ D.t2=g.now+500; op(0xAA,"iFFF",D.car,&x,&y,&z); D.r=d2(x,y); }
        if(!in&&!g.area&&!busy()&&!op(0x119,"i",D.car)){ if(!D.blip){ op(0x186,"iI",D.car,&D.blip); if(D.blip){ op(0x165,"ii",D.blip,2); op(0x168,"ii",D.blip,2); } } } else if(D.blip) unblip(&D.blip); return; }
    if(busy()||g.area||!g.alive){ if(D.st==DD_BEKLE) d_fail("\xdeimdi olmad\xfd. D\xfd\xfe""ar\xfd""dayken ve g\xf6rev yokken yine ara."); else { d_done(0); d_release(); } return; }
    switch(D.st){
        case DD_BEKLE: i=tload(560); if(!tload(155)||!i){ if(g.now-D.t>15000) d_fail("Araba \xe7""al\xfd\xfemad\xfd. Birazdan yine ara."); return; } if(g.now<D.t2||!g.playing&&!P.fz) return; D.t2=g.now+500;
            if(!d_node(0,85,&x,&y,&z,&h)){ if(g.now-D.t>9000) d_fail("Bulundu\xf0un yere yol yok. Bir yola yakla\xfe, yine ara."); return; }
            op(0xA5,"ifffI",560,x,y,z+1,&D.car); if(!D.car) return; D.held=1; op(0x175,"if",D.car,turn(h,g.x-x,g.y-y)); paint_sul(D.car,D.look); op(0x224,"ii",D.car,1000); op(0x129,"iiiI",D.car,4,155,&D.ped); d_models(); D.st=DD_YOLDA; if(!D.ped){ d_done("Araban arka sokakta, haritaya koydum."); return; }
            op(0xAE,"ii",D.car,2); op(0x186,"iI",D.car,&D.blip); if(D.blip){ op(0x165,"ii",D.blip,2); op(0x168,"ii",D.blip,2); } D.best=1e9f; D.t1=g.now; D.t2=0; return;
        case DD_YOLDA: if(op(0x119,"i",D.car)){ d_fail("Araba hurdaya d\xf6nd\xfc! Bir daha ara, yenisini getiririm."); return; } if(op(0x118,"i",D.ped)||!op(0xDF,"i",D.ped)){ d_done("Buraya kadar getirebildim. Araba haritada."); return; }
            op(0xAA,"iFFF",D.car,&x,&y,&z); r=D.r=d2(x,y); if(r<D.best-4){ D.best=r; D.t1=g.now; }
            { float gx=g.x,gy=g.y,gz=g.z,a,b,c,e; if(!g.veh&&node(g.x,g.y,g.z,&a,&b,&c,&e)&&d2(a,b)<45){ gx=a; gy=b; gz=c; } e=sqrtf((x-gx)*(x-gx)+(y-gy)*(y-gy)); if((r<(g.veh?15.f:11.f)&&g.spd<25||e<7&&r<45)&&fabsf(z-g.z)<14){ D.st=DD_DUR; D.t=g.now; op(0xAD,"if",D.car,0.); op(0x633,"i",D.ped); return; }
              if(g.now>=D.t2){ D.t2=g.now+1300; op(0xA7,"ifff",D.car,gx,gy,gz); v=r>70?27.f:r>30?17.f:9.f; op(0xAD,"if",D.car,v); } }
            if(g.now-D.t1>9000||r>330){ D.moved++; D.t1=g.now; D.best=1e9f; D.t2=0; if(D.moved>4){ d_done("Yol kar\xfd\xfe\xfdk, arabay\xfd haritaya koydum."); return; } if(d_node(0,D.moved>2?22.f:42.f,&x,&y,&z,&h)){ op(0xAB,"ifff",D.car,x,y,z); op(0x175,"if",D.car,turn(h,g.x-x,g.y-y)); } } return;
        case DD_DUR: if(op(0x119,"i",D.car)){ d_fail("Araba hurdaya d\xf6nd\xfc! Bir daha ara, yenisini getiririm."); return; } if(!op(0x118,"i",D.ped)&&op(0xDF,"i",D.ped)&&g.now-D.t<6000) return; op(0x20A,"ii",D.car,1);
            { static const char* L[4]={"Sultan'\xfdn geldi! Anahtar \xfcst\xfcnde.","Buyur abi, depo dolu, camlar silindi.","\xc7izik yok, ben sayd\xfdm. G\xfcle g\xfcle kullan.","Adana plakal\xfd Sultan kap\xfdnda!"}; sound(1058); d_done(L[rnd(4)]); } return; } }
/* ---- things to order, paid with points ------------------------------------------------------------------------------------------ */
static const struct{const char *n,*d;short p;}KU[8]={{"S\xfd""cak pizza","Can\xfdn\xfd tamamen doldurur.",5},{"\xc7""elik yelek","Z\xfdrh\xfdn\xfd tamamen doldurur.",8},{"Cephane","\xdczerindeki b\xfct\xfcn silahlara mermi.",15},{"Ara\xe7 tamiri","Bindi\xf0in arac\xfd yerinde yeniler.",8},{"Avukat","Polis pe\xfeini b\xfdrak\xfdr. G\xf6revde \xe7""al\xfd\xfemaz.",20},{"Turbo","20 saniye boyunca arac\xfdn u\xe7""ar gibi gider.",10},{"Kalkan","15 saniye boyunca can\xfdn hi\xe7 d\xfc\xfemez.",15},{"Fig\xfcr ipucu","Necati en yak\xfdn gizli fig\xfcr\xfc tarif eder, haritaya koyar.",10}};
static void order(int i){
    int p=KU[i].p; if(i==7&&fig_hinted()){ int k; ptell(fig_clue(&k),1); return; } if(pts()<p){ ptell("Puan\xfdn yetmiyor.",0); return; }
    switch(i){ case 0: if(g.hp>=g.maxhp-1){ ptell("Karn\xfdn tok, can\xfdn dolu.",0); return; } op(0x223,"ii",g.ped,(int)g.maxhp); break; case 1: if(g.ar>=(bits()&B_ZIRH?149:99)){ ptell("Yele\xf0in zaten sa\xf0lam.",0); return; } op(0x35F,"ii",g.ped,bits()&B_ZIRH?150:100); break;
        case 2: if(!ammo_all()){ ptell("\xdczerinde mermi alacak silah yok.",0); return; } break; case 3: if(!g.veh){ ptell("\xd6nce tamir edilecek araca bin.",0); return; } op(0x224,"ii",g.veh,1000); if(g.kind<=2) op(0xA30,"i",g.veh); break;
        case 4: if(busy()){ ptell("G\xf6rev s\xfdras\xfdnda avukat gelmez.",0); return; } if(!g.wanted){ ptell("Aranm\xfdyorsun ki!",0); return; } op(0x110,"i",0); break;
        case 5: if(F[E_TURBO].on||!g.drv||g.kind<1||g.kind>2){ ptell(F[E_TURBO].on?"Turbo zaten \xe7""al\xfd\xfe\xfdyor.":"\xd6nce araba ya da motora bin.",0); return; } eff_start(E_TURBO); break; case 6: if(F[E_KALKAN].on){ ptell("Kalkan zaten a\xe7\xfdk.",0); return; } eff_start(E_KALKAN); break;
        case 7: { int k; const char* t=fig_clue(&k); if(k) pts_add(-p); ptell(t,k); return; } }
    pts_add(-p); ptell(i==4?"Avukat i\xfei \xe7\xf6zd\xfc.":i==0?"Afiyet olsun!":"Necati f\xfdrlatt\xfd, geldi.",1); }
/* ---- taxi: places where the game's own missions put the player ---------------------------------------------------------------------- */
static const struct{const char* n;float x,y,z,h;char need;}YER[12]={{"Grove Street",2487.3f,-1668.4f,12.3f,0,0},{"Pershing Square",1531.4f,-1693.7f,12.4f,90,0},{"Santa Maria Beach",383.4f,-1930.4f,6.8f,0,0},{"Vinewood",1268.7f,-813.1f,83.1f,180,0},{"Ocean Docks",2741.f,-2001.f,12.6f,0,0},{"Blueberry",260.f,-78.3f,.6f,0,1},{"Angel Pine",-2195.9f,-2258.f,30.f,0,1},{"Doherty",-2031.f,162.f,27.8f,270,1},{"Battery Point",-2623.f,1402.2f,6.1f,180,1},{"The Four Dragons",2027.4f,1008.1f,9.8f,270,2},{"Caligula's Palace",2187.f,1680.f,10.1f,90,2},{"Verdant Meadows",412.7f,2530.9f,15.6f,180,2}};
#define TAXI 5
static void taxi(int i){
    if(busy()||T.b){ ptell("G\xf6rev s\xfdras\xfdnda taksi gelmez.",0); return; } if(g.area||R.st){ ptell("\xd6nce d\xfd\xfe""ar\xfd \xe7\xfdk.",0); return; } if(g.kind||g.jet){ ptell("\xd6nce ara\xe7tan in.",0); return; } if(g.wanted){ ptell("Taksici polisi g\xf6r\xfcnce ka\xe7t\xfd.",0); return; } if(istat(181)<YER[i].need){ ptell("Oran\xfdn yolu daha a\xe7\xfdlmad\xfd.",0); return; } if(d2(YER[i].x,YER[i].y)<60){ ptell("Zaten oradas\xfdn.",0); return; } if(fabsf(g.vz)>2.5f){ ptell("\xd6nce ayaklar\xfdn\xfd yere bas.",0); return; } if(pts()<TAXI){ ptell("Taksi 5 puan. \xd6nce biraz ek g\xf6rev yap.",0); return; }
    pts_add(-TAXI); tel_close(); P.tx=i+1; P.txt=g.now; ctrl(0); op(0x16A,"ii",500,0); }
static void taxi_run(void){
    int i=(P.tx%100)-1; float gz; unsigned e=g.now-P.txt; if(!P.tx) return; if(!g.alive){ P.tx=0; ctrl(1); op(0x16A,"ii",300,1); return; }
    if(P.tx<100){ if(e<650) return; op(0x4E4,"ff",YER[i].x,YER[i].y); op(0x3CB,"fff",YER[i].x,YER[i].y,YER[i].z+1); gz=0; op(0x2CE,"fffF",YER[i].x,YER[i].y,YER[i].z+2.5f,&gz); if(fabsf(gz-YER[i].z)>2) gz=YER[i].z; at_(YER[i].x,YER[i].y,gz+.05f,YER[i].h); P.tx+=100; P.txt=g.now; return; }
    if(e<700) return; P.tx=0; ctrl(1); op(0x16A,"ii",600,1); sub("TAKS\xdd","Geldik. \xddyi e\xf0lenceler!",0); }
/* ---- contacts ------------------------------------------------------------------------------------------------------------------------ */
#define NREH 8
static const struct{const char* n;const char* l[3][2];}REH[NREH]={
    {"Kurye Necati",{{"Alo? Direksiyonday\xfdm, k\xfdsa kes.","Sultan laz\xfdmsa telefondan rengini se\xe7, ben getiririm."},{"Pizzalar yolda... Yani ben yolday\xfdm, pizzalar bende.","Bir dilim eksikse sorma."},{"D\xfckk\xe2n her zaman a\xe7\xfdk.","Puan\xfd topla gel, minigun bile var."}}},
    {"Sweet",{{"Neredesin sen? Grove seni bekliyor.","Eve u\xf0ramay\xfd unutma."},{"Mahalle sakin. \xdeimdilik.","Yine de g\xf6z\xfcn\xfc a\xe7\xfdk tut."},{"Telefonla u\xf0ra\xfema, yola bak.","Bir de drive-by yaparken arama beni."}}},
    {"Big Smoke",{{"Tam sipari\xfe veriyordum, bekle.","\xddki numara dokuz, bir numara b\xfcy\xfck boy dokuz..."},{"Konu\xfe""amam, a\xf0z\xfdm dolu.","Yar\xfdm saate ara. Bir saate ara."},{"Sen de bir \xfe""ey ister misin?","\xde""aka yapt\xfdm, hepsi benim."}}},
    {"Ryder",{{"Kim bu? Numaram\xfd kim verdi sana?","Neyse. G\xfcne\xfe g\xf6zl\xfc\xf0\xfcm\xfc g\xf6rd\xfcn m\xfc?"},{"Deha i\xfe ba\xfe\xfdnda, rahats\xfdz etme.","Plan haz\xfdr, tek eksik plan."},{"H\xe2l\xe2 araba kullanmay\xfd \xf6\xf0renemedin mi?","\xde""aka \xfe""aka. Yar\xfd \xfe""aka."}}},
    {"Cesar",{{"Selam dostum! Bu gece yar\xfd\xfe var.","Sultan'la gelirsen herkes sana bakar."},{"Araban\xfdn alt\xfdn\xfd biraz indir.","Kald\xfdr\xfdm g\xf6r\xfcnce de dua et."},{"Motor sesini buradan duydum.","Ya\xf0\xfdn\xfd de\xf0i\xfetirmeyi unutma."}}},
    {"OG Loc",{{"Yeni \xfe""ark\xfdm\xfd dinle! Yo, yo, yo...","Alo? Alo, orada m\xfds\xfdn?"},{"Bu y\xfdl kesin \xfcnl\xfc oluyorum.","Ge\xe7""en y\xfdl da \xf6yle demi\xfetim, evet."},{"Sana ithaf etti\xf0im bir par\xe7""a var.","Avukat\xfdn aramadan \xf6nce dinle."}}},
    {"The Truth",{{"Bu hatt\xfd dinliyorlar.","G\xf6ky\xfcz\xfcne el salla, onlar anlar."},{"Saat ka\xe7 diye sorma, zaman bir oyun.","Ama yine de ge\xe7 kald\xfdn."},{"Telefonu folyoya sar.","\xddki kat olsun."}}},
    {"Woozie",{{"Sesini hemen tan\xfd""d\xfdm.","Bu yaz da yar\xfd\xfelarda \xe7ok iyi g\xf6r\xfcyorum, sor istersen."},{"\xc7ift Sultan'\xfd kap\xfd""da g\xf6rmedim.","Zaten ben bir \xfe""ey g\xf6rmem."},{"Bug\xfcn \xfe""ans\xfdn a\xe7\xfdk.","\xc7""ark\xfd bir kere daha \xe7""evir."}}}};
/* somebody is in the list once the story has brought them together: the game's own counters of passed missions */
static const struct{short var,min;}MET[NREH]={{0,0},{1792,1},{1792,1},{1792,1},{1808,7},{1816,1},{1964,1},{1968,1}};
static int met(int i){ return !MET[i].var||svar(1,MET[i].var)>=MET[i].min; }
static void met_run(void){                                                 /* tells when somebody new is in the list */
    int i,m=0; for(i=0;i<NREH;i++) m|=met(i)<<i; if(!P.known){ P.known=1; P.met=m; return; } if((m&~P.met)&&!busy()&&g.playing&&!R.st&&!nq&&!U.st&&!T.b){ static char t[90]; *t=0; for(i=0;i<NREH;i++) if(m>>i&1&&!(P.met>>i&1)){ if(*t) strcat(t,", "); strcat(t,REH[i].n); } strcat(t," art\xfdk telefonunda kay\xfdtl\xfd."); P.met=m; sub("REHBER",t,1); } else if(P.met&~m) P.met&=m; }
static void call_start(int i){ if(!met(i)){ ptell("Onunla hen\xfcz tan\xfd\xfemad\xfdn.",0); return; } if(busy()||T.b){ ptell("G\xf6rev s\xfdras\xfdnda kimse a\xe7m\xfdyor.",0); return; } P.call=i+1; P.callt=g.now; P.cline=0; beep(1083); }
static void call_run(void){
    int i=P.call-1; unsigned e=g.now-P.callt;
    if(P.cline==0){ if((e/900)!=((e-(unsigned)(g.dt*1000)-1)/900)&&e<2500) beep(1083); if(e>2600){ int k=rnd(3); nq=0; U.st=0; sub(REH[i].n,REH[i].l[k][0],0); sub(REH[i].n,REH[i].l[k][1],0); P.cline=1; P.callt=g.now; } }
    else if(!nq&&!U.st&&e>900){ call_end(); ptell("G\xf6r\xfc\xfeme bitti.",1); }
    if(g.pbk||g.pok){ if(P.cline){ nq=0; U.st=0; } call_end(); beep(1084); } }
/* ---- camera ------------------------------------------------------------------------------------------------------------------------------ */
static int gm_;
#define SELF_V 84.f                                                       /* the angle a phone sees */
#define SELF_A .20f                                                       /* only when the phone cannot be in his hand: a camera in front of him */
#define SELF_Z .72f
#define SELF_S .10f
static void selfie_run(void){
    float a,x,y; int hid=P.shot!=0; if((busy()&&P.gm!=7)||!g.alive||g.scene){ selfie_end(); return; }
    if(hid&&(photo_state()==2||photo_state()==3||g.now-P.shot>3000)){ int ok=photo_state()==2; P.shot=0; hid=0; if(ok){ P.flash=g.now; sset(SF,sget(SF)+1); beep(1132); } ptell(ok?"Foto\xf0raf Gallery klas\xf6r\xfcnde.":"Foto\xf0raf kaydedilemedi.",ok); }
    if(P.selfie==2){                                                       /* the back camera: what lies in front of Topal, seen from the phone; Topal is not in the picture */
        if(!hid){ if(g.hl) P.yaw+=.9f*g.dt; if(g.hr) P.yaw-=.9f*g.dt; if(g.pu) P.pitw+=.09f; if(g.pd) P.pitw-=.09f; if(P.pitw>.75f)P.pitw=.75f; if(P.pitw<-.65f)P.pitw=-.65f; P.pit+=(P.pitw-P.pit)*(g.dt*7>1?1:g.dt*7); }
        x=cosf(P.yaw); y=sinf(P.yaw); a=P.yaw*57.29578f-90; while(a<0) a+=360; while(a>=360) a-=360; op(0x173,"if",g.ped,a); hide_(1); op(0x15F,"ffffff",g.x+x*.22f,g.y+y*.22f,g.z+.62f,0.,0.,0.); op(0x160,"fffi",g.x+x*(.22f+10*cosf(P.pit)),g.y+y*(.22f+10*cosf(P.pit)),g.z+.62f+10*sinf(P.pit),2);
        if(!hid){ if(g.psp){ hide_(0); P.selfie=1; P.ang=0; P.dist=SELF_V; P.lens=0; P.s0=g.now; P.pose=0; beep(1083); return; } if(g.pbk){ selfie_end(); return; } if(g.pok&&g.now-P.flash>600){ P.shot=g.now; P.msg=0; photo(); } } return; }
    if(!hid){ if(g.hl) P.ang-=.7f*g.dt; if(g.hr) P.ang+=.7f*g.dt; if(P.ang<-.6f)P.ang=-.6f; if(P.ang>.6f)P.ang=.6f; if(g.pu) P.dist-=5; if(g.pd) P.dist+=5; if(P.dist<59)P.dist=59; if(P.dist>94)P.dist=94; }
    { float c[3],e[3]; if(hand_lens(c,e)){                                   /* the picture is what the front camera of the phone in his hand sees */
        P.lens=1; op(0x41D,"f",.1); op(0x922,"ffii",P.dist,P.dist,500,0); op(0x15F,"ffffff",c[0],c[1],c[2],0.,0.,0.); op(0x160,"fffi",e[0],e[1],e[2]-.04f,2); }
      else if(!P.lens&&g.now-P.s0<900) return;                               /* he is still lifting it */
      else { float r=1.25f*P.dist/SELF_V; a=atan2f(g.hy,g.hx)+P.ang+SELF_A; x=g.x+cosf(a)*r; y=g.y+sinf(a)*r; op(0x15F,"ffffff",x,y,g.z+SELF_Z,0.,0.,0.); a=atan2f(g.hy,g.hx)+P.ang-1.5708f; op(0x160,"fffi",g.x+cosf(a)*SELF_S,g.y+sinf(a)*SELF_S,g.z+.56f,2); } }
    if(g.psp&&!hid){ P.pose=(P.pose+1)%6; beep(1083); }      /* the left arm goes to the next pose and stays there, see SOL in poz.c */
    if(g.pbk&&!hid){ selfie_end(); return; } if(g.pok&&!P.shot&&g.now-P.flash>600){ P.shot=g.now; P.msg=0; photo(); } }
static void cam_use(int i){
    if((busy()||T.b)&&P.gm!=7){ ptell("G\xf6rev s\xfdras\xfdnda kamera a\xe7\xfdlmaz.",0); return; } if(g.kind||g.jet||g.spd>14||g.air){ ptell("Kamera i\xe7in ayakta ve yerde dur.",0); return; } if(R.st&&R.st!=3) return; P.selfie=i+1; P.pose=0; P.ang=0; P.dist=SELF_V; P.lens=0; P.s0=g.now; P.yaw=atan2f(g.hy,g.hx); P.pit=P.pitw=0; P.shot=0; P.flash=0; P.msg=0; pfreeze(1); }
/* ---- snake --------------------------------------------------------------------------------------------------------------------------------- */
#define YW 13
#define YH 17
static struct{int on,over,n,dx,dy,ndx,ndy,fx,fy,score;unsigned t;signed char x[YW*YH],y[YW*YH];}Y;
static void yil_food(void){ int i,k,t=0; do{ Y.fx=rnd(YW); Y.fy=rnd(YH); for(k=0,i=0;i<Y.n;i++) k|=Y.x[i]==Y.fx&&Y.y[i]==Y.fy; }while(k&&++t<900); }
static void yil_new(void){ int i; memset(&Y,0,sizeof Y); Y.on=1; Y.n=4; Y.dx=Y.ndx=1; for(i=0;i<4;i++){ Y.x[i]=(signed char)(6-i); Y.y[i]=8; } Y.t=g.now+700; yil_food(); }
static void yil_run(void){
    int i,nx,ny,d; if(!Y.on) yil_new(); if(Y.over){ if(g.pok&&g.now-Y.t>500){ yil_new(); P.msg=0; } return; }
    if(g.pu&&Y.dy==0){ Y.ndx=0; Y.ndy=-1; } if(g.pd&&Y.dy==0){ Y.ndx=0; Y.ndy=1; } if(g.pl&&Y.dx==0){ Y.ndx=-1; Y.ndy=0; } if(g.pr&&Y.dx==0){ Y.ndx=1; Y.ndy=0; }
    if((int)(g.now-Y.t)<0) return; Y.t=g.now+(unsigned)(210-(Y.score>24?120:Y.score*5)); Y.dx=Y.ndx; Y.dy=Y.ndy; nx=Y.x[0]+Y.dx; ny=Y.y[0]+Y.dy; d=nx<0||ny<0||nx>=YW||ny>=YH; for(i=0;i<Y.n-1;i++) d|=Y.x[i]==nx&&Y.y[i]==ny;
    if(d){ Y.over=1; Y.t=g.now; beep(1139); if(Y.score>sget(SR)) sset(SR,Y.score); if(Y.score>=25&&!(bits()&B_YILAN)){ bit(B_YILAN,1); pts_add(10); ptell("25 pizzay\xfd ge\xe7tin: +10 puan!",1); } return; }
    i=nx==Y.fx&&ny==Y.fy; if(i&&Y.n<YW*YH-1) Y.n++; memmove(Y.x+1,Y.x,Y.n-1); memmove(Y.y+1,Y.y,Y.n-1); Y.x[0]=(signed char)nx; Y.y[0]=(signed char)ny; if(i){ Y.score++; beep(1138); yil_food(); } }
/* ---- lists: one place that says what a row shows; the drawing uses it too ------------------------------------------------------------------- */
static const char* const TUNE[4]={"M\xfczi\xf0i kapat","Topal Gecesi","Mor Neon","Ye\xfeil Sokak"};
static const char* const RAD[11]={"Playback FM","K-Rose","K-DST","Bounce FM","SF-UR","Radio Los Santos","Radio X","CSR 103.9","K-Jah West","Master Sounds 98.3","WCTR"};
static const struct{const char* n;int id;}HV[7]={{"Oyuna b\xfdrak",-1},{"G\xfcne\xfeli",1},{"Bulutlu",4},{"Ya\xf0murlu",8},{"Sisli",9},{"Kum f\xfdrt\xfdnas\xfd",19},{"\xc7ok s\xfd""cak",0}};
static const struct{const char* n;int h;}SA_[6]={{"Sabah",8},{"\xd6\xf0le",12},{"\xddkindi",16},{"G\xfcn bat\xfdm\xfd",20},{"Gece",0},{"\xde""afak",5}};
static const char* const TEM[4]={"Mor","Alt\xfdn","Camg\xf6""be\xf0i","K\xfdrm\xfdz\xfd"};
static int rows(int a){ switch(a){ case A_KUR: return 8; case A_IS: return 7; case A_TAK: return 12; case A_REH: return NREH; case A_KAM: return 2; case A_MUZ: return 4+(g.kind>=1&&g.kind<=2||g.kind>=4&&g.kind<=6?11:0); case A_HAV: return 2; case A_PRO: return 12; case A_AYA: return 6; } return 0; }
static void nums(char* o,int v){ char t[16]; int n,i; sprintf(t,"%d",v); n=(int)strlen(t); for(i=0;i<n;i++){ *o++=t[i]; if(i<n-1&&(n-1-i)%3==0&&t[i]!='-') *o++='.'; } *o=0; }
static int rowtxt(int a,int i,const char** n,char* v,const char** d){                /* returns 1 normal, 0 not possible now, 2 with arrows */
    *n=""; *v=0; *d=""; switch(a){
        case A_KUR: *n=KU[i].n; *d=KU[i].d; sprintf(v,"%d",KU[i].p); return pts()>=KU[i].p; case A_IS: *n=JN[i]; sprintf(v,"+%d",jobs[i].rew); *d="\xdd\xfe hemen ba\xfelar. Ara\xe7 isteyen i\xfelerde \xf6nce bir araca bin."; return !busy();
        case A_TAK: *n=YER[i].n; if(istat(181)<YER[i].need) strcpy(v,"KAPALI"); else sprintf(v,"%d",TAXI); *d="Se\xe7ti\xf0in yere g\xf6t\xfcr\xfcr. Taksi 5 puan."; return istat(181)>=YER[i].need;
        case A_REH: if(!met(i)){ *n="? ? ?"; strcpy(v,"KAPALI"); *d="Hik\xe2yede tan\xfd\xfe\xfdnca burada g\xf6r\xfcn\xfcr."; return 0; } *n=REH[i].n; *d="Ara, bakal\xfdm ne diyecek."; return 1; case A_KAM: *n=i?"Arka kamera":"Selfie"; *d=i?"Topal'\xfdn \xf6n\xfcn\xfc \xe7""eker. Oklarla \xe7""evir, Enter'la \xe7""ek.":"Topal telefonu eliyle tutar. A\xe7\xfd, uzakl\xfdk ve poz se\xe7."; return 1;
        case A_MUZ: if(i<4){ *n=TUNE[i]; if(P.mus==i&&i) strcpy(v,"\xc7""ALIYOR"); *d="Topal'\xfdn m\xfczikleri her yerde \xe7""alar."; } else { *n=RAD[i-4]; *d="Ara\xe7 radyosunu bu kanala \xe7""evirir."; } return 1;
        case A_HAV: if(!i){ *n="Hava"; strcpy(v,HV[P.wsel].n); *d="G\xf6rev ba\xfelay\xfdnca hava oyuna geri verilir."; } else { *n="Saat"; strcpy(v,SA_[P.hsel].n); *d="Saati se\xe7, sonra Enter'a bas."; } return busy()?0:2;
        case A_PRO: { static const char* const N[12]={"Puan","Biten g\xf6rev","Yere serilen","Kafadan vuru\xfe","Patlayan ara\xe7","Y\xfcr\xfcnen yol","Ara\xe7la yol","Yumruk rekoru","Atari rekoru","Y\xfdlan rekoru","\xc7""ekilen foto\xf0raf","Gizli fig\xfcr"}; int q; *n=N[i]; if(i==11){ sprintf(v,"%d / 50",fcount(-1)); return 1; } if(i==5||i==6){ float m=i==5?fstat_(3):fstat_(4)+fstat_(5); sprintf(v,"%d,%d km",(int)(m/1000),(int)(m/100)%10); return 1; } q=i==0?pts():i==1?istat(147):i==2?g.kills:i==3?g.heads:i==4?g.cars:i==7?sget(SY):i==8?sget(SA):i==9?sget(SR):sget(SF); nums(v,q); return 1; }
        case A_AYA: if(i==0){ *n="Tema"; strcpy(v,TEM[theme_()]); *d="Telefonun rengi."; } if(i==1){ *n="Tu\xfe sesleri"; strcpy(v,quiet_()?"KAPALI":"A\xc7IK"); } if(i==2){ *n="Yolda i\xfe gelsin"; strcpy(v,bits()&B_OTO?"A\xc7IK":"KAPALI"); *d="A\xe7\xfdkken ara\xe7 s\xfcrerken ara s\xfdra bir i\xfe \xe7\xfdkar."; }
            if(i==3){ *n="Sokak olaylar\xfd"; strcpy(v,istat(ST)>>6&1?"KAPALI":"A\xc7IK"); *d="Gezerken haritada mor y\xfdld\xfdzla \xe7\xfdkan k\xfc\xe7\xfck olaylar."; } if(i==4){ *n="Otomatik kay\xfdt"; strcpy(v,istat(ST)>>7&1?"KAPALI":"A\xc7IK"); *d="G\xf6rev bitince kaydeder. Senin kay\xfdtlar\xfdna dokunmaz."; } if(i==5){ *n="\xdeimdi kaydet"; strcpy(v,savename); *d="H\xfdzl\xfd kay\xfdt yerine kaydeder. G\xf6revde ve ara\xe7ta olmaz."; return save_ask(0)==0; } return 2; } return 1; }
static void list_run(int a){
    int n=rows(a),i,lr=g.pr-g.pl; if(P.sel>=n) P.sel=n-1; if(g.pu||g.pd){ P.sel=(P.sel+(g.pd?1:n-1))%n; beep(1083); } i=P.sel;
    if(a==A_HAV&&lr){ if(busy()){ ptell("G\xf6rev s\xfdras\xfdnda de\xf0i\xfemez.",0); return; } if(!i){ P.wsel=(P.wsel+7+lr)%7; P.w=HV[P.wsel].id>=0; w_weather(HV[P.wsel].id); bit(B_HAVA,P.w); } else P.hsel=(P.hsel+6+lr)%6; beep(1083); return; }
    if(a==A_AYA&&(lr||g.pok)){ if(i==0) setst(2,3,theme_()+(lr?lr:1)+4); if(i==1) setst(4,1,!quiet_()); if(i==2) bit(B_OTO,!(bits()&B_OTO)); if(i==3) setst(6,1,!(istat(ST)>>6&1)); if(i==4) setst(7,1,!(istat(ST)>>7&1)); if(i==5){ if(g.pok){ int k=save_ask(1); if(k) ptell(save_why(k),0); else tel_close(); } return; } beep(1083); return; }
    if(!g.pok) return;
    switch(a){ case A_KUR: order(i); break; case A_TAK: taxi(i); break; case A_REH: call_start(i); break; case A_KAM: cam_use(i); break;
        case A_IS: if(busy()){ ptell("\xd6nce g\xf6revini bitir.",0); return; } if(T.b){ ptell("Bir i\xfein zaten var.",0); return; } if(R.st){ ptell("\xdd\xfe d\xfd\xfe""ar\xfd""da. \xd6nce evden \xe7\xfdk.",0); return; } R.job=i; R.jobt=0; R.jobtold=0; tel_close(); sound(1058); break;
        case A_MUZ: if(i<4){ if(R.st){ ptell("Evde m\xfczik kutusu var, onu kullan.",0); return; } P.mus=i; if(!i) music(0); beep(1083); } else { op(0x41E,"i",i-3); ptell(RAD[i-4],1); } break;
        case A_HAV: if(busy()){ ptell("G\xf6rev s\xfdras\xfdnda de\xf0i\xfemez.",0); return; } if(i){ op(0xC0,"ii",SA_[P.hsel].h,0); ptell("Saat ayarland\xfd.",1); } break; } }
/* ---- every frame ------------------------------------------------------------------------------------------------------------------------------- */
static void app_run(void){
    int l; switch(P.app){
        case A_EV: l=P.sel; if(g.pl) l=l%3?l-1:l+2; if(g.pr) l=l%3<2?l+1:l-2; if(g.pu) l=(l+9)%12; if(g.pd) l=(l+3)%12; if(l!=P.sel){ P.sel=l; beep(1083); } if(g.pbk){ tel_close(); return; }
            if(g.pok){ if(l+1==A_ATA&&(busy()||T.b||R.st)){ ptell(R.st?"Evdeki makinede oyna.":"G\xf6rev s\xfdras\xfdnda oyun olmaz.",0); return; } if(l+1==A_ATA&&(g.veh||g.jet)){ ptell("Ara\xe7tayken oyun olmaz.",0); return; } P.app=l+1; P.sel=0; P.msg=0; P.look=lown(look_())?look_():0; beep(1083); if(P.app==A_ATA){ arc_new(); pfreeze(1); } if(P.app==A_YIL&&Y.over) Y.on=0; if(P.app==A_YIL) Y.t=g.now+700; } return;
        case A_SUL: if(g.pl||g.pr){ P.look=LOOKO[(LOOKI[P.look]+NLOOK+g.pr-g.pl)%NLOOK]; if(lown(P.look)) setlook(P.look); P.msg=0; beep(1083); }
            if(g.pok){ if(!lown(P.look)) lbuy(P.look); else if(g.veh&&is_sul(g.veh)){ paint_sul(g.veh,P.look); ptell("Yeni boya hay\xfdrl\xfd olsun!",1); } else if(busy()) ptell("G\xf6rev bitince getiririm.",0); else if(g.area||R.st) ptell("\xd6nce d\xfd\xfe""ar\xfd \xe7\xfdk, sonra ara.",0); else if(g.kind>=4) ptell("Buraya araba gelmez.",0); else d_call(P.look); } break;
        case A_YIL: yil_run(); break; case A_ATA: if(busy()){ tel_close(); return; } arc_run(); if(A.over&&g.pok&&g.now-A.hurt>900){ R.msg=0; arc_new(); } if(g.pbk){ if(!A.over&&A.score>sget(SA)) sset(SA,A.score); pfreeze(0); P.app=A_EV; P.sel=A_ATA-1; g.pbk=0; } return;
        default: if(P.selfie){ selfie_run(); g.pbk=0; return; } if(P.call){ call_run(); g.pbk=0; return; } l=P.app; list_run(P.app); if(!P.on||P.app!=l) return; }
    if(g.pbk){ l=P.app; app_leave(); P.app=A_EV; P.sel=l-1; P.msg=0; beep(1084); } }
static void tel_early(void){ if(P.w){ P.w=0; P.wsel=0; w_weather(-1); bit(B_HAVA,0); } }          /* a mission has weather of its own */
static void tel_tick2(void);
static void tel_tick(void){ if(!opt_tel) return; tel_tick2(); hand_(P.on&&g.alive&&!g.scene&&!g.kind&&!g.jet&&!P.tx,P.call||P.gm==3||P.gm==5?2:P.selfie==1?1:0,P.ang,P.selfie==1?P.pose:0); }
static void gm_run(void){                                                    /* the phone belongs to a mission step: sahne.c does the rest (GM_ in there) */
    if(P.gmw!=P.gm){ if(!P.gmw) app_leave(); P.gmw=P.gm; P.msg=0; } if(P.gm!=7) return;
    if(!P.selfie){ if(g.kind||g.jet||g.spd>14||g.air){ ptell("Kamera i\xe7in yaya ol ve yerinde dur.",0); tel_close(); return; } P.app=A_KAM; cam_use(gm_); return; }
    selfie_run(); if(!P.selfie) tel_close(); }
static void tel_tick2(void){
    if(!P.t0) P.t0=g.now|1; if(unhide_){ op(0x337,"ii",g.ped,1); if(unhide_&2&&!g.scene&&!busy()){ op(0x15A,""); op(0x2EB,""); R.ctrl=0; op(0x1B4,"ii",0,1); } unhide_=0; } sul_run(); met_run();
    if(P.w&&busy()) tel_early(); else if(!P.w&&g.playing&&!busy()&&(bits()&B_HAVA)){ w_weather(-1); bit(B_HAVA,0); }
    if(P.mus){ if(R.st){ P.mus=0; if(!R.music) music(0); } else music(g.scene?0:P.mus); }
    taxi_run(); if(P.tx){ g.pt=0; return; }
    if(!P.told&&g.playing&&!busy()&&!R.st&&g.now-P.t0>9000&&!nq&&!U.st){ P.told=1; if(!(bits()&B_TEL)){ static char h[60]; sprintf(h,"%s tu\xfeuna bas: telefonun a\xe7\xfdl\xfdr.",telname); sub("TELEFON",h,1); } }
    if(!P.on){ if(g.pt&&g.alive&&g.playing&&!R.ui&&(R.st==0||R.st==3)){ P.on=1; P.a0=g.now; P.sel=P.app>A_EV&&P.app<NAPP?P.app-1:P.sel; if(P.sel<0||P.sel>11) P.sel=0; P.app=A_EV; P.bad=0; P.msg=0; beep(1083); if(!(bits()&B_TEL)) bit(B_TEL,1); } else return; g.pt=0; }
    else { if(!g.playing&&!P.fz&&!kiphead()) P.bad+=(int)(g.dt*1000)+1; else P.bad=0; if(!g.alive||g.scene||P.bad>500||R.ui||(R.st&&R.st!=3)){ tel_close(); return; } if(g.pt&&!(P.shot&&P.selfie)&&P.gm!=3&&P.gm!=5){ tel_close(); g.pt=0; return; } if(P.gm) gm_run(); else { P.gmw=0; app_run(); } }
    if(P.on){ g.ku=g.kb=g.kup=g.kdn=g.kJ=0; } }
