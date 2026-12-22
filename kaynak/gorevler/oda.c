/* the fan house on Grove Street, with four more doors near the save places of the other regions: points, shop, wheel of fortune, punch machine, arcade game, music, dance floor, job board.
   Written in UTF-8; trc.py turns the texts into the game's letters (oda.c). Included by logic.c: no game addresses in here */
static int sget(int id); static void sset(int id,int v);                    /* numbers kept in the save game */
static int onmis(void); static int roomok(void); static void music(int k); static int guns(int* t,int max);
#define RX 2486.f
#define RY (-1640.f)
#define RZ 1114.f
#define RAREA 18
/* the doors: the point to step on, height of the floor, which way the door looks, how far in front Topal comes out, the place for a bought car, how many cities the
   story must have opened before the map shows it. All lead to the same room; Topal leaves through the door he came in. The signs above them stand in topalev.ipl */
enum{NKAPI=5}; static int istat(int id);
static const struct{float x,y,z,nx,ny,out,cx,cy,cz,ch; int need;}KAPI[NKAPI]={
    {2486.4f,-1645.1f,13.25f, 0,-1, 1.6f, 2483.f,-1660.f,12.6f,90, 0},                    /* Grove Street */
    {-2030.86f,-2539.25f,30.07f, .785f,-.619f, 1.3f, -2024.f,-2546.f,29.7f,38, 1},        /* Angel Pine: the caravan next to the one for saving */
    {-2032.63f,161.43f,28.04f, 1,0, 1.3f, -2022.f,170.f,27.7f,0, 1},                       /* San Fierro: the garage in Doherty */
    {2023.05f,1020.2f,9.82f, 1,0, 1.3f, 2034.f,1016.f,9.8f,0, 2},                         /* Las Venturas: side door of The Four Dragons */
    {402.75f,2543.35f,15.57f, .866f,-.5f, 1.3f, 409.f,2548.f,15.5f,330, 2}};              /* the desert: the caravan at Verdant Meadows */
enum{M_ODA=18801,M_CAM,M_HEYKEL,M_CARK,M_TOP,M_PIST1,M_PIST2,M_TABELA,M_DOLAP,M_KILIT};
enum{SP=290,SB,SK,SY,SA};                                                  /* points, bought things, check number, punch record, arcade record */
enum{B_ILK=1,B_ZIRH=2,B_NEFES=4,B_SARJOR=8,B_ATES=16,B_USTA=32,B_JET=64,B_ARAC=128,B_OTO=256,B_CAN=512/*2 bits*/,B_YUM=2048,B_ATARI=4096,B_IPUCU=8192};
enum{UI_YOK,UI_DUKKAN,UI_CARK,UI_YUMRUK,UI_PANO,UI_ATARI,UI_DANS,UI_GARD,UI_RAF};
static int modelok(int m); static int fig_on(void); static void shelf_run(void); static void shelf_clear(void); static void shelf_cam(void); static void shelf_view(int on);     /* the shelf of the hidden figures: figur.src.c */
static void anim_off(const char* n);                                        /* lets an animation file go, unless somebody else still uses it */
enum{SKI=298,B_KIY=1<<17/*5 bits*/};                                          /* the outfit Topal wears; the outfits that were paid for */
static int dress(int k);                                                    /* -1: can the clothes be changed at all; 0 own, 1-5 outfits: 1 when he wears it */
static int opt_room=1; static char keyname[2]="E";
static int chk(int p,int b){ return (int)((unsigned)p*2654435761u^(unsigned)b*40503u^0x54504Cu)&0x7FFFFFFF; }
static int pts(void){ int p=sget(SP),b=sget(SB); if(!p&&!b) return 0; if(sget(SK)!=chk(p,b)||p<0||p>999999){ sset(SP,0); sset(SB,0); sset(SK,0); return 0; } return p; }
static int bits(void){ pts(); return sget(SB); }
static void put_(int p,int b){ if(p<0)p=0; if(p>999999)p=999999; sset(SP,p); sset(SB,b); sset(SK,chk(p,b)); }
static void pts_add(int n){ int p=pts(); put_(p+n,sget(SB)); }
static void bit(int b,int on){ int p=pts(),v=sget(SB); put_(p,on?v|b:v&~b); }
/* ---- state ------------------------------------------------------------------------------------------------------------ */
static struct{
    int st; unsigned t,t2; int armed,obj[6],ped[3],mod[12],nmod,anim,ctrl,fire,blip[NKAPI],door,col; int ui,sel; unsigned u0; int music; unsigned m0;
    float ang,a0,a1; int field,spun; int pun,hit,pwep; unsigned dn; int danced,hello,falls; unsigned cf; unsigned fan;
    int job,jobtold; unsigned jobt,autot; int carm,cartry; unsigned cart; const char* msg; unsigned msgt; int msgok; int near_; int bye; int kfade,kwant,kview,kknown,kmet; unsigned kt; float cam[6]; }R={.job=-1};
static const short NEED[]={M_ODA,M_CAM,M_HEYKEL,M_CARK,M_TOP,M_PIST1,M_PIST2,155,13,188};
#define NNEED ((int)(sizeof NEED/sizeof*NEED))
static void ctrl(int on){ if(on){ if(R.ctrl) op(0x1B4,"ii",0,1); R.ctrl=0; } else if(!R.ctrl){ op(0x1B4,"ii",0,0); R.ctrl=1; } }
static void say1(const char* who,const char* t){ nq=0; U.st=0; sub(who,t,0); }
static void ui_close(void){ if(R.pwep){ if(g.alive&&op(0x491,"ii",g.ped,R.pwep)) op(0x1B9,"ii",g.ped,R.pwep); R.pwep=0; } if(R.ui==UI_DANS&&g.alive) op(0x792,"i",g.ped); if(R.ui==UI_CARK){ op(0x15A,""); op(0x2EB,""); } if(R.ui==UI_GARD){ op(0x15A,""); op(0x2EB,""); if(R.kfade){ R.kfade=0; op(0x16A,"ii",300,1); } } if(R.ui==UI_RAF){ op(0x15A,""); op(0x2EB,""); shelf_view(0); } R.ui=0; ctrl(1); }
static int wait_gun,wait_wep,wait_ammo,wait_p;                               /* a gun that is still being read from the disk */
static void clear_things(void){
    int i; if(R.ui==UI_RAF) ui_close(); shelf_clear(); if(wait_gun){ tfree(wait_gun); wait_gun=0; pts_add(wait_p); } for(i=0;i<6;i++) if(R.obj[i]){ op(0x108,"i",R.obj[i]); R.obj[i]=0; } for(i=0;i<3;i++) if(R.ped[i]){ op(0x9B,"i",R.ped[i]); R.ped[i]=0; }
    for(i=0;i<R.nmod;i++) tfree(R.mod[i]); R.nmod=0; if(R.anim){ R.anim=0; anim_off("DANCING"); } if(R.music){ music(0); R.music=0; }
    if(R.col){ op(0x4FA,"i",0); R.col=0; } if(R.fire){ op(0x881,"ii",0,1); R.fire=0; } ui_close(); }
static void oda_forget(void){ if(R.music) music(0); memset(&R,0,sizeof R); R.job=-1; wait_gun=0; }          /* another game was loaded: nothing of ours exists any more */
/* ---- shop ------------------------------------------------------------------------------------------------------------- */
enum{I_MINI,I_ROKET,I_CEPH,I_DOLU2,I_CANP,I_ZIRH,I_NEFES,I_SARJ,I_ATES,I_USTA,I_JET,I_ARAC,NIT};
static const struct{const char *n,*d;short p;short b;}IT[NIT]={
    {"Minigun","500 mermiyle gelir. Elindeki a\xf0\xfdr silah\xfdn yerine ge\xe7""er.",75,0},{"Roketatar","15 roketle gelir. Elindeki a\xf0\xfdr silah\xfdn yerine ge\xe7""er.",60,0},{"Cephane","\xdczerindeki b\xfct\xfcn silahlara mermi.",15,0},{"Can ve z\xfdrh","\xddkisini de hemen doldurur.",10,0},
    {"Daha \xe7ok can","En y\xfcksek can\xfdn kal\xfd""c\xfd olarak artar. \xdc\xe7 kez al\xfdn\xfdr.",60,0},{"A\xf0\xfdr z\xfdrh","En y\xfcksek z\xfdrh\xfdn kal\xfd""c\xfd olarak 150 olur.",100,B_ZIRH},{"Bitmeyen nefes","Ne kadar ko\xfe""arsan ko\xfe, hi\xe7 yorulmazs\xfdn. Kal\xfd""c\xfd.",80,B_NEFES},{"H\xfdzl\xfd \xfe""arj\xf6r","Silahlar hi\xe7 beklemeden dolar. Kal\xfd""c\xfd.",70,B_SARJOR},
    {"Ate\xfe""e dayan\xfdkl\xfdl\xfdk","Alevler sana zarar vermez. Kal\xfd""c\xfd.",70,B_ATES},{"Silah ustal\xfd\xf0\xfd","B\xfct\xfcn silahlarda en \xfcst seviye. Kal\xfd""c\xfd.",90,B_USTA},{"Jetpack","D\xfd\xfe""ar\xfd \xe7\xfdk\xfdnca s\xfdrt\xfdnda olacak.",100,B_JET},{"S\xfcrpriz ara\xe7","Evin \xf6n\xfcne h\xfdzl\xfd ya da garip bir ara\xe7 gelir.",50,B_ARAC}};
static int canlv(void){ return bits()/B_CAN&3; }
static int price(int i){ return i==I_CANP?60+30*(canlv()>2?2:canlv()):IT[i].p; }
static int owned(int i){ return i==I_CANP?canlv()>=3:IT[i].b&&(bits()&IT[i].b); }
static void tell(const char* t,int ok){ R.msg=t; R.msgt=g.now; R.msgok=ok; sound(ok?1058:1085); }
static int ammo_all(void){ int t[13],n=guns(t,13),i,c=0; for(i=0;i<n;i++){ int w=t[i],a=w==25||w==26||w==27?40:w<=18&&w>=16||w==39?5:w==33||w==34?30:w==35||w==36?5:w==37||w==38?250:w==30||w==31?150:w==28||w==29||w==32?200:w>=22&&w<=24?100:0; if(a){ op(0x1B2,"iii",g.ped,w,a); c++; } } return c; }
static void refill(void){ op(0x223,"ii",g.ped,(int)g.maxhp); op(0x35F,"ii",g.ped,bits()&B_ZIRH?150:100); }
static void buy(int i){
    int p=price(i),n; if(owned(i)){ tell(i==I_JET||i==I_ARAC?"Bunu zaten ald\xfdn: d\xfd\xfe""ar\xfd""da seni bekliyor.":"Bunu zaten ald\xfdn.",0); return; } if(pts()<p){ tell("Puan\xfdn yetmiyor. Ek g\xf6rev yap, yine gel.",0); return; } if(wait_gun){ tell("Bir saniye, silah\xfdn haz\xfdrlan\xfdyor.",0); return; }
    switch(i){
        case I_MINI: wait_gun=362; wait_wep=38; wait_ammo=500; break; case I_ROKET: wait_gun=359; wait_wep=35; wait_ammo=15; break;
        case I_CEPH: n=ammo_all(); if(!n){ tell("\xdczerinde mermi alacak silah yok.",0); return; } break; case I_DOLU2: refill(); break;
        case I_CANP: if(g.maxhp>235){ tell("Can\xfdn zaten en y\xfcksekte.",0); return; } op(0x55E,"ii",0,20); n=canlv()+1; put_(pts(),(bits()&~(B_CAN*3))|n*B_CAN); break;
        case I_ZIRH: op(0x55F,"ii",0,50); op(0x35F,"ii",g.ped,150); break; case I_NEFES: op(0x330,"ii",0,1); break; case I_SARJ: op(0x331,"ii",0,1); break; case I_ATES: op(0x55D,"ii",0,1); break;
        case I_USTA: for(n=69;n<=79;n++) op(0x62A,"if",n,999.); break; default: break; }
    wait_p=p; pts_add(-p); if(IT[i].b) bit(IT[i].b,1); tell(i==I_JET?"Tamam! D\xfd\xfe""ar\xfd \xe7\xfdk\xfdnca s\xfdrt\xfdnda.":i==I_ARAC?"Tamam! Evin \xf6n\xfcne bak.":i==I_MINI||i==I_ROKET?"G\xfcle g\xfcle kullan. Dikkatli kullan!":"Hay\xfdrl\xfd olsun!",1); }
/* ---- wardrobe: five outfits, each one waits for a mission of the story ------------------------------------------------------- */
#define NKI 5
static const struct{const char *n,*d,*m;short p,var,min;}KI[NKI+1]={
    {"Klasik Topal","Kendi ti\xfe\xf6rt\xfc. Her zaman senin.","",0,0,0},
    {"Grove kap\xfc\xfeonlusu","Ye\xfeil kap\xfc\xfeonlu, bej kargo pantolon. Mahallenin gururu.","Reuniting the Families",150,1832,1},
    {"Adana formas\xfd","Turuncu forma, s\xfdrt\xfdnda 01. \xc7oraplar\xfd da tak\xfdm.","Body Harvest",180,1964,1},
    {"Sultan pilotu","Yar\xfd\xfe tulumu ve eldivenler. Sultan'la ayn\xfd renkte.","Wear Flowers in Your Hair",230,2164,1},
    {"Gece tak\xfdm\xfd","Lacivert tak\xfdm, mor kravat. Woozie g\xf6rmez ama anlar.","Fender Ketchup",270,2388,1},
    {"Maskeli Efsane","Kanal logosundaki maske ve \xfe""ampiyonluk kemeri.","A Home in the Hills",350,2504,1}};
static int kopen(int k){ return !KI[k].var||svar(1,KI[k].var)>=KI[k].min; }
static int kown(int k){ return !k||(bits()&B_KIY<<(k-1)); }
static int worn(void){ int k=sget(SKI); return k>0&&k<=NKI&&kown(k)?k:0; }
static void dress_run(void){ if(g.alive&&!g.kind&&!g.jet&&R.ui!=UI_GARD) dress(worn()); }          /* a loaded game brings its own clothes */
static void gard_view(int k){ R.kview=k==worn()?0:k; }
static void gard_cam(int jump){
    float t[6],k=jump?1:1-expf(-5*(g.dt>.1f?.1f:g.dt)); int i; if(!R.kview){ static const float V[6]={3.35f,5.98f,1.45f,4.88f,8.01f,.98f}; memcpy(t,V,sizeof t); } else { float x=2.65f+1.3f*(R.kview-1); t[0]=x-.25f; t[1]=6.75f; t[2]=1.55f; t[3]=x-.62f; t[4]=9.42f; t[5]=1.10f; }
    for(i=0;i<6;i++) R.cam[i]+=(t[i]-R.cam[i])*k; op(0x15F,"ffffff",RX+R.cam[0],RY+R.cam[1],RZ+R.cam[2],0.,0.,0.); op(0x160,"fffi",RX+R.cam[3],RY+R.cam[4],RZ+R.cam[5],2); }
static void gard_wear(int k){ sset(SKI,k); R.kwant=k; R.kfade=1; R.kt=g.now; R.kview=0; op(0x16A,"ii",250,0); }
static void gard_pick(int k){
    if(!kopen(k)&&!kown(k)){ static char t[90]; sprintf(t,"\xd6nce \"%s\" g\xf6revini bitir.",KI[k].m); tell(t,0); return; } if(k==worn()){ tell("Bunu zaten giyiyorsun.",0); return; } if(dress(-1)<=0){ tell("K\xfdyafet dosyalar\xfd \xe7""al\xfd\xfem\xfdyor, puan\xfdn duruyor.",0); return; }
    if(!kown(k)){ if(pts()<KI[k].p){ static char t[90]; sprintf(t,"%d puan daha gerekiyor.",KI[k].p-pts()); tell(t,0); return; } pts_add(-KI[k].p); bit(B_KIY<<(k-1),1); tell("Art\xfdk senin. Yak\xfd\xfet\xfd!",1); } else tell(k?"\xdcst\xfcn\xfc de\xf0i\xfetirdin.":"Klasik her zaman klasik.",1);
    gard_wear(k); }
static void gard_run(void){
    if(R.kfade==1&&g.now-R.kt>350){ if(dress(R.kwant)||g.now-R.kt>1500){ R.kfade=2; R.kt=g.now; gard_cam(1); } } else if(R.kfade==2&&g.now-R.kt>200){ R.kfade=0; op(0x16A,"ii",300,1); } gard_cam(0); }
static void gard_news(void){                                                 /* tells once when the story has opened something */
    int i,m=0; char* e; static char t[160]; for(i=1;i<=NKI;i++) m|=(kopen(i)!=0)<<i; if(!R.kknown){ R.kknown=1; R.kmet=m; return; } if(!(m&~R.kmet)){ R.kmet&=m; return; } if(cm>=0||g.mission>=0||onmis()||!g.playing||R.st||nq||U.st||T.b||U.sum) return;
    strcpy(t,"Hayran odas\xfdndaki gard\xfdropta yeni k\xfdyafet: "); e=t+strlen(t); for(i=1;i<=NKI;i++) if(m>>i&1&&!(R.kmet>>i&1)){ if(*e) strcat(t,", "); strcat(t,KI[i].n); } strcat(t,"."); R.kmet=m; sub("GARDIROP",t,1); }
/* ---- wheel: ten fields, clockwise from the top ---------------------------------------------------------------------------- */
static const unsigned char WG[10]={3,14,14,10,9,14,14,10,5,7};
static void wheel_go(void){ int r=rnd(100),k=0; if(pts()<5){ tell("\xc7""evirmek 5 puan. \xd6nce biraz ek g\xf6rev yap.",0); return; } pts_add(-5); while(k<9&&r>=WG[k]) r-=WG[k++]; R.field=k; R.a0=fmodf(R.ang,360); R.a1=R.a0-fmodf(R.a0,360)-360*5-36.f*k+(rnd(25)-12); R.spun=1; R.u0=g.now; R.msg=0; sound(1150); }
static void wheel_end(void){ static const short W[10]={25,0,5,-1,10,0,5,-2,15,-3}; static const char* N[10]={"+25 puan! B\xfcy\xfck \xf6""d\xfcl!","Bo\xfe. Olur b\xf6yle \xfe""eyler.","+5 puan: paran\xfd \xe7\xfdkard\xfdn.","Z\xfdrh\xfdn doldu.","+10 puan!","Bo\xfe. \xc7""ark bug\xfcn nazl\xfd.","+5 puan: paran\xfd \xe7\xfdkard\xfdn.","Can\xfdn doldu.","+15 puan! \xde""ansl\xfd g\xfcn.","Cephanen yenilendi."}; int v=W[R.field];
    R.spun=0; R.ang=R.a1; if(v>0) pts_add(v); if(v==-1) op(0x35F,"ii",g.ped,bits()&B_ZIRH?150:100); if(v==-2) op(0x223,"ii",g.ped,(int)g.maxhp); if(v==-3&&!ammo_all()){ pts_add(5); tell("Silah\xfdn yok, yerine +5 puan.",1); return; } tell(N[R.field],v!=0); if(v==25) R.cf=g.now; }
/* ---- the arcade game ---------------------------------------------------------------------------------------------------------- */
static struct{int on,over,score,lives,wave,dir; unsigned al; float x,ex,ey,bx[3],by[3],sx[5],sy[5]; unsigned shot,hurt; float tshoot;}A;
static void arc_wave(void){ A.al=0xFFFFFFFFu; A.ex=.06f; A.ey=.10f; A.dir=1; memset(A.by,0,sizeof A.by); memset(A.sy,0,sizeof A.sy); A.tshoot=1; }
static void arc_new(void){ memset(&A,0,sizeof A); A.on=1; A.lives=3; A.x=.5f; arc_wave(); }
#define AEX(c) (A.ex+(c)*.085f)
#define AEY(r) (A.ey+(r)*.085f)
static void arc_run(void){
    int i,k,left=0; float dt=g.dt>.05f?.05f:g.dt,v; if(!A.on||A.over) return; for(i=0;i<32;i++) left+=A.al>>i&1;
    if(g.hl) A.x-=.62f*dt; if(g.hr) A.x+=.62f*dt; if(A.x<.04f)A.x=.04f; if(A.x>.96f)A.x=.96f;
    if(g.hu&&g.now-A.shot>330) for(i=0;i<3;i++) if(A.by[i]<=0){ A.bx[i]=A.x; A.by[i]=.90f; A.shot=g.now; sound(1083); break; }
    v=(.07f+.012f*A.wave)*(1+(32-left)*.07f); A.ex+=A.dir*v*dt; { int lo=8,hi=-1; for(i=0;i<32;i++) if(A.al>>i&1){ if(i%8<lo)lo=i%8; if(i%8>hi)hi=i%8; } if(hi>=0&&((A.dir>0&&AEX(hi)>.95f)||(A.dir<0&&AEX(lo)<.05f))){ A.dir=-A.dir; A.ey+=.035f; } }
    for(i=0;i<3;i++) if(A.by[i]>0){ A.by[i]-=1.25f*dt; for(k=0;k<32;k++) if((A.al>>k&1)&&fabsf(A.bx[i]-AEX(k%8))<.034f&&fabsf(A.by[i]-AEY(k/8))<.030f){ A.al&=~(1u<<k); A.by[i]=0; A.score+=10+5*(3-k/8); sound(1138); break; } }
    A.tshoot-=dt; if(A.tshoot<=0&&left){ int t=0; A.tshoot=1.15f-.08f*(A.wave>8?8:A.wave); do k=rnd(32); while(!(A.al>>k&1)&&++t<60); if(A.al>>k&1) for(i=0;i<5;i++) if(A.sy[i]<=0){ A.sx[i]=AEX(k%8); A.sy[i]=AEY(k/8)+.03f; break; } }
    for(i=0;i<5;i++) if(A.sy[i]>0){ A.sy[i]+=(.42f+.03f*A.wave)*dt; if(A.sy[i]>1) A.sy[i]=0; else if(g.now-A.hurt>1400&&A.sy[i]>.90f&&fabsf(A.sx[i]-A.x)<.036f){ A.sy[i]=0; A.lives--; A.hurt=g.now; sound(1139); } }
    for(k=0;k<32;k++) if((A.al>>k&1)&&AEY(k/8)>.88f) A.lives=0;
    if(!A.al){ A.wave++; A.score+=50; arc_wave(); sound(1058); }
    if(A.lives<=0){ A.over=1; sound(1139); if(A.score>sget(SA)) sset(SA,A.score); if(A.score>=400&&!(bits()&B_ATARI)){ bit(B_ATARI,1); pts_add(10); tell("400 skoru ge\xe7tin: +10 puan!",1); } } }
/* ---- jobs from the board: the same tasks as in the missions, but in the free city -------------------------------------------------------- */
static BEAT jobs[7]={
    {-1,-1,K_TASK,T_PAKET,C_DRIVE,0,0,1582,0,5,0,0,0,0,"Kurye Necati","Bug\xfcn kuryem hasta. Pizzalar\xfd sen at.","K\xfdrm\xfdz\xfd i\xfe""aretlerin yan\xfdndan ge\xe7""erken E ile pizza at: 5 isabet.","Be\xfe kap\xfd, be\xfe s\xfd""cak pizza.","Pizzalar kald\xfdr\xfdmda kald\xfd.",9,0,240},
    {-1,-1,K_TASK,T_YUK,C_DRIVE,0,0,0,130,0,0,0,0,520,"Kurye Necati","\xdc\xe7 katl\xfd do\xf0um g\xfcn\xfc pastas\xfd! Sak\xfdn e\xf0me.","Pastay\xfd i\xfe""arete kadar sert d\xf6nmeden, \xe7""arpmadan g\xf6t\xfcr.","Mumlar bile yerinde.","Pasta art\xfdk tek katl\xfd.",10,0,260},
    {-1,-1,K_TASK,T_DRIFT,C_CAR,0,0,8,0,0,0,0,0,0,"\xdd\xfe panosu","Biri lastik izi g\xf6rmek istiyor.","El freniyle kayd\xfdr: toplam 8 saniye drift yap.","Asfalt hat\xfdra kald\xfd.","Lastikler sapasa\xf0lam.",6},
    {-1,-1,K_TASK,T_ROTA,C_DRIVE,0,0,190,22,9,0,0,0,0,"\xdd\xfe panosu","\xde""ehir turu: s\xfcre az, k\xf6\xfe""e \xe7ok.","S\xfcre bitmeden 9 k\xfdrm\xfdz\xfd noktadan s\xfdrayla ge\xe7.","\xde""ehir avucunun i\xe7inde.","Son k\xf6\xfe""e seni bekliyordu.",10},
    {-1,-1,K_TASK,T_ESCAPE,C_DRIVE,0,0,412,102,1,0,0,0,0,"\xdd\xfe panosu","Bu i\xfein bir kusuru var: pe\xfeine Ballas tak\xfdlacak.","Pe\xfeindeki arabay\xfd atlat: aran\xfd iyice a\xe7.","\xddzini kaybettirdin.","Ballas seni b\xfdrakmad\xfd.",10},
    {-1,-1,K_TASK,T_HUNT,C_DRIVE,0,0,439,29,100,0,0,0,0,"Kurye Necati","Biri pizza motorumu de\xf0il, pizzam\xfd \xe7""ald\xfd!","Pizza h\xfdrs\xfdz\xfdn\xfdn arabas\xfdna \xe7""arp ve onu durdur.","Pizza kurtuldu. Bir dilimi eksik.","H\xfdrs\xfdz pizzay\xfd yedi bile.",12},
    {-1,-1,K_TASK,T_RIVAL,C_DRIVE,0,0,448,155,0,0,0,0,0,"Kurye Necati","Yar\xfd\xfe""al\xfdm! Kaybeden pizza \xfdsmarlar.","\xdd\xfe""aretli yere Kurye Necati'den \xf6nce var.","Pizza Necati'den.","Pizza senden. Necati sucuklu sever.",12}};
static const char* const JN[7]={"Kap\xfdlara pizza at","Pastay\xfd sarsmadan ta\xfe\xfd","8 saniye drift yap","9 noktal\xfd \xfe""ehir turu","Ballas'\xfd atlat","Pizza h\xfdrs\xfdz\xfdn\xfd durdur","Kurye Necati ile yar\xfd\xfe"};
static void job_run(void){                                        /* outside, no mission: start what was taken from the board */
    static const float G[4][3]={{2490,-1668,13},{320,-1800,4.5f},{-2031,178,28},{2027,1008,10.8f}}; BEAT* b; int i,f; float best=1e9f;
    if(T.b||U.sum||U.card>1||onmis()||!g.playing||g.area){ if(R.jobt<g.now+2500) R.jobt=g.now+2500; return; }
    if(R.job<0){ if((bits()&B_OTO)&&g.drv&&g.kind<=2&&g.kind>0){ if(!R.autot) R.autot=g.now+SEC(200); if(g.now>R.autot){ R.autot=0; R.job=rnd(7); R.jobt=g.now; R.jobtold=1; } } return; }
    if(g.now<R.jobt||nq||U.st) return; b=jobs+R.job;
    if(b->type==T_RIVAL) for(i=0;i<4;i++){ float d=d2(G[i][0],G[i][1]); if(d>600&&d<best){ best=d; b->x=G[i][0]; b->y=G[i][1]; b->z=G[i][2]; } }
    f=fits(b); if(f<0){ R.job=-1; return; } if(!f){ if(!R.jobtold){ R.jobtold=1; sub("\xdd\xde PANOSU",b->cond==C_CAR?"\xdd\xfein haz\xfdr: bir arabaya bin, ba\xfelas\xfdn.":"\xdd\xfein haz\xfdr: bir araca bin, ba\xfelas\xfdn.",0); } return; }
    R.job=-1; R.autot=0; start(b); }
/* ---- things in the room --------------------------------------------------------------------------------------------------------------------- */
static const struct{float x,y,r;const char* t;}SPOT[]={
    {0,2.45f,1.5f,"Puan d\xfckk\xe2n\xfd"},{5.5f,3.05f,1.35f,"\xc7""ark\xfd \xe7""evir (5 puan)"},{5.1f,.75f,1.1f,"Yumruk at"},{2.25f,-4.6f,1.25f,"Ek g\xf6rev panosu"},{-5.8f,2.35f,1.2f,""},{-4.4f,-2.5f,2.0f,"Dans et"},{0,-.9f,2.1f,"Heykele selam ver"},{5.4f,-4.15f,1.6f,"Topal Sald\xfdr\xfdyor oyna"},{-1.75f,-4.55f,1.05f,"Fig\xfcrlere bak"},{5.25f,7.35f,1.35f,"Gard\xfdrop"},{-6.2f,-2.73f,1.35f,"Koleksiyona bak"}};
#define NSPOT ((int)(sizeof SPOT/sizeof*SPOT))
static const char* const MUZ[4]={"M\xfczi\xf0i a\xe7","S\xfdradaki: Mor Neon","S\xfdradaki: Ye\xfeil Sokak","M\xfczi\xf0i kapat"};
static void mkobj(int k,int model,float x,float y,float z){ if(R.obj[k]||!tload(model)) return; op(0x29B,"ifffI",model,RX+x,RY+y,RZ+z,&R.obj[k]); if(R.obj[k]){ op(0x566,"ii",R.obj[k],RAREA); op(0x382,"ii",R.obj[k],model==M_KILIT); } }
static void mkped(int k,int model,float x,float y,float h){ if(R.ped[k]||!tload(model)) return; op(0x9A,"iifffI",model==13?5:4,model,RX+x,RY+y,RZ+.05f,&R.ped[k]); if(R.ped[k]){ op(0x860,"ii",R.ped[k],RAREA); op(0x173,"if",R.ped[k],h); op(0x2AB,"iiiiii",R.ped[k],1,1,1,1,1); op(0x350,"ii",R.ped[k],1); } }
static void things(void){
    mkobj(0,M_HEYKEL,0,-.9f,.6f); mkobj(1,M_CARK,6.60f,3.05f,1.85f); mkobj(2,M_TOP,-4.4f,-2.5f,3.12f); mkobj(3,M_PIST1,0,0,0); mkobj(4,M_PIST2,0,0,0); mkped(0,155,0,4.5f,180); mkped(1,13,-5.5f,-1.4f,220); mkped(2,188,-3.2f,-3.6f,40); }
static void fans_dance(void){ static const char* D[4]={"dnce_M_a","dnce_M_b","dnce_M_d","dnce_M_e"}; int i; if(!op(0x4EE,"s","DANCING")) return; for(i=1;i<3;i++) if(R.ped[i]&&!op(0x118,"i",R.ped[i])) op(0x812,"issfiiiii",R.ped[i],D[rnd(4)],"DANCING",4.,1,0,0,0,-1); R.fan=g.now+9000+rnd(5000); }
static void wheel_cam(void){ op(0x15F,"ffffff",RX+2.6f,RY+2.35f,RZ+2.05f,0.,0.,0.); op(0x160,"fffi",RX+6.62f,RY+3.15f,RZ+1.62f,2); }   /* the whole wheel, Topal beside it */
#define PUNX 4.5f                                                              /* Topal stands here for the punch: FightA_1 leans .6 m forward and the fist lands 1.5 m ahead, on the ball (front at 6.02) */
static void at_(float x,float y,float z,float h){ op(0xA1,"ifff",g.ped,x,y,z); op(0x173,"if",g.ped,h); op(0x373,""); }
static float rx(void){ return g.x-RX; } static float ry(void){ return g.y-RY; }
static void confetti(void){ int i; float k=(g.now-R.cf)*.001f; if(!R.cf||k>2.2f){ R.cf=0; return; } for(i=0;i<24;i++){ float a=i*.785f+i,r=.5f+k*(1+i%4*.35f),z=1.2f+k*(2.6f-i%3*.5f)-1.5f*k*k,f=1-k/2.2f; glow(40+i,RX+cosf(a)*r,RY-.9f+sinf(a)*r,RZ+(z<.05f?.05f:z),.16f,(int)((i%3==0?255:90)*f),(int)((i%3==1?255:150)*f),(int)((i%3==2?255:120)*f)); } }
static void use(int s){
    R.msg=0; switch(s){
        case 0: R.ui=UI_DUKKAN; R.sel=0; ctrl(0); sound(1083); if(!nq&&!U.st) sub("Kurye Necati",pts()<15?"Puan\xfdn az. Panodan i\xfe al, iki dakikada toparlars\xfdn.":"Se\xe7 be\xf0""en al. Veresiye yok.",0); break;
        case 1: R.ui=UI_CARK; ctrl(0); at_(RX+5.4f,RY+4.3f,RZ+.05f,226); wheel_cam(); wheel_go(); break; case 2: R.ui=UI_YUMRUK; R.pun=0; R.u0=g.now; ctrl(0); if(g.wep>1){ R.pwep=g.wep; op(0x1B9,"ii",g.ped,0); } at_(RX+PUNX,RY+.75f,RZ+.05f,270); sound(1083); break;
        case 3: R.ui=UI_PANO; R.sel=0; ctrl(0); sound(1083); break;
        case 4: R.music=(R.music+1)%4; music(R.music); R.m0=g.now; break;
        case 5: if(op(0x4EE,"s","DANCING")){ R.ui=UI_DANS; ctrl(0); R.dn=g.now; op(0x812,"issfiiiii",g.ped,rnd(2)?"dnce_M_a":"dnce_M_e","DANCING",4.,1,0,0,0,-1); if(!R.music){ R.music=1; music(1); R.m0=g.now; } } break;
        case 6: { static const char* L[4]={"Heykel selam\xfdn\xfd ald\xfd. En az\xfdndan \xf6yle g\xf6r\xfcn\xfcyor.","Alt\xfdn de\xf0il ama parl\xfdyor, \xf6nemli olan bu.","Grove Street'in en sessiz sakini.","D\xf6n\xfcp duruyor, ba\xfe\xfd d\xf6nm\xfcyor."}; R.cf=g.now; sound(1058); say1("HEYKEL",L[rnd(4)]); break; }
        case 7: R.ui=UI_ATARI; ctrl(0); arc_new(); sound(1150); break;
        case 8: { static const char* L[3]={"Be\xfe fig\xfcr, be\xfe poz. Kutular\xfdn\xfd saklam\xfd\xfelar.","Alt raftaki her gece bir santim kay\xfdyor derler.","Cama dokunma, Necati yeni sildi."}; say1("V\xddTR\xddN",L[rnd(3)]); break; }
        case 9: R.ui=UI_GARD; R.sel=worn(); R.kfade=R.kview=0; ctrl(0); sound(1083); at_(RX+5.25f,RY+7.6f,RZ+.05f,131); gard_cam(1); break;
        case 10: R.ui=UI_RAF; ctrl(0); sound(1083); at_(RX-5.6f,RY+.35f,RZ+.05f,157); shelf_view(1); shelf_cam(); } }
static void ui_run(void){
    int up=g.kup,dn=g.kdn,n=R.ui==UI_PANO?8:R.ui==UI_GARD?NKI+1:NIT;
    switch(R.ui){
        case UI_DUKKAN: case UI_PANO: if(up||dn){ R.sel=(R.sel+(dn?1:n-1))%n; sound(1083); } if(g.kb){ ui_close(); return; } if(!g.ku) return;
            if(R.ui==UI_DUKKAN)buy(R.sel);
            else if(R.sel==7){ int on=!(bits()&B_OTO); bit(B_OTO,on); tell(on?"Yolda s\xfcrerken ara s\xfdra i\xfe gelecek.":"Yolda i\xfe gelmeyecek.",1); }
            else{ R.job=R.sel; R.jobt=0; R.jobtold=0; ui_close(); say1("\xdd\xde PANOSU","\xdd\xfe senin. D\xfd\xfe""ar\xfd \xe7\xfdk, bir araca bin, ba\xfelas\xfdn."); sound(1058); } return;
        case UI_GARD: gard_run(); if(R.kfade) return; if(up||dn){ R.sel=(R.sel+(dn?1:n-1))%n; gard_view(R.sel); sound(1083); } if(g.kb){ ui_close(); return; } if(g.ku) gard_pick(R.sel); return;
        case UI_RAF: shelf_cam(); if(g.kb||g.ku){ sound(1084); ui_close(); at_(RX-5.8f,RY-2.73f,RZ+.05f,90); } return;
        case UI_CARK: wheel_cam(); if(R.spun){ float k=(g.now-R.u0)/5200.f,p=R.ang; if(k>=1){ wheel_end(); R.u0=g.now; return; } R.ang=R.a0+(R.a1-R.a0)*(1-(1-k)*(1-k)*(1-k)); if((int)floorf(p/36)!=(int)floorf(R.ang/36)) sound(1083); return; }
            if(g.kb){ ui_close(); return; } if(g.ku&&g.now-R.u0>500) wheel_go(); return;
        case UI_YUMRUK: if(R.pun==0){ float t=(g.now-R.u0)*.00085f; t-=floorf(t); if(g.kb){ ui_close(); return; } if(g.ku&&g.now-R.u0>350){ float p=t<.5f?t*2:2-t*2,d=fabsf(p-.5f)*2; R.hit=(int)(999*(1-d)*(1-d*.35f)); if(R.hit<40) R.hit=40+rnd(30); R.pun=1; R.u0=g.now; op(0x812,"issfiiiii",g.ped,"FightA_1","PED",8.,0,0,0,0,-1); } }
            else if(R.pun==1){ if(g.now-R.u0>230){ R.pun=2; sound(R.hit>700?1058:1138); if(R.hit>=900&&!(bits()&B_YUM)){ bit(B_YUM,1); pts_add(10); tell("900'\xfc ge\xe7tin: +10 puan!",1); } else if(R.hit>sget(SY)) tell("Yeni rekor!",1); else tell(R.hit>800?"Makine salland\xfd.":R.hit>500?"Fena de\xf0il.":"Sinek mi vurdun?",R.hit>500); if(R.hit>sget(SY)) sset(SY,R.hit); } }
            else { if(g.kb){ ui_close(); return; } if(g.ku&&g.now-R.u0>1100){ R.pun=0; R.msg=0; R.u0=g.now; } } return;
        case UI_ATARI: if(g.kb){ if(!A.over&&A.score>sget(SA)) sset(SA,A.score); ui_close(); return; } if(A.over){ if(g.ku&&g.now-A.hurt>900){ R.msg=0; arc_new(); } } else arc_run(); return;
        case UI_DANS: if(!R.danced&&g.now-R.dn>12000){ R.danced=1; pts_add(2); say1("DANS P\xddST\xdd","Alk\xfd\xfe! G\xfczel dansa +2 puan."); sound(1058); } if(g.kb||g.ku||g.kJ||!g.alive) ui_close(); return; } }
static void inside(void){
    int i,b=-1; float best=1,d; float bt=(g.now-R.m0)/(R.music?500.f:1100.f);
    if(g.area!=RAREA||!g.alive){ clear_things(); R.st=0; R.armed=0; return; }
    if(g.z<RZ-3){ if(++R.falls>3){ ui_close(); R.st=4; R.t=g.now; return; } at_(RX,RY-4.3f,RZ+.05f,0); }
    if(g.now-R.t2>900){ R.t2=g.now; things(); } if(R.obj[0]) op(0x177,"if",R.obj[0],fmodf(g.now*.018f,360)); if(R.obj[2]) op(0x177,"if",R.obj[2],fmodf(g.now*.05f,360)); if(R.obj[1]) op(0x453,"ifff",R.obj[1],R.ang<0?fmodf(R.ang,360)+360:R.ang,0.,0.); shelf_run();
    i=(int)bt&1; if(i!=R.bye){ R.bye=i; if(R.obj[3]) op(0x750,"ii",R.obj[3],i); if(R.obj[4]) op(0x750,"ii",R.obj[4],!i); } if(g.now>R.fan) fans_dance();
    for(i=0;i<10;i++){ float a=i*.6283f+g.now*.0006f,r=1.1f+.75f*(i%3)+.3f*sinf(g.now*.0011f+i),x=-4.4f+cosf(a)*r,y=-2.5f+sinf(a)*r; if(x>-6.9f&&y>-5.4f) glow(22+i,RX+x,RY+y,RZ+.17f,.22f,i%3==0?230:70,i%3==1?230:90,i%3==2?240:150); }
    confetti(); if(wait_gun&&tload(wait_gun)){ op(0x1B2,"iii",g.ped,wait_wep,wait_ammo); tfree(wait_gun); wait_gun=0; }
    if(!R.hello&&g.now-R.t>900){ R.hello=1; if(!(bits()&B_ILK)){ bit(B_ILK,1); pts_add(20); sub("Kurye Necati","Hayran odas\xfdna ho\xfe geldin! \xddlk ziyarete 20 puan hediye.",0); sub("Kurye Necati","Ek g\xf6revlerden puan topla, tezg\xe2hta harca. Minigun bile var.",0); sound(1058); } else { static const char* H[4]={"Yine mi sen? G\xfczel, d\xfckk\xe2n a\xe7\xfdk.","Ho\xfe geldin! \xc7""ark seni bekliyor.","Ayakkab\xfdlar kals\xfdn, zemin al\xfd\xfe\xfdk.","Panoda yeni i\xfeler var."}; sub("Kurye Necati",H[rnd(4)],0); } }
    if(R.ui){ R.near_=-1; ui_run(); return; }
    d=sqrtf(rx()*rx()+(ry()+5.1f)*(ry()+5.1f)); if(d>1.5f) R.armed=1; if(R.armed&&d<.85f&&!wait_gun){ R.st=4; R.t=g.now; ctrl(0); op(0x16A,"ii",400,0); return; }
    for(i=0;i<8;i++){ float a=i*.785f+g.now*.001f; glow(32+i,RX+cosf(a)*.5f,RY-5.05f+sinf(a)*.28f,RZ+.1f,.2f,255,190,60); }
    for(i=0;i<NSPOT-!fig_on();i++){ float ax=rx()-SPOT[i].x,ay=ry()-SPOT[i].y,k=sqrtf(ax*ax+ay*ay)/SPOT[i].r; if(k<best){ best=k; b=i; } } R.near_=b; if(b>=0&&(g.ku||(b==5&&g.kJ))) use(b); }
static int door_near(float* d){ int i,b=0; float q; *d=1e9f; for(i=0;i<NKAPI;i++){ q=d2(KAPI[i].x,KAPI[i].y); if(q<*d){ *d=q; b=i; } } return b; }
static void oda_tick(void){
    float d,gz; int i,k; if(!opt_room||!roomok()){ R.near_=-1; return; } gard_news();
    switch(R.st){
        case 0: { int ok=cm<0&&!onmis()&&!U.sum; float dz; k=door_near(&d); dz=fabsf(g.z-KAPI[k].z-.85f);
            for(i=0;i<NKAPI;i++) if(ok&&g.area==0&&g.playing&&istat(181)>=KAPI[i].need){ if(!R.blip[i]) op(0x4CE,"fffiI",KAPI[i].x,KAPI[i].y,KAPI[i].z+.25f,48,&R.blip[i]); } else if(R.blip[i]&&(!ok||g.area)) unblip(&R.blip[i]);
            R.near_=-1; if(!ok||!g.playing||g.area||d>70) { if(d>3) R.armed=1; return; } for(i=0;i<8;i++){ float a=i*.785f+g.now*.001f,u=cosf(a)*.55f,v=sinf(a)*.35f; glow(22+i,KAPI[k].x-KAPI[k].ny*u+KAPI[k].nx*v,KAPI[k].y+KAPI[k].nx*u+KAPI[k].ny*v,KAPI[k].z+.1f,.28f,i&1?72:176,i&1?214:66,240); }
            if(d>1.9f) R.armed=1; if(g.kind||g.jet||dz>2) return; if(d<6) R.near_=100; if(!R.armed||d>.95f) return; R.armed=0; if(g.wanted){ say1("\xddPUCU","\xd6nce polisi atlat, sonra i\xe7""eri gel."); return; } if(T.b) finish(3);
            U.card=0; R.door=k; R.st=1; R.t=g.now; R.near_=-1; ctrl(0); op(0x16A,"ii",500,0); for(i=0;i<NKAPI;i++) unblip(&R.blip[i]); R.hello=R.danced=R.falls=0; R.cf=0; R.ui=0; R.ang=0; return; }
        case 1: if(g.now-R.t<650) return; op(0x860,"ii",g.ped,RAREA); op(0x4BB,"i",RAREA); op(0x4E4,"ff",RX,RY-4.3f); op(0x3CB,"fff",RX,RY-2,RZ+1); at_(RX,RY-4.3f,RZ+.05f,0); op(0x4F9,"ii",12,0); R.col=1; op(0x881,"ii",0,0); R.fire=1; op(0x4ED,"s","DANCING"); R.anim=1; for(R.nmod=0;R.nmod<NNEED;R.nmod++) R.mod[R.nmod]=NEED[R.nmod]; R.st=2; R.t=g.now; return;
        case 2: { int n=0; for(i=0;i<NNEED;i++) n+=tload(NEED[i]); if((n<NNEED||!op(0x4EE,"s","DANCING"))&&g.now-R.t<9000) return; if(g.now-R.t<500) return; things(); fans_dance(); at_(RX,RY-4.3f,RZ+.05f,0); R.st=3; R.t=R.t2=g.now; R.armed=0; R.bye=-1; R.m0=g.now; ctrl(1); op(0x16A,"ii",600,1); return; }
        case 3: inside(); return;
        case 4: if(g.now-R.t<600) return; clear_things(); ctrl(0); op(0x860,"ii",g.ped,0); op(0x4BB,"i",0); { float x,y; k=R.door; x=KAPI[k].x+KAPI[k].nx*KAPI[k].out; y=KAPI[k].y+KAPI[k].ny*KAPI[k].out; op(0x4E4,"ff",x,y); op(0x3CB,"fff",x,y,KAPI[k].z+.75f); gz=0; op(0x2CE,"fffF",x,y,KAPI[k].z+1.8f,&gz); if(fabsf(gz-KAPI[k].z)>1.3f) gz=KAPI[k].z+.05f; at_(x,y,gz+.05f,KAPI[k].nx>0?360-acosf(KAPI[k].ny)*57.29578f:acosf(KAPI[k].ny)*57.29578f); } R.st=5; R.t=g.now; return;
        case 5: if(g.now-R.t<500) return; ctrl(1); op(0x16A,"ii",600,1); R.st=0; R.armed=0; R.cart=g.now+1200; if(bits()&B_JET){ op(0x7A7,"i",g.ped); bit(B_JET,0); } return; } }
static void car_run(void){                                        /* the surprise car that was bought */
    static const short C[8]={411,451,541,522,444,434,539,495}; float gz,d; int v=0,k; if(R.st||g.area||cm>=0||onmis()||!g.playing||!roomok()) return; k=door_near(&d); if(!R.carm){ if(!(bits()&B_ARAC)||g.now<R.cart||d>60) return; R.carm=C[rnd(8)]; R.cart=g.now; }
    if(!tload(R.carm)){ if(g.now-R.cart>9000){ tfree(R.carm); R.carm=0; R.cart=g.now+3000; } return; } if(d>90){ tfree(R.carm); R.carm=0; R.cart=g.now+3000; return; } gz=0; op(0x2CE,"fffF",KAPI[k].cx,KAPI[k].cy,KAPI[k].cz+3,&gz); if(fabsf(gz-KAPI[k].cz)>2) gz=KAPI[k].cz; op(0xA5,"ifffI",R.carm,KAPI[k].cx,KAPI[k].cy,gz+1,&v); if(v){ op(0x175,"if",v,KAPI[k].ch); op(0x1C3,"i",v); bit(B_ARAC,0); say1("Kurye Necati","Araban geldi, evin \xf6n\xfcnde. \xc7izdirme!"); } tfree(R.carm); R.carm=0; R.cart=g.now+5000; }
