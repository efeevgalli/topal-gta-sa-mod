/* Grove Street changes with the story: dark and empty at first, then lights, new paintings, more friends, a quiet time when the street is lost, a street party at the end.
   Every part is one object that stands at the middle of the street; the street itself is not touched. Written in UTF-8, trc.py makes mahalle.c. No game addresses in here */
static void w_lamps(int on); static void fest_music(float v);              /* the four street lamps of the game; music of the party, 0 is silence */
enum{MP_COP,MP_ISIK,MP_ISIKH,MP_RESIM,MP_TAK,MP_TAKH,MP_KARA,MP_FEST,MP_FESTH,NMP};
#define M_MAH 18820
#define MBX 2488.f
#define MBY (-1669.f)
#define MBZ 12.4f
#define P1(x) (1<<MP_##x)
static const short MPART[7]={P1(COP),P1(ISIK)|P1(ISIKH),P1(ISIK)|P1(ISIKH)|P1(RESIM),P1(ISIK)|P1(ISIKH)|P1(RESIM)|P1(TAK)|P1(TAKH),P1(COP)|P1(KARA),P1(ISIK)|P1(ISIKH)|P1(RESIM)|P1(TAK)|P1(TAKH),P1(ISIK)|P1(ISIKH)|P1(RESIM)|P1(TAK)|P1(TAKH)|P1(FEST)|P1(FESTH)};
static const struct{const char *t,*s;}MEV[7]={{"Sessiz ve karanl\xfdk","Mahalle toparlanmay\xfd bekliyor."},{"I\xfe\xfdklar yand\xfd","\xddlk dostlar soka\xf0""a \xe7\xfdkt\xfd."},{"Duvarlar konu\xfeuyor","Mahallenin duvar resimleri yenilendi."},{"Grove birle\xfeti","Giri\xfe""e tak kuruldu, sokak kalabal\xfdkla\xfet\xfd."},{"Mahalle sustu","I\xfe\xfdklar s\xf6nd\xfc, duvarlar karaland\xfd."},{"Grove geri d\xf6nd\xfc","I\xfe\xfdklar yine yan\xfdyor, dostlar evde."},{"Mahalle \xfe""enli\xf0i","Sahne kuruldu, kebap tezg\xe2h\xfd a\xe7\xfdk. Sokak senin!"}};
static int opt_mah=1;
/* somebody on the street: place, heading, model, what is done (0 smokes 1 drinks 2 talks 3 dances 4 stands), z above the ground is fixed for the stage; the stages, one bit each */
#define EV(n) (1<<(n))
static const struct{float x,y,z,h;short m;char a,st;}MKI[]={
    {2472.0f,-1650.9f,12.5f,270,105,2,EV(0)|EV(1)|EV(2)|EV(3)|EV(5)|EV(6)},{2473.5f,-1650.9f,12.5f,90,106,2,EV(1)|EV(2)|EV(3)|EV(5)|EV(6)},{2512.3f,-1675.8f,12.55f,90,107,1,EV(2)|EV(3)|EV(5)|EV(6)},{2462.8f,-1683.1f,12.53f,290,107,0,EV(3)|EV(5)},{2465.2f,-1682.8f,12.52f,95,105,2,EV(3)|EV(5)},
    {2515.6f,-1667.7f,12.75f,90,168,4,EV(6)},{2457.4f,-1673.1f,13.55f,270,19,3,EV(6)},{2462.7f,-1671.2f,12.5f,90,13,3,EV(6)},{2463.0f,-1674.3f,12.5f,90,105,3,EV(6)},{2463.2f,-1676.6f,12.5f,90,41,3,EV(6)},{2467.2f,-1671.6f,12.5f,90,106,3,EV(6)},{2468.0f,-1677.2f,12.5f,90,107,3,EV(6)}};
#define NMKI ((int)(sizeof MKI/sizeof*MKI))
static struct{int st,h[NMP],req,ped[NMKI],an,off,near_,preq; unsigned t,pt,pa[NMKI],cool,keb,fwt; float d;}MH;
static int evre(void){ if(svar(1,2516)>=5) return 6; if(svar(1,2508)>=1) return 5; if(svar(1,1832)>=2) return 4; if(svar(1,1832)>=1) return 3; if(svar(1,1808)>=5) return 2; return svar(1,1808)>=1; }
/* two files of movements are shared with the fan house and the missions: who lets one go first must not take it from the others */
static int anim_busy(const char* n,int street){ if(!strcmp(n,"DANCING")){ if(R.anim||T.b&&T.b->type==T_DANCE&&T.st>0||Z.an&&!strcmp(Z.an,n)) return 1; return !street&&(MH.an&2)!=0; } return !street&&(MH.an&1)!=0; }
static void anim_off(const char* n){ if(!anim_busy(n,0)) op(0x4EF,"s",n); }
static void mah_people(int how){                                            /* 0 gone at once, 1 they walk away and belong to the game */
    int i; for(i=0;i<NMKI;i++) if(MH.ped[i]){ int p=MH.ped[i]; MH.ped[i]=0; if(how){ if(!op(0x118,"i",p)){ op(0x687,"i",p); op(0x5DE,"i",p); } op(0x1C2,"i",p); } else op(0x9B,"i",p); }
    if(MH.preq){ tfree(MH.preq); MH.preq=0; } if(MH.an&1) op(0x4EF,"s","GANGS"); if(MH.an&2&&!anim_busy("DANCING",1)) op(0x4EF,"s","DANCING"); MH.an=0; }
static void mah_parts(int mask){
    int i; for(i=0;i<NMP;i++) if(MH.h[i]&&!(mask>>i&1)){ op(0x108,"i",MH.h[i]); MH.h[i]=0; } if(MH.req&&!(mask>>(MH.req-M_MAH)&1)){ tfree(MH.req); MH.req=0; }
    for(i=0;i<NMP;i++) if(!MH.h[i]&&(mask>>i&1)){ int m=M_MAH+i; if(MH.req&&MH.req!=m) tfree(MH.req); MH.req=m; if(!tload(m)) return; op(0x29B,"ifffI",m,MBX,MBY,MBZ,&MH.h[i]); tfree(m); MH.req=0; return; } }
static void mah_forget(void){ memset(&MH,0,sizeof MH); MH.st=-1; w_lamps(1); fest_music(0); }
static void mah_lamps(int off){ if(off!=MH.off||off){ MH.off=off; w_lamps(!off); } }
static void mah_act(int i){
    static const char* const TK[4]={"prtial_gngtlkA","prtial_gngtlkB","prtial_gngtlkD","prtial_gngtlkG"}; static const char* const DN[5]={"dnce_M_a","dnce_M_b","dnce_M_c","dnce_M_d","dnce_M_e"}; int a=MKI[i].a,p=MH.ped[i]; if(a==4) return;
    if(a==3) op(0x605,"issfiiiii",p,DN[rnd(5)],"DANCING",4.,1,0,0,0,-1); else op(0x605,"issfiiiii",p,a==0||MH.st==0?"smkcig_prtl":a==1?"drnkbr_prtl":TK[rnd(4)],"GANGS",4.,1,0,0,0,-1); MH.pa[i]=g.now+(a==2?4200+rnd(2600):9000+rnd(6000)); }
static void mah_crowd(void){
    int i,n=0,dead=0,need_=0; for(i=0;i<NMKI;i++){ if(MH.ped[i]){ n++; if(op(0x118,"i",MH.ped[i])) dead=1; } if(MKI[i].st>>MH.st&1) need_|=MKI[i].a==3?2:MKI[i].a==4?0:1; }
    if(n&&(dead||g.wanted)){ mah_people(1); MH.cool=g.now+(dead?90000:30000); return; } if(g.wanted||g.now<MH.cool||!g.alive) return;
    if((need_&1)&&!(MH.an&1)){ op(0x4ED,"s","GANGS"); MH.an|=1; } if((need_&2)&&(!(MH.an&2)||g.now-MH.pt>250)){ op(0x4ED,"s","DANCING"); MH.an|=2; MH.pt=g.now; }
    for(i=0;i<NMKI;i++) if(!MH.ped[i]&&(MKI[i].st>>MH.st&1)&&d2(MKI[i].x,MKI[i].y)>(n?6.f:0)){ int m=MKI[i].m; if(MH.preq&&MH.preq!=m) tfree(MH.preq); MH.preq=m; if(!tload(m)) return; op(0x9A,"iifffI",m==13||m==41?5:4,m,MKI[i].x,MKI[i].y,MKI[i].z+.05f,&MH.ped[i]); tfree(m); MH.preq=0; if(!MH.ped[i]) return; op(0x173,"if",MH.ped[i],MKI[i].h); op(0x350,"ii",MH.ped[i],1); MH.pa[i]=g.now+200; return; }
    for(i=0;i<NMKI;i++) if(MH.ped[i]&&(int)(g.now-MH.pa[i])>0){ if(MKI[i].a!=4&&!op(0x4EE,"s",MKI[i].a==3?"DANCING":"GANGS")) continue; mah_act(i); break; } }
static void mah_fire(void){ int i; for(i=0;i<3;i++){ float a=rnd(628)*.01f; fw[i].x=MBX-22+cosf(a)*16; fw[i].y=MBY+sinf(a)*16; fw[i].z=MBZ+34+rnd(14); fw[i].t=g.now+300+i*900; fw[i].c=rnd(4); } fwn=3; }
static void mah_run(void){
    int st,mask=0,b=busy(),out=g.area!=0||fabsf(g.z-MBZ)>120; float d; if(!opt_mah||!modelok(M_MAH)) return; st=evre(); d=MH.d=out?9999:d2(MBX,MBY); if(st!=MH.st){ mah_people(0); MH.st=st; }
    MH.near_=0; if(d>260&&!MH.off&&!MH.h[MP_COP]&&!MH.h[MP_ISIK]&&!MH.h[MP_RESIM]&&!MH.req&&!MH.an){ if(d>1000) return; }
    if(d<(MH.h[MP_COP]||MH.h[MP_ISIK]?195:165)) mask=MPART[st]; if(g.hour<20&&g.hour>=6) mask&=~(P1(ISIKH)|P1(TAKH)|P1(FESTH)); if(b) mask&=g.scene?P1(RESIM):P1(RESIM)|P1(ISIK)|P1(ISIKH); mah_parts(mask);
    if(g.now-MH.t>400){ MH.t=g.now; mah_lamps((st==0||st==4)&&!b&&d<230); }
    if(b||out||d>98) { if(MH.an||MH.preq) mah_people(0); } else if(d<78||MH.an) mah_crowd();
    fest_music(st==6&&!b&&MH.ped[6]&&d<78&&!P.mus&&!g.scene&&g.playing?(1-d/78)*(1-d/78)*(g.kind?.55f:1.f):0);
    if(b||g.area||!g.playing||T.b||R.st) return;
    if(st>(sget(SG)&15)&&d<75&&!ntq){ sset(SG,(sget(SG)&~15)|st); toast(TK_YER,"GROVE STREET",MEV[st].t,MEV[st].s,0,0,0xFF6FE58Eu,CYANC); sound(1058); }
    if(st==6&&d<90&&(g.hour>=20||g.hour<5)&&!fwn&&g.now>MH.fwt){ if(MH.fwt) mah_fire(); MH.fwt=g.now+16000+rnd(14000); }
    if(MH.ped[5]&&!g.kind&&!g.jet&&g.alive&&d2(2513.4f,-1667.7f)<1.5f&&!nq&&!U.st){ if(g.now<MH.keb) return; MH.near_=1; if(g.ku&&!P.on){ static const char* L[4]={"Adana usul\xfc, bol ac\xfdl\xfd. Afiyet olsun!","Lava\xfe\xfd ince, so\xf0""an\xfd sumakl\xfd. Ye, g\xfc\xe7len!","\xde""algam da vereyim mi? Bug\xfcn benden.","Z\xfdrhla \xe7""ekilmi\xfe k\xfdyma bu, dikkat et tutku yapar."}; MH.keb=g.now+40000; op(0x223,"ii",g.ped,(int)g.maxhp); sound(1058); sub("Kebap Ustas\xfd",L[rnd(4)],0); } } }
