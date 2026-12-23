/* scenes: the kinds of play the new story steps are made of. Written in UTF-8, trc.py makes sahne.c. Included by logic.c after tel.c: no game addresses in here.
   Every scene: scene_start() once, scene() every frame until it calls finish(); zend() gives everything back, whatever happened. */
static void mark(int id,float x,float y,float z,float r);                  /* the game's own column of light on the ground, for this frame */
enum{GM_YOK,GM_LISTE,GM_TUS,GM_ARIYOR,GM_GELEN,GM_KONUS,GM_SINYAL,GM_KAM};  /* what a mission shows on the phone */
#define OPTW_ 470
enum{ZU_YOK,ZU_SEC,ZU_KILIT,ZU_KABLO,ZU_SIFRE,ZU_HAFIZA,ZU_NABIZ,ZU_DENGE,ZU_HAT};
#define NZP 10
#define NZO 8
#define PI_ 3.14159265f
typedef struct{int h,bl,st,k,f;float x,y,z,ax,ay,az,bx,by,bz;unsigned t;}ZP;
static struct{
    int go,foot,ns,n,no,nc,nm,fz,ui,held,told,alarm,hint; unsigned ts,t1,t2,t3,ut; float r0,sx[20],sy[20]; int hid;
    ZP p[NZP],o[NZO],c[4]; int cd[4],cp[4],mod[7]; const char* an; float v,w,m,q,f[8]; int k,err,pos,len,wp,seq[16],in[16],perm[3],dq,ds,grid[8][6]; char num[8],dial[8]; const char* nm5[5]; int sel; char note[3][64]; unsigned nt; const char* fmt; }Z;
static struct{int on;float x,y,z,h;}ZK;                                     /* a step that starts again keeps its place */
static struct{int h;unsigned t;}FX_[4];
static void fx(const char* n,float x,float y,float z){ int i; for(i=0;i<4&&FX_[i].h;i++); if(i==4) return; op(0x64B,"sfffiI",n,x,y,z,1,&FX_[i].h); if(FX_[i].h){ op(0x64C,"i",FX_[i].h); FX_[i].t=g.now; } }
static void proof(ZP* p,int on);
static void fx_run(int all){ int i; for(i=0;i<4;i++) if(FX_[i].h&&(all||g.now-FX_[i].t>2600)){ op(0x650,"i",FX_[i].h); FX_[i].h=0; } }
static void ZK_off(void){ ZK.on=0; }
static int kiphead(void){ return Z.fz||(P.selfie&&P.gm==GM_KAM); }          /* the player stands still because of us, not because of the game */
static void sahne_forget(void){ if(Z.fz) P.fz=1; memset(&Z,0,sizeof Z); memset(FX_,0,sizeof FX_); ZK.on=0; }
static float hyp(float x,float y){ return sqrtf(x*x+y*y); }
static int sees(float x,float y,float z,float X,float Y,float Z_){ return op(0x6BD,"ffffffiiiii",x,y,z,X,Y,Z_,1,0,0,0,0); }
static int need(int m){ int i; if(m<=0) return 1; for(i=0;i<Z.nm&&Z.mod[i]!=m;i++); if(i==Z.nm){ if(Z.nm>=7) return 0; Z.mod[Z.nm++]=m; } return tload(m); }
static int wmod(int w){ static const short W[][2]={{4,335},{8,339},{9,341},{16,342},{18,344},{2,333},{3,334},{5,336},{6,337},{7,338},{22,346},{23,347},{24,348},{25,349},{28,352},{29,353},{30,355},{31,356},{32,372}}; int i; for(i=0;i<(int)(sizeof W/sizeof*W);i++) if(W[i][0]==w) return W[i][1]; return 0; }
static void zfz(int on){ if(on!=Z.fz){ Z.fz=on; ctrl(!on); } }
static int gone(ZP* p){ return !p->h||op(0x118,"i",p->h); }
static int zpos(ZP* p){ if(gone(p)) return 0; op(0xA0,"iFFF",p->h,&p->x,&p->y,&p->z); return 1; }
static float kolay(void){ int f=T.b&&ISMAIN(T.b)&&CH.gate>=0?CH.fail:0; return 1+.22f*(f>3?3:f); }    /* a step that was lost gets a little easier every time */
static float ziyan(void){ return (opt_zor?1.f:.72f)/kolay(); }                        /* how strict the meters are */
static void meter(float v,float m,const char* f,int x){ show(v,m,10); sprintf(U.note,f,x); }
static int spot(float cx,float cy,float cz,float a,float D,float* x,float* y,float* z){        /* a place to stand about D metres from there: a footpath point, else open ground of the same height */
    float ex=cx+cosf(a)*D,ey=cy+sinf(a)*D,gz=0; int i; *x=*y=*z=0; op(0x2C0,"fffFFF",ex,ey,cz,x,y,z);
    if((!*x&&!*y)||hyp(*x-ex,*y-ey)>D*.4f+5||fabsf(*z-cz)>6){ op(0x2CE,"fffF",ex,ey,cz+2.5f,&gz); if(fabsf(gz-cz)>2.2f||!sees(cx,cy,cz+1.4f,ex,ey,gz+1.2f)) return 0; *x=ex; *y=ey; *z=gz; }
    for(i=0;i<Z.ns;i++) if(hyp(Z.sx[i]-*x,Z.sy[i]-*y)<5) return 0; if(Z.ns<20){ Z.sx[Z.ns]=*x; Z.sy[Z.ns++]=*y; } return 1; }
static int spots(float cx,float cy,float cz,float a0,float D0,float D1,float* x,float* y,float* z){ int i; for(i=0;i<7;i++) if(spot(cx,cy,cz,a0+(i?(rnd(628)*.01f):0),D0+rnd((int)(D1-D0)+1),x,y,z)) return 1; return 0; }
static ZP* zped(int type,int model,float x,float y,float z,float h){ ZP* p=Z.p+Z.n; if(Z.n>=NZP) return 0; memset(p,0,sizeof *p); op(0x9A,"iifffI",type,model,x,y,z,&p->h); if(!p->h) return 0; Z.n++; p->x=x; p->y=y; p->z=z; op(0x173,"if",p->h,fmodf(h+720,360)); return p; }
static void zfoe(ZP* p,int wep,int who){ if(wep>1) op(0x1B2,"iii",p->h,wep,9999); op(0x2E2,"ii",p->h,opt_zor?42:24); if(opt_zor) op(0x223,"ii",p->h,140); op(0x5E2,"ii",p->h,who); if(!p->bl) op(0x187,"iI",p->h,&p->bl); renk(p->bl,B_DUSMAN); p->t=g.now; }
static ZP* zobj(int model,float x,float y,float z,int blip){ ZP* o=Z.o+Z.no; if(Z.no>=NZO) return 0; memset(o,0,sizeof *o); op(0x29B,"ifffI",model,x,y,z,&o->h); if(!o->h) return 0; Z.no++; o->x=x; o->y=y; o->z=z; op(0x382,"ii",o->h,0); if(blip){ op(0x18A,"fffI",x,y,z,&o->bl); if(o->bl){ renk(o->bl,B_ESYA); op(0x168,"ii",o->bl,2); } } return o; }
static void odel(ZP* o){ unblip(&o->bl); if(o->h){ op(0x108,"i",o->h); o->h=0; } }
static int zcar(int model,int drv,float x,float y,float z,float h){ int i=Z.nc; if(i>=4) return -1; memset(Z.c+i,0,sizeof(ZP)); op(0xA5,"ifffI",model,x,y,z+1,&Z.c[i].h); if(!Z.c[i].h) return -1; Z.nc++; Z.c[i].x=x; Z.c[i].y=y; Z.c[i].z=z; Z.cd[i]=Z.cp[i]=0; op(0x175,"if",Z.c[i].h,h); op(0x129,"iiiI",Z.c[i].h,drv>=280&&drv<=288?6:20,drv,&Z.cd[i]); return i; }
static int cgone(int i){ return op(0x119,"i",Z.c[i].h)||op(0x118,"i",Z.cd[i]); }
static void cpos(int i){ op(0xAA,"iFFF",Z.c[i].h,&Z.c[i].x,&Z.c[i].y,&Z.c[i].z); }
static void zend(int res){                                                  /* gives everything back */
    int i; if(P.gm){ P.gm=0; if(P.on) tel_close(); } zfz(0); U.rn=0; if(Z.hid&&Z.p->h) op(0x337,"ii",Z.p->h,1); if(Z.n&&Z.p->f==1&&!gone(Z.p)&&T.b&&T.b->type==T_REIS) proof(Z.p,0);
    for(i=0;i<Z.n;i++){ ZP* p=Z.p+i; unblip(&p->bl); if(!p->h) continue; if(!op(0x118,"i",p->h)&&!op(0xDF,"i",p->h)){ op(0x687,"i",p->h); if(p->st==77&&res!=1) op(0x5DD,"iifi",p->h,g.ped,90.,20000); else op(0x5DE,"i",p->h); } op(0x1C2,"i",p->h); p->h=0; }
    for(i=0;i<Z.nc;i++){ unblip(&Z.c[i].bl); if(Z.cp[i]){ if(!op(0x118,"i",Z.cp[i])) op(0x687,"i",Z.cp[i]); op(0x1C2,"i",Z.cp[i]); } if(Z.cd[i]){ if(!op(0x118,"i",Z.cd[i])) op(0x687,"i",Z.cd[i]); op(0x1C2,"i",Z.cd[i]); } if(Z.c[i].h){ if(!op(0x119,"i",Z.c[i].h)){ op(0xAF,"ii",Z.c[i].h,1); op(0xAD,"if",Z.c[i].h,14.); } op(0x1C3,"i",Z.c[i].h); } }
    for(i=0;i<Z.no;i++) odel(Z.o+i); if(Z.held){ op(0x687,"i",g.ped); if(Z.wp) op(0x1B9,"ii",g.ped,Z.wp); } if(Z.an){ const char* a_=Z.an; Z.an=0; if(strcmp(a_,"DANCING")) op(0x4EF,"s",a_); else anim_off(a_); } for(i=0;i<Z.nm;i++) tfree(Z.mod[i]); memset(&Z,0,sizeof Z); }
static int late(int ms){ if(g.now-Z.ts>(unsigned)ms){ finish(3); return 1; } return 0; }
/* ---- the way to the place of a scene: 1 when the player is there (and has left the car when it is played on foot) ------------------------------------------ */
#define TAM(b) (((b)->type==T_KILIT||(b)->type==T_SIFRE||(b)->type==T_KABLO||(b)->type==T_HAFIZA)&&(b)->z!=0)      /* a real door or panel: its exact place, on foot */
static int zgo(float rad,int foot){
    const BEAT* b=T.b; float x,y,z,h,r; int i,tam=TAM(b); static const float K[4]={1,.75f,1.3f,.55f}; if(Z.go==3) return 1; T.run=g.now;
    if(Z.go==0){
        if(ZK.on){ T.ox=ZK.x; T.oy=ZK.y; T.oz=ZK.z; T.oh=ZK.h; T.airb=1; } else if(tam){ T.ox=b->x; T.oy=b->y; T.oz=b->z; T.oh=b->h; T.airb=1; } else if(b->x||b->y){ T.ox=b->x; T.oy=b->y; T.oz=g.z; T.airb=0; }
        else if(b->h>0){ if(g.now<T.s2) return 0; T.s2=g.now+400; if(!ahead(b->h*K[T.n++&3],&x,&y,&z,&h)){ if(g.now-T.t0>15000) finish(3); return 0; } T.ox=x; T.oy=y; T.oz=z; T.oh=h; T.airb=1; }
        else { T.ox=g.x; T.oy=g.y; T.oz=g.z-1; T.oh=atan2f(g.hy,g.hx)*57.29578f-90; Z.go=2; }
        if(!Z.go){ Z.go=1; Z.r0=d2(T.ox,T.oy)+1; blipat(T.ox,T.oy,T.oz); } T.n=0; }
    r=d2(T.ox,T.oy);
    if(Z.go==1){
        if(!T.airb&&r<90){ T.airb=1; if(node(T.ox,T.oy,g.z,&x,&y,&z,&h)&&fabsf(x-T.ox)<28&&fabsf(y-T.oy)<28){ T.ox=x; T.oy=y; T.oz=z; T.oh=h; unblip(&T.blip); blipat(x,y,z); } else { float gz=0; op(0x2CE,"fffF",T.ox,T.oy,g.z+4,&gz); T.oz=fabsf(gz-g.z)<8?gz:g.z-1; } }
        if(r>Z.r0+420&&!(b->x||b->y)&&!ZK.on){ unblip(&T.blip); Z.go=0; return 0; }
        if(r<230) mark(0,T.ox,T.oy,T.oz,g.kind?3.6f:1.6f); show(Z.r0-r,Z.r0,8);
        if(r<(tam?g.kind?17.f:1.9f:g.kind?rad:rad*.5f)&&fabsf(g.z-T.oz)<9&&g.spd<9) T.fx+=g.dt; else T.fx=0; if(T.fx<.35f) return 0; Z.go=2; unblip(&T.blip); ZK.on=1; ZK.x=T.ox; ZK.y=T.oy; ZK.z=T.oz; ZK.h=T.oh; sound(1058); }
    if(tam&&!g.kind&&!g.jet&&r>1.9f){ if(!T.blip) blipat(T.ox,T.oy,T.oz); mark(0,T.ox,T.oy,T.oz,1.2f); show(0,1,4); if(r>60){ unblip(&T.blip); Z.go=0; } return 0; }
    if((foot||tam)&&(g.kind||g.jet)){ if(!Z.told){ Z.told=1; nq=0; sub("\xddPUCU","Ara\xe7tan in, buradan sonras\xfd yaya.",0); } if(r>60){ Z.go=0; Z.told=0; } show(0,1,4); return 0; }
    if(tam){ unblip(&T.blip); op(0x173,"if",g.ped,T.oh); }
    Z.go=3; Z.ts=g.now; T.run=g.now; for(i=0;i<Z.ns;i++); Z.sx[0]=T.ox; Z.sy[0]=T.oy; Z.ns=1; return 1; }
/* ---- talking: the other side says something, the player picks one of three ways to answer ---------------------------------------------------------------------- */
#define SEC_MS 11000u
static int talk(void){                                                      /* 0 goes on, 1 ended well, 2 ended badly */
    const DLG* d=dlg+T.b->ref; const DQ* q=d->q+Z.dq; int i,k,j;
    switch(Z.ds){
        case 0: if(d->open&&*d->open) sub(d->who,d->open,0); Z.ds=1; return 0;
        case 1: if(Z.dq>=d->n){ if(d->close&&*d->close) sub(d->who,d->close,0); Z.ds=5; return 0; } sub(d->who,q->q,0); for(i=0;i<3;i++) Z.perm[i]=i; for(i=2;i>0;i--){ k=rnd(i+1); j=Z.perm[i]; Z.perm[i]=Z.perm[k]; Z.perm[k]=j; } Z.ds=2; Z.ut=g.now; return 0;
        case 2: if(U.st==q->q||(!nq&&!U.st)||g.now-Z.ut>14000){ if(U.st!=q->q){ U.sw=d->who; U.st=q->q; U.stask=0; U.s0=g.now; } U.s1=g.now+SEC_MS; Z.ds=3; Z.ut=g.now; Z.ui=ZU_SEC; sound(1083); } return 0;
        case 3: if(g.dig<1||g.dig>3){ if(g.now-Z.ut<SEC_MS) return 0; k=-1; } else k=Z.perm[g.dig-1]; Z.ui=0; U.st=0; if(k==q->ok){ sound(1058); if(q->r&&*q->r) sub(d->who,q->r,0); } else { Z.err++; sound(1085); sub(d->who,k<0?"Alo? Orada m\xfds\xfdn? Bir \xfe""ey s\xf6ylesene!":d->bad,0); } Z.dq++; Z.ds=Z.err>d->n/2?6:1; return 0;
        case 5: case 6: if(nq||U.st) return 0; return Z.ds==5?1:2; } return 0; }
/* ---- phone calls ---------------------------------------------------------------------------------------------------------------------------------------- */
/* who is in the phone during which missions: only people already met, nobody who is gone by then */
static const struct{const char* n;unsigned char a,b;}HAVUZ[]={{"Emmet",17,112},{"Kendl",11,112},{"Jethro",50,112},{"Dwaine",50,112},{"Zero",50,112},{"Cesar",20,112},{"Woozie",49,112},{"The Truth",47,112},{"Sweet",11,38},{"Sweet",105,112},{"OG Loc",28,38},{"Madd Dogg",96,112},{"Rosenberg",89,112},{"Catalina",42,48},{"Jizzy",60,65},{"Kurye Necati",11,112},{"Big Smoke",11,38},{"Ryder",13,38},{"Berber",11,112},{"Tamirci",11,112},{"Taksi dura\xf0\xfd",11,112},{"Ammu-Nation",11,112}};
#define NHV ((int)(sizeof HAVUZ/sizeof*HAVUZ))
static void ara(void){
    const BEAT* b=T.b; const DLG* d=dlg+b->ref; int i,j,k,mode=b->a; if(!opt_tel){ k=talk(); if(k) finish(k); return; }
    if(T.st==0){ T.st=1; Z.t1=g.now; Z.t3=g.now; if(mode==0){ Z.sel=rnd(5); for(i=0;i<5;i++) Z.nm5[i]=0; Z.pos=rnd(5); Z.nm5[Z.pos]=d->who; for(i=0;i<5;i++) while(!Z.nm5[i]){ int q=rnd(NHV),mn=cm>=0?mno[cm]:112; const char* n=HAVUZ[q].n; if(mn<HAVUZ[q].a||mn>HAVUZ[q].b) continue; for(j=0;j<5&&!(Z.nm5[j]&&!strcmp(Z.nm5[j],n));j++); if(j==5) Z.nm5[i]=n; } } }
    if(T.st==1){
        P.gm=mode==2?GM_GELEN:mode==1?GM_TUS:GM_LISTE; if(mode==2&&g.now-Z.t2>1100){ Z.t2=g.now; sound(1083); } show(0,1,4); if(g.now-Z.t3>16000&&!nq&&!U.st&&!P.on){ static char h[90]; Z.t3=g.now; sprintf(h,mode==2?"Telefon \xe7""al\xfdyor: %s tu\xfeuyla a\xe7, Enter'la yan\xfdtla.":"Telefonu %s tu\xfeuyla a\xe7.",telname); sub("\xddPUCU",h,0); }
        if(!P.on) return; if(mode==2){ if(g.pok){ T.st=3; T.run=g.now; } return; } if(g.now<Z.ut) return;
        if(mode==0){ if(g.pu||g.pd){ Z.sel=(Z.sel+(g.pd?1:4))%5; sound(1083); } if(g.pok){ if(Z.sel==Z.pos){ T.st=2; Z.t1=g.now; } else { Z.err++; Z.ut=g.now+1300; ptell("Yanl\xfd\xfe ki\xfei. Kimi arayacakt\xfdn?",0); if(Z.err>=3) finish(2); } } return; }
        k=(int)strlen(Z.dial); if(g.dig>=0&&k<4){ Z.dial[k]=(char)('0'+g.dig); Z.dial[k+1]=0; sound(1083); } if(g.pbk&&k) Z.dial[k-1]=0; if(g.pok){ if(k<4) ptell("D\xf6rt rakam gir.",0); else if(!strcmp(Z.dial,Z.num)){ T.st=2; Z.t1=g.now; } else { Z.err++; *Z.dial=0; ptell("Bu numara yanl\xfd\xfe.",0); if(Z.err>=3) finish(2); } }
        if(T.b&&g.now-Z.t1>17000&&!nq&&!U.st){ Z.t1=g.now; sub(b->who,Z.fmt,0); } return; }
    if(T.st==2){ P.gm=GM_ARIYOR; if((g.now-Z.t1)/900!=(g.now-Z.t1-(unsigned)(g.dt*1000)-1)/900) sound(1083); if(g.now-Z.t1<2500) return; T.st=3; Z.err=0; T.run=g.now; }
    P.gm=GM_KONUS; if(P.cline==0){ P.cline=1; P.callt=g.now; } T.run=g.now; show(0,1,4); k=talk(); if(k){ P.cline=0; finish(k); } }
static void soru(void){ int k; T.run=g.now; show(0,1,4); k=talk(); if(k) finish(k); }
/* ---- somebody waits at the place and wants to talk; if it goes wrong he may pick a fight ----------------------------------------------------------------------- */
static void konus(void){
    const BEAT* b=T.b; ZP* p=Z.p; float x,y,z; int k; if(!T.st&&Z.go<3&&Z.go>0&&d2(T.ox,T.oy)<160&&T.airb) need(b->a);
    if(!Z.n){ if(Z.go==1&&T.airb&&d2(T.ox,T.oy)<150&&need(b->a)){ float a=T.oh*.0174533f,gz=0; x=T.ox+cosf(a)*5.5f; y=T.oy+sinf(a)*5.5f; op(0x2CE,"fffF",x,y,T.oz+3,&gz); if(fabsf(gz-T.oz)>3) gz=T.oz; p=zped(4,b->a,x,y,gz+.2f,T.oh+90); } }
    if(!zgo(8,0)) return;
    if(!Z.n){ if(late(9000)) return; if(!need(b->a)) return; if(!spots(g.x,g.y,g.z-1,atan2f(g.hy,g.hx),4,7,&x,&y,&z)) return; zped(4,b->a,x,y,z+.1f,0); return; }
    if(T.st==0){ T.st=1; Z.ts=g.now; if(!gone(p)) op(0x639,"ii",p->h,g.ped); }
    if(T.st==1){ if(gone(p)){ finish(b->b?1:3); return; } zpos(p); if(d2(p->x,p->y)>30){ finish(2); return; } T.run=g.now; show(0,1,4); k=talk(); if(k==1) finish(1); else if(k==2){ if(!b->b){ finish(2); return; } T.st=2; Z.ts=g.now; sub("","Konu\xfema kavgaya d\xf6nd\xfc!",0); } return; }
    if(T.st==2){ if(!need(wmod(b->b))) return; if(gone(p)){ T.st=3; } else zfoe(p,b->b,g.ped); T.st=3; T.run=g.now; return; }
    if(gone(p)){ finish(1); return; } zpos(p); if(g.now-p->t>7000){ p->t=g.now; op(0x5E2,"ii",p->h,g.ped); } show(0,1,4); if(d2(p->x,p->y)>90) finish(2); }
/* ---- listening to two people without being noticed ----------------------------------------------------------------------------------------------------------- */
static void dinle(void){
    const BEAT* b=T.b; const DLG* d=dlg+b->ref; float x,y,z,r; int k,L; if(!zgo(8,1)) return;
    if(T.st==0){ if(late(15000)) return; if(!need(b->a)||!need(b->b)) return; if(!spots(T.ox,T.oy,T.oz,atan2f(g.hy,g.hx),22,30,&x,&y,&z)) return; if(!zped(4,b->a,x,y,z+.1f,0)||!zped(4,b->b,x+1.1f,y+.3f,z+.1f,0)) return; op(0x677,"iiii",Z.p[0].h,Z.p[1].h,1,1); op(0x677,"iiii",Z.p[1].h,Z.p[0].h,0,1); op(0x187,"iI",Z.p[0].h,&Z.p[0].bl); renk(Z.p[0].bl,B_HEDEF); T.st=1; T.run=g.now; return; }
    if(T.st==1){
        if(!zpos(Z.p)||gone(Z.p+1)){ finish(2); return; } r=d2(Z.p->x,Z.p->y); if(r>6&&r<11&&!g.kind) T.best+=g.dt; if(r<5.2f||(r<12&&g.spd>12)||(r<14&&g.kind)) Z.m+=g.dt*60*ziyan(); else if(Z.m>0) Z.m-=g.dt*14; if(Z.m>=100){ finish(2); return; }
        L=(int)(T.best/b->c*d->n); if(L>=d->n) L=d->n-1; if(L>=Z.k&&T.best>.2f){ sub(d->who,d->q[Z.k].r,0); Z.k++; }
        if(Z.m>25) meter(Z.m,100,"\xde\xfcphe %%%d",(int)Z.m); else { meter(T.best,(float)b->c,r>=11?"Yakla\xfe, sesler duyulmuyor":r<=6?"Fazla yak\xfdns\xfdn, geri \xe7""ekil":"Dinliyorsun",0); }
        if(T.best>=b->c&&!nq&&!U.st){ T.st=2; Z.dq=d->n-1; Z.ds=1; } return; }
    T.run=g.now; show(0,1,4); k=talk(); if(k) finish(Z.err?2:1); }
/* ---- proof: pictures with the phone's back camera ----------------------------------------------------------------------------------------------------------------- */
static void kanit(void){
    const BEAT* b=T.b; float x,y,z,r,best=99; int i,hit=-1,n=b->c<1?1:b->c>4?4:b->c; if(!opt_tel){ finish(3); return; } if(!zgo(8,1)) return;
    if(T.st==0){ if(late(15000)&&!Z.n) return; if(!need(b->a)||(b->b&&!need(b->b))) return; if(g.now-Z.ts>12000&&Z.n){ T.st=1; T.run=g.now; return; } if(!spots(T.ox,T.oy,T.oz,Z.n*(6.28f/n)+rnd(100)*.01f,20,32,&x,&y,&z)) return; if(!zped(4,b->b&&(Z.n&1)?b->b:b->a,x,y,z+.1f,(float)rnd(360))) return; i=Z.n-1; op(0x187,"iI",Z.p[i].h,&Z.p[i].bl); renk(Z.p[i].bl,B_HEDEF); if(i&1) op(0x729,"ii",Z.p[i].h,1); else op(0x638,"ii",Z.p[i].h,1); if(Z.n>=n){ T.st=1; T.run=g.now; } return; }
    P.gm=GM_KAM; gm_=1; n=Z.n; for(i=0;i<Z.n;i++){ if(Z.p[i].k) continue; if(!zpos(Z.p+i)){ finish(2); return; } r=d2(Z.p[i].x,Z.p[i].y); if(r<best) best=r; }
    if(best<8.5f) Z.m+=g.dt*45*ziyan(); else if(Z.m>0) Z.m-=g.dt*12; if(Z.m>=100){ for(i=0;i<Z.n;i++) Z.p[i].st=77; finish(2); return; }
    if(P.on&&P.selfie==2){ float cx=cosf(P.yaw),cy=sinf(P.yaw); r=.24f;      /* what stands in the middle of the picture */
        for(i=0;i<Z.n;i++) if(!Z.p[i].k){ float dx=Z.p[i].x-g.x,dy=Z.p[i].y-g.y,l=hyp(dx,dy),dz=Z.p[i].z+.2f-(g.z+.62f),a; if(l<1||l>48) continue; a=(dx*cx+dy*cy)/l; a=acosf(a>1?1:a<-1?-1:a)+fabsf(atan2f(dz,l)-P.pit)*.6f; if(a<r&&sees(g.x,g.y,g.z+.62f,Z.p[i].x,Z.p[i].y,Z.p[i].z+.6f)){ r=a; hit=i; } } Z.sel=hit+1; }
    if(P.on&&P.selfie==2&&P.shot&&P.shot!=Z.t1){ Z.t1=P.shot;
        if(hit<0){ Z.err++; nq=0; U.st=0; sub("\xddPUCU","Hedef kadrajda de\xf0il. Onu ortala, sonra \xe7""ek.",0); } else { Z.p[hit].k=1; unblip(&Z.p[hit].bl); T.n++; sound(1138); } }
    if(Z.m>25) meter(Z.m,100,"Fark ediliyorsun %%%d",(int)Z.m); else show((float)T.n,(float)n,0); if(T.n>=n&&!P.shot) finish(1); if(T.b&&!P.on&&!Z.hint&&g.now-Z.ts>5000&&!nq&&!U.st){ static char h[80]; Z.hint=1; sprintf(h,"%s tu\xfeu kameray\xfd a\xe7""ar. Oklarla \xe7""evir, Enter'la \xe7""ek.",telname); sub("\xddPUCU",h,0); } }
/* ---- a hidden source: only the strength of the signal on the phone helps ------------------------------------------------------------------------------------------- */
static void sinyal(void){
    const BEAT* b=T.b; float x,y,z,h,r; int i; if(!zgo(10,0)) return; if(T.st==0){ if(late(14000)) return; if(b->c&&!need(b->c)) return; for(i=0;i<6;i++){ float a=rnd(628)*.01f,D=b->a*(.65f+rnd(35)*.01f); if(b->b?spot(T.ox,T.oy,T.oz,a,D,&x,&y,&z):(node(T.ox+cosf(a)*D,T.oy+sinf(a)*D,T.oz,&x,&y,&z,&h)&&d2(x,y)>b->a*.4f&&fabsf(z-T.oz)<18)) break; } if(i==6) return;
        Z.f[0]=x; Z.f[1]=y; Z.f[2]=z; Z.f[3]=hyp(x-T.ox,y-T.oy)+25; T.st=1; T.run=g.now; return; }
    P.gm=GM_SINYAL; r=d2(Z.f[0],Z.f[1]); Z.v=1-r/Z.f[3]; if(Z.v<0)Z.v=0; if(Z.v>1)Z.v=1; meter(Z.v,1,"Sinyal %%%d",(int)(Z.v*100)); if(g.now-Z.t2>(unsigned)(180+(1-Z.v)*(1-Z.v)*1900)){ Z.t2=g.now; sound(1083); }
    if(r<14&&!Z.no&&b->c) zobj(b->c,Z.f[0],Z.f[1],Z.f[2]+.4f,1); if(r<(g.kind?7.f:3.2f)&&fabsf(g.z-Z.f[2])<9) finish(1); }
/* ---- small games on a panel ---------------------------------------------------------------------------------------------------------------------------------------- */
static int press(void){ return g.pok||g.psp||g.ku; }
static int panelgo(int ui){ if(!zgo(8,0)) return 0; if(g.kind&&g.spd>8&&!Z.fz) return 0; if(!Z.fz){ zfz(1); T.run=g.now; Z.ui=ui; Z.ut=g.now; Z.nt=g.now; return 2; } return 1; }
static float pintol(void){ return (opt_zor?.1f:.13f)*kolay(); }
static float pinat(int i){ return .5f+.46f*sinf((g.now-Z.nt)*.001f*(2.f+.45f*i)*Z.w+i*1.7f); }
static void kilit(void){                                                    /* the pins of a lock: stop each one in the green field */
    const BEAT* b=T.b; int i,n=b->a,k=panelgo(ZU_KILIT); if(!k) return; if(k==2){ Z.w=(b->b?b->b*.1f:1)*(opt_zor?1.f:.75f); for(i=0;i<n;i++) Z.f[i]=.25f+rnd(50)*.01f; Z.len=n; }
    if(press()&&g.now-Z.ut>260){ float d=fabsf(pinat(Z.pos)-Z.f[Z.pos]); Z.ut=g.now; if(d<pintol()){ Z.pos++; sound(1138); } else { Z.err++; sound(1085); if(Z.pos) Z.pos--; Z.t1=g.now; } }
    show((float)Z.pos,(float)n,0); if(Z.pos>=n) finish(1); else if(Z.err>=5) finish(2); }
static const char* const RENK[6]={"K\xfdrm\xfdz\xfd","Mavi","Sar\xfd","Ye\xfeil","Beyaz","Mor"};
static void kablo(void){                                                    /* wires: three lines tell the order, one wire must stay whole */
    const BEAT* b=T.b; int i,j,n=b->a<4?4:b->a>5?5:b->a,k=panelgo(ZU_KABLO); if(!k) return;
    if(k==2){ int c[6],v=rnd(3); const char* C[6]; for(i=0;i<6;i++) c[i]=i; for(i=5;i>0;i--){ j=rnd(i+1); k=c[i]; c[i]=c[j]; c[j]=k; } for(i=0;i<n;i++) Z.seq[i]=c[i]; for(i=0;i<n;i++) Z.in[i]=c[i]; for(i=n-1;i>0;i--){ j=rnd(i+1); k=Z.in[i]; Z.in[i]=Z.in[j]; Z.in[j]=k; } for(i=0;i<n;i++) C[i]=RENK[c[i]]; Z.len=n;     /* seq: order to cut, the last one stays */
        sprintf(Z.note[0],"%s kabloya sak\xfdn dokunma.",C[n-1]);
        if(n==4){ if(v==0){ sprintf(Z.note[1],"%s en son kesilir.",C[2]); sprintf(Z.note[2],"%s, %s kablodan \xf6nce gelir.",C[0],C[1]); } else if(v==1){ sprintf(Z.note[1],"%s ne ilk ne de son.",C[1]); sprintf(Z.note[2],"%s kesilince i\xfe biter.",C[2]); } else { sprintf(Z.note[1],"%s ile ba\xfela.",C[0]); sprintf(Z.note[2],"%s, %s kablodan sonra gelir.",C[2],C[1]); } }
        else { if(v==0){ sprintf(Z.note[1],"%s ile ba\xfela, %s ile bitir.",C[0],C[3]); sprintf(Z.note[2],"%s, %s kablodan \xf6nce gelir.",C[1],C[2]); } else if(v==1){ sprintf(Z.note[1],"%s en son. %s ikinci s\xfdrada.",C[3],C[1]); sprintf(Z.note[2],"%s kablodan sonra %s kesilir.",C[1],C[2]); } else { sprintf(Z.note[1],"%s, %s kablodan hemen sonra gelir.",C[1],C[0]); sprintf(Z.note[2],"%s \xfc\xe7\xfcnc\xfc, %s d\xf6rd\xfcnc\xfc.",C[2],C[3]); } } return; }
    if(g.dig>=1&&g.dig<=n&&Z.in[g.dig-1]>=0){ int c=Z.in[g.dig-1]; if(c==Z.seq[Z.pos]){ Z.in[g.dig-1]=-1-c; Z.pos++; sound(1138); } else { sound(1085); fx("EXPLOSION_SMALL",T.ox,T.oy,T.oz+.5f); finish(2); return; } }
    show((float)Z.pos,(float)(n-1),0); if(Z.pos>=n-1) finish(1); }
static void sifre(void){                                                    /* a code: after every try the right digits are marked */
    const BEAT* b=T.b; int i,j,n=b->a==4?4:3,mx_=b->b?b->b:6,k=panelgo(ZU_SIFRE); if(!k) return; if(mx_>8) mx_=8; if(k==2){ for(i=0;i<n;i++){ do{ Z.seq[i]=1+rnd(6); for(j=0;j<i&&Z.seq[j]!=Z.seq[i];j++); }while(j<i); } Z.len=n; Z.k=mx_; }
    if(g.pbk&&Z.pos){ Z.pos--; sound(1084); } if(g.dig>=1&&g.dig<=6&&Z.pos<n){ Z.grid[Z.err][Z.pos++]=g.dig; sound(1083); if(Z.pos==n){ int ok=0; for(i=0;i<n;i++) ok+=Z.grid[Z.err][i]==Z.seq[i]; Z.err++; Z.pos=0; if(ok==n){ finish(1); return; } sound(1085); if(Z.err>=mx_){ finish(2); return; } } }
    show((float)Z.err,(float)mx_,10); sprintf(U.note,"%d deneme kald\xfd",mx_-Z.err); }
static void hafiza(void){                                                   /* lights to repeat with the arrows, one more every round */
    const BEAT* b=T.b; int i,n=b->a,k=panelgo(ZU_HAFIZA),d; unsigned st=(unsigned)((opt_zor?430:560)*kolay()),e; if(!k) return; if(n>10) n=10; if(k==2){ for(i=0;i<n;i++) Z.seq[i]=rnd(4); Z.len=3; Z.t1=g.now+900; Z.ds=0; }
    if(Z.ds==0){ e=g.now>Z.t1?g.now-Z.t1:0; if(e/st>=(unsigned)Z.len){ Z.ds=1; Z.pos=0; Z.t2=g.now; } else if((int)(e/st)!=Z.sel-1&&g.now>Z.t1){ Z.sel=(int)(e/st)+1; sound(1083); } }
    else { d=g.pu?0:g.pr?1:g.pd?2:g.pl?3:-1; if(d>=0){ Z.t3=g.now; Z.k=d+1; if(d==Z.seq[Z.pos]){ Z.pos++; sound(1138); if(Z.pos>=Z.len){ if(Z.len>=n){ finish(1); return; } Z.len++; Z.ds=0; Z.sel=0; Z.t1=g.now+900; } } else { sound(1085); if(++Z.err>=3){ finish(2); return; } Z.ds=0; Z.sel=0; Z.t1=g.now+1100; } } }
    show((float)(Z.len-3),(float)(n-2),0); U.cp=(float)(Z.len-3); }
#define NBEAT_ 700.f
static void nabiz(void){                                                    /* the rhythm of a heart: press when the mark is on the line */
    const BEAT* b=T.b; int k=panelgo(ZU_NABIZ); float per,ph; if(!k) return; if(k==2){ Z.v=0; Z.w=opt_zor?1.15f:.95f; Z.k=-1; } Z.v+=g.dt*Z.w*(1+Z.pos*.02f); per=.95f; ph=Z.v/per; Z.q=ph-floorf(ph); k=(int)floorf(ph+.5f);
    if(press()){ float d=fabsf(ph-k)*per; if(d<.15f*kolay()&&k!=Z.k&&k>0){ Z.pos++; Z.k=k; Z.t1=g.now; sound(1138); } else { Z.err++; Z.k=k; Z.t2=g.now; sound(1085); } } else if(k>1&&ph-k>.2f&&Z.k<k&&k>1&&ph>1.4f){ Z.k=k; Z.err++; Z.t2=g.now; sound(1085); }
    show((float)Z.pos,(float)b->a,0); if(Z.pos>=b->a) finish(1); else if(Z.err>=5) finish(2); }
static void denge(void){                                                    /* a needle that wants to fall to one side */
    const BEAT* b=T.b; int k=panelgo(ZU_DENGE); float a; if(!k) return; if(k==2){ Z.v=.08f; Z.w=0; Z.t1=g.now; } a=Z.v*(opt_zor?2.7f:2.f)+sinf(g.now*.0013f)*.55f+sinf(g.now*.0031f)*.4f+(g.hr?2.5f:0)-(g.hl?2.5f:0); Z.w+=a*g.dt; Z.w*=1-g.dt*.9f; Z.v+=Z.w*g.dt;
    if(fabsf(Z.v)>=1){ Z.v=Z.v>0?.99f:-.99f; Z.w=0; Z.m+=g.dt*90; } if(fabsf(Z.v)<.33f) T.best+=g.dt; else if(fabsf(Z.v)>.7f) Z.m+=g.dt*22; show(T.best,(float)b->a,1); if(T.best>=b->a) finish(1); else if(Z.m>=100) finish(2); }
static void hat(void){                                                      /* two waves to bring together: left and right the width, up and down the height */
    const BEAT* b=T.b; int k=panelgo(ZU_HAT); float s=g.dt*.55f; if(!k) return; if(k==2||Z.k){ Z.k=0; Z.f[0]=.15f+rnd(70)*.01f; Z.f[1]=.2f+rnd(75)*.01f; do{ Z.f[2]=.1f+rnd(80)*.01f; Z.f[3]=.15f+rnd(80)*.01f; }while(fabsf(Z.f[2]-Z.f[0])+fabsf(Z.f[3]-Z.f[1])<.5f); }
    if(g.hr) Z.f[2]+=s; if(g.hl) Z.f[2]-=s; if(g.hup) Z.f[3]+=s; if(g.hdn) Z.f[3]-=s; { int i; for(i=2;i<4;i++){ if(Z.f[i]<.05f) Z.f[i]=.05f; if(Z.f[i]>1) Z.f[i]=1; } } if(opt_zor){ Z.f[0]+=sinf(g.now*.0009f)*.028f*g.dt; }
    if(fabsf(Z.f[2]-Z.f[0])<.035f&&fabsf(Z.f[3]-Z.f[1])<.06f) Z.v+=g.dt; else Z.v=0; if(Z.v>1.1f){ Z.v=0; Z.pos++; Z.k=1; sound(1138); } show((float)Z.pos,(float)b->a,0); if(Z.pos>=b->a) finish(1); }
/* ---- past guards without being seen ------------------------------------------------------------------------------------------------------------------------------- */
static void siz(void){
    const BEAT* b=T.b; float x,y,z,r,a,dx,dy; int i,n=b->c>4?4:b->c,seen=0,live=0; if(!zgo(8,1)) return;
    if(T.st==0){ if(late(15000)) return; aim(&dx,&dy); a=atan2f(dy,dx); for(i=0;i<9;i++) if(spot(T.ox,T.oy,T.oz,a+(i+1)/2*(i&1?.45f:-.45f),b->z>20?b->z:52,&x,&y,&z)) break; if(i==9) return; Z.f[0]=x; Z.f[1]=y; Z.f[2]=z; T.st=1; Z.k=0; return; }
    if(T.st==1){ if(late(22000)) return; if(!need(b->a)||(b->b&&!need(wmod(b->b)))) return; i=Z.n; { float k=(i+1.f)/(n+.35f),cx=T.ox+(Z.f[0]-T.ox)*k,cy=T.oy+(Z.f[1]-T.oy)*k,cz=T.oz+(Z.f[2]-T.oz)*k,vx=Z.f[0]-T.ox,vy=Z.f[1]-T.oy,l=hyp(vx,vy)+.1f; ZP* p; if(!spot(cx,cy,cz,atan2f(vy,vx)+1.57f,5+rnd(4),&x,&y,&z)){ if(++Z.k>12){ if(!i) finish(3); else goto on; } return; } p=zped(20,b->a,x,y,z+.1f,(float)rnd(360)); if(!p) return; p->ax=x; p->ay=y; p->az=z; p->bx=cx+vy/l*8; p->by=cy-vx/l*8; { float gz=0; op(0x2CE,"fffF",p->bx,p->by,cz+2.5f,&gz); if(fabsf(gz-cz)>2.2f||!sees(x,y,z+1.2f,p->bx,p->by,gz+1.2f)){ p->bx=x+vx/l*7; p->by=y+vy/l*7; gz=z; } p->bz=gz; } op(0x446,"ii",p->h,1); op(0x187,"iI",p->h,&p->bl); renk(p->bl,B_DUSMAN); p->t=g.now; } if(Z.n<n) return;
        on: T.st=2; T.run=g.now; op(0x18A,"fffI",Z.f[0],Z.f[1],Z.f[2],&T.blip); if(T.blip){ renk(T.blip,B_YER); op(0x168,"ii",T.blip,3); } return; }
    for(i=0;i<Z.n;i++){ ZP* p=Z.p+i; float hd=0; if(gone(p)){ if(!p->k){ p->k=1; unblip(&p->bl); if(!Z.alarm&&g.wep>15&&g.wep!=23) seen=2; } continue; } live++; zpos(p); r=d2(p->x,p->y);
        if(Z.alarm){ if(g.now-p->t>7000){ p->t=g.now; op(0x5E2,"ii",p->h,g.ped); } continue; }
        { float tx=p->st&1?p->bx:p->ax,ty=p->st&1?p->by:p->ay,tz=p->st&1?p->bz:p->az; if(hyp(p->x-tx,p->y-ty)<1.6f||g.now-p->t>11000){ if(p->st<100){ p->st+=100; p->t=g.now; } } if(p->st>=100&&g.now-p->t>1700){ p->st=(p->st-100)^1; p->t=g.now; tx=p->st&1?p->bx:p->ax; ty=p->st&1?p->by:p->ay; tz=p->st&1?p->bz:p->az; op(0x5D3,"ifffii",p->h,tx,ty,tz,4,20000); } }
        op(0x172,"iF",p->h,&hd); hd*=.0174533f; dx=-sinf(hd); dy=cosf(hd); { float R=g.kind?28.f:op(0x597,"i",g.ped)?9.5f:17.f,c=((g.x-p->x)*dx+(g.y-p->y)*dy)/(r+.01f),V=16; int j; if(r<R&&c>.72f&&fabsf(p->z-g.z)<4&&sees(p->x,p->y,p->z+.7f,g.x,g.y,g.z+.4f)){ seen=1; Z.m+=g.dt*(40+90*(1-r/R))*ziyan(); } else if(r<6&&g.spd>14&&!g.kind){ seen=1; Z.m+=g.dt*70*ziyan(); } if(r<70) for(j=0;j<4;j++){ float k=(j+1)*V/4.5f; glow(22+i*4+j,p->x+dx*k,p->y+dy*k,p->z-.85f,.5f+j*.28f,255,Z.m>40?60:190,40); } } }
    if(!Z.alarm){ if(!seen&&Z.m>0) Z.m-=g.dt*22; if(Z.m>=100||seen==2){ Z.alarm=1; sound(1085); nq=0; U.st=0; sub("","Fark edildin! Art\xfdk gizlilik yok: hepsini durdur.",1); for(i=0;i<Z.n;i++) if(!gone(Z.p+i)) zfoe(Z.p+i,b->b,g.ped); } }
    r=d2(Z.f[0],Z.f[1]); if(r<70) mark(1,Z.f[0],Z.f[1],Z.f[2],1.4f); if(Z.alarm) show((float)(Z.n-live),(float)Z.n,0); else meter(Z.m,100,"Fark edilme %%%d",(int)Z.m);
    if(r<1.9f&&fabsf(g.z-Z.f[2])<4&&!g.kind&&(!Z.alarm||!live)) finish(1); }
/* ---- carrying things one by one -------------------------------------------------------------------------------------------------------------------------------------- */
/* how a thing is held: from the right hand, in the player's own directions (right, forward, up), the height of its middle over the ground, turned a quarter, both hands under it.
   Without a pose of its own the game leaves the arms hanging and the thing goes through the body: crry_prtial holds the palms up in front of the chest. */
static const struct{int m;float x,y,z,yer,don;int iki;}TUT[]={{2968,-.155f,.09f,.365f,.30f,0,1},{2969,-.155f,.04f,.185f,.13f,0,1},{1650,.08f,.01f,-.13f,.32f,90,0}};
static int tutus(int m){ int i; for(i=0;i<(int)(sizeof TUT/sizeof*TUT);i++) if(TUT[i].m==m) return i; return 0; }
static void el_bos(void){ op(0x687,"i",g.ped); if(Z.wp){ op(0x1B9,"ii",g.ped,Z.wp); Z.wp=0; } }      /* ends the pose too: taking the thing away alone would leave the arms up */
static void tasi(void){
    const BEAT* b=T.b; float x,y,z,h; int i,n=b->c>6?6:b->c,k=tutus(b->a); if(!zgo(8,1)) return;
    if(T.st==0){ if(late(16000)){ return; } if(!Z.an){ Z.an="CARRY"; op(0x4ED,"s","CARRY"); } if(!need(b->a)||!op(0x4EE,"s","CARRY")) return; if(Z.no<n&&g.now-Z.ts<11000){ if(!spots(T.ox,T.oy,T.oz,Z.no*(6.28f/n)+rnd(80)*.01f,13,26,&x,&y,&z)) return; zobj(b->a,x,y,z+TUT[k].yer,1); return; } if(!Z.no){ finish(3); return; } Z.len=Z.no; T.st=1; T.run=g.now; blipat(T.ox,T.oy,T.oz); }
    mark(0,T.ox,T.oy,T.oz,1.6f); show((float)T.n,(float)Z.len,0);
    if(!Z.held){ for(i=0;i<Z.no;i++) if(Z.o[i].h&&!Z.o[i].k){ glow(22+i,Z.o[i].x,Z.o[i].y,Z.o[i].z+.8f,.45f,255,190,60); if(!g.kind&&g.now-Z.t1>600&&d2(Z.o[i].x,Z.o[i].y)<1.7f&&fabsf(g.z-Z.o[i].z)<3&&!op(0x818,"i",g.ped)){
        Z.held=i+1; unblip(&Z.o[i].bl); if(g.wep>1){ Z.wp=g.wep; op(0x1B9,"ii",g.ped,0); } h=0; op(0x172,"iF",g.ped,&h); op(0x177,"if",Z.o[i].h,fmodf(h+TUT[k].don+720,360)); if(TUT[k].iki) op(0x70A,"iifffiissi",g.ped,Z.o[i].h,TUT[k].x,TUT[k].y,TUT[k].z,6,1,"CRRY_PRTIAL","CARRY",1); else op(0x70A,"iifffiissi",g.ped,Z.o[i].h,TUT[k].x,TUT[k].y,TUT[k].z,6,1,"NULL","NULL",1); Z.t1=g.now; sound(1138); break; } } }
    else { ZP* o=Z.o+Z.held-1; int hold=op(0x737,"ii",g.ped,o->h); float r=d2(T.ox,T.oy); if(hold&&g.wep>1){ Z.wp=g.wep; op(0x1B9,"ii",g.ped,0); }
        if(!hold&&g.now-Z.t1>900){ if(op(0x818,"i",g.ped)) return; op(0x108,"i",o->h); o->h=0; el_bos(); o->x=g.x+g.hx*.6f; o->y=g.y+g.hy*.6f; o->z=g.z-1+TUT[k].yer; op(0x29B,"ifffI",b->a,o->x,o->y,o->z,&o->h); op(0x382,"ii",o->h,0); op(0x18A,"fffI",o->x,o->y,o->z,&o->bl); if(o->bl){ renk(o->bl,B_ESYA); op(0x168,"ii",o->bl,2); } Z.held=0; Z.t1=g.now; return; }
        if(r<2.2f&&!g.kind){ op(0x108,"i",o->h); o->h=0; el_bos(); { float a=T.n*1.05f; op(0x29B,"ifffI",b->a,T.ox+cosf(a)*2.6f,T.oy+sinf(a)*2.6f,T.oz+TUT[k].yer,&o->h); if(o->h) op(0x382,"ii",o->h,0); } o->k=1; Z.held=0; T.n++; sound(1058); if(T.n>=Z.len) finish(1); } } }
/* ---- several points where something has to be done: hold the key at each ---------------------------------------------------------------------------------------- */
static void kur(void){
    const BEAT* b=T.b; float x,y,z; int i,n=b->c>6?6:b->c,k; if(!zgo(8,1)) return;
    if(T.st==0){ if(late(16000)&&!Z.len) return; if(b->b&&!need(b->b)) return; if(!Z.an){ Z.an="BOMBER"; op(0x4ED,"s","BOMBER"); } if(Z.len<n&&g.now-Z.ts<11000){ ZP* o=Z.o+Z.len; if(!spots(T.ox,T.oy,T.oz,Z.len*(6.28f/n)+rnd(90)*.01f,b->z>0?b->z-1:12,b->z>0?b->z+1:28,&x,&y,&z)) return; memset(o,0,sizeof *o); o->x=x; o->y=y; o->z=z; op(0x18A,"fffI",x,y,z,&o->bl); if(o->bl){ renk(o->bl,B_YER); op(0x168,"ii",o->bl,2); } Z.len++; Z.no=Z.len; return; } if(!Z.len){ finish(3); return; } T.st=1; T.run=g.now; }
    for(i=k=0;i<Z.len;i++){ ZP* o=Z.o+i; float r; if(o->k) continue; r=d2(o->x,o->y); if(b->z<0){ int j; if(r<120) for(j=0;j<5;j++) glow(22+i*5+j,o->x+sinf(g.now*.004f+j*2+i)*.35f,o->y+cosf(g.now*.0047f+j*1.7f)*.35f,o->z+.2f+j*.33f+.12f*sinf(g.now*.011f+j),1.05f-j*.16f,255,150-j*22,30); } else if(r<90) mark(1+i,o->x,o->y,o->z,1.2f); if(r<1.7f&&fabsf(g.z-o->z)<3&&!g.kind) k=i+1; }
    if(k&&g.hu&&g.spd<4){ if(Z.k!=k){ Z.k=k; Z.v=0; Z.pos=0; } if(!Z.pos&&op(0x4EE,"s","BOMBER")){ Z.pos=1; op(0x605,"issfiiiii",g.ped,"BOM_PLANT_LOOP","BOMBER",4.,1,0,0,0,-1); } Z.v+=g.dt; if((int)(Z.v*2)!=(int)((Z.v-g.dt)*2)) sound(1083); meter(Z.v,(float)b->a,"\xc7""al\xfd\xfe\xfdyorsun %%%d",(int)(100*Z.v/b->a>100?100:100*Z.v/b->a));
        if(Z.v>=b->a){ ZP* o=Z.o+k-1; o->k=1; unblip(&o->bl); if(b->b){ op(0x29B,"ifffI",b->b,o->x,o->y,o->z+.15f,&o->h); if(o->h) op(0x382,"ii",o->h,0); } T.n++; Z.v=0; Z.k=0; sound(1138); if(Z.pos){ Z.pos=0; op(0x687,"i",g.ped); } if(T.n>=Z.len) finish(1); } return; }
    if(Z.pos){ Z.pos=0; op(0x687,"i",g.ped); } if(k&&!Z.hint&&!nq&&!U.st){ static char h[60]; Z.hint=1; sprintf(h,"%s tu\xfeunu bas\xfdl\xfd tut.",keyname); sub("\xddPUCU",h,0); } if(!k) Z.k=0; show((float)T.n,(float)Z.len,0); }
/* ---- holding a place against waves -------------------------------------------------------------------------------------------------------------------------------- */
#define SAV_R 15.f
static int spawnfoe(int model,int wep,float cx,float cy,float cz,int who){ float x,y,z; ZP* p; if(!need(model)||(wep&&!need(wmod(wep)))) return 0; if(!spots(cx,cy,cz,rnd(628)*.01f,30,44,&x,&y,&z)) return 0; if(Z.ns>14) Z.ns=1; p=zped(20,model,x,y,z+.1f,0); if(!p) return 0; zfoe(p,wep,who); return 1; }
static void reap(void){ int i; for(i=0;i<Z.n;i++) if(gone(Z.p+i)&&!Z.p[i].k){ unblip(&Z.p[i].bl); op(0x1C2,"i",Z.p[i].h); Z.k++; memmove(Z.p+i,Z.p+i+1,(Z.n-1-i)*sizeof(ZP)); Z.n--; i--; } }
static void savun(void){
    const BEAT* b=T.b; int i,in; if(!zgo(8,1)) return; if(T.st==0){ T.st=1; T.run=g.now; Z.t1=0; Z.t2=g.now; blipat(T.ox,T.oy,T.oz); } reap(); in=d2(T.ox,T.oy)<SAV_R&&fabsf(g.z-T.oz)<8; if(in){ T.best+=g.dt; Z.t2=g.now; } T.run=g.now;
    for(i=0;i<12;i++){ float a=i*.5236f+g.now*.0004f; glow(22+i,T.ox+cosf(a)*SAV_R,T.oy+sinf(a)*SAV_R,T.oz+.3f,.6f,in?72:255,in?214:90,in?240:60); }
    if(Z.n<(opt_zor?4:3)&&g.now>=Z.t1&&spawnfoe(b->a,b->b,T.ox,T.oy,T.oz,g.ped)) Z.t1=g.now+(Z.n==1?700:opt_zor?3600:5200); for(i=0;i<Z.n;i++) if(g.now-Z.p[i].t>7000){ Z.p[i].t=g.now; op(0x5E2,"ii",Z.p[i].h,g.ped); }
    if(in) show(T.best,(float)b->c,1); else meter(T.best,(float)b->c,"\xc7""embere d\xf6n! %d",(int)(12-(g.now-Z.t2)*.001f)); if(T.best>=b->c){ for(i=0;i<Z.n;i++) Z.p[i].st=77; finish(1); } else if(g.now-Z.t2>12000) finish(2); }
/* ---- a friend works, others want to stop it ------------------------------------------------------------------------------------------------------------------------- */
static void koru(void){
    const BEAT* b=T.b; float x,y,z; ZP* f=Z.p; int i,hp=0,wep=b->c/10,n=b->c%10; if(!zgo(8,1)) return; if(!Z.n){ if(late(12000)) return; if(!need(b->a)) return; if(!spots(T.ox,T.oy,T.oz,atan2f(g.hy,g.hx),5,9,&x,&y,&z)) return; f=zped(4,b->a,x,y,z+.1f,(float)rnd(360)); if(!f) return; f->k=1; op(0x223,"ii",f->h,opt_zor?300:420); op(0x446,"ii",f->h,0); op(0x638,"ii",f->h,1); op(0x187,"iI",f->h,&f->bl); renk(f->bl,B_DOST); Z.v=opt_zor?300.f:420.f; Z.t1=g.now+1500; T.st=1; T.run=g.now; return; }
    if(gone(f)){ finish(2); return; } zpos(f); op(0x226,"iI",f->h,&hp); reap(); f=Z.p;
    if(Z.len<n&&Z.n<5&&g.now>=Z.t1&&spawnfoe(b->b,wep,f->x,f->y,f->z,Z.len&1?g.ped:f->h)){ Z.p[Z.n-1].st=Z.len&1; Z.len++; Z.t1=g.now+(Z.len%3==0?5200:900); } for(i=1;i<Z.n;i++) if(g.now-Z.p[i].t>7000){ Z.p[i].t=g.now; op(0x5E2,"ii",Z.p[i].h,Z.p[i].st&1?g.ped:f->h); }
    T.run=g.now; meter((float)hp,Z.v,"Korunan ki\xfeinin can\xfd %%%d",(int)(100*hp/Z.v)); if(Z.len>=n&&Z.n<=1) finish(1); else if(d2(f->x,f->y)>75) finish(2); }
/* ---- a man who runs: catch him alive ----------------------------------------------------------------------------------------------------------------------------------- */
static void yaya(void){
    const BEAT* b=T.b; float x,y,z,r; ZP* p=Z.p; if(!zgo(8,1)) return; if(!Z.n){ if(late(14000)) return; if(!need(b->a)) return; if(!spots(T.ox,T.oy,T.oz,atan2f(g.hy,g.hx),12,17,&x,&y,&z)) return; p=zped(4,b->a,x,y,z+.1f,0); if(!p) return; op(0x223,"ii",p->h,400); op(0x446,"ii",p->h,0); op(0x187,"iI",p->h,&p->bl); renk(p->bl,B_DUSMAN); op(0x5DD,"iifi",p->h,g.ped,120.,60000); p->t=g.now; T.st=1; T.run=g.now; return; }
    if(T.st==2){ if(g.now-Z.t1>1600) finish(1); return; } if(!zpos(p)){ finish(2); return; } r=d2(p->x,p->y); if(!Z.t2) Z.t2=g.now+9000; if(!p->k&&g.now>Z.t2){ p->k=1; Z.t2=g.now+(opt_zor?1300:1900); op(0x687,"i",p->h); op(0x5C5,"ii",p->h,-1); } else if(p->k&&g.now>Z.t2){ p->k=0; Z.t2=g.now+(opt_zor?8000:6000); op(0x687,"i",p->h); p->t=0; } if(!p->k&&g.now-p->t>5000){ p->t=g.now; op(0x5DD,"iifi",p->h,g.ped,120.,60000); }
    meter(r>70?0:70-r,70,p->k?"Soluklan\xfdyor, yeti\xfe! %d m":"Aradaki mesafe %d m",(int)r); if(r>85){ T.v+=g.dt; if(T.v>4){ finish(2); return; } } else T.v=0; if(r<2.1f&&!g.kind&&fabsf(p->z-g.z)<2){ T.st=2; Z.t1=g.now; unblip(&p->bl); op(0x5C4,"ii",p->h,20000); sound(1138); } }
/* ---- make him talk: beat him down, but he must live ------------------------------------------------------------------------------------------------------------------------ */
static void sorgu(void){
    const BEAT* b=T.b; float x,y,z; int hp=0; ZP* p=Z.p; if(!zgo(8,1)) return; if(!Z.n){ if(late(14000)) return; if(!need(b->a)) return; if(!spots(T.ox,T.oy,T.oz,atan2f(g.hy,g.hx),7,11,&x,&y,&z)) return; p=zped(20,b->a,x,y,z+.1f,0); if(!p) return; op(0x446,"ii",p->h,0); zfoe(p,b->b,g.ped); op(0x223,"ii",p->h,opt_zor?260:200); Z.v=opt_zor?260.f:200.f; T.st=1; T.run=g.now; return; }
    if(gone(p)){ finish(2); return; } if(T.st==2){ if(g.now-Z.t1>1800) finish(1); return; } zpos(p); op(0x226,"iI",p->h,&hp); if(g.now-p->t>7000){ p->t=g.now; op(0x5E2,"ii",p->h,g.ped); }
    meter(Z.v-hp,Z.v*.6f,"Direnci %%%d",(int)(100*(hp-Z.v*.4f)/(Z.v*.6f)<0?0:100*(hp-Z.v*.4f)/(Z.v*.6f))); if(d2(p->x,p->y)>60){ finish(2); return; } if(hp<=Z.v*.4f){ T.st=2; Z.t1=g.now; unblip(&p->bl); op(0x687,"i",p->h); op(0x5C4,"ii",p->h,20000); sound(1138); } }
/* ---- the right man in a crowd, told by what he does: 0 phone 1 dances 2 hands up 3 crouches 4 walks up and down ----------------------------------------------------------- */
static void bul(void){
    static const short M[8]={14,20,22,28,47,60,101,170}; const BEAT* b=T.b; float x,y,z; int i,k=0; if(!zgo(8,1)) return;
    if(T.st==0){ int m; if(late(18000)) return; if(!Z.an){ Z.an="DANCING"; op(0x4ED,"s","DANCING"); Z.sel=rnd(8); } if(!op(0x4EE,"s","DANCING")) return; if(Z.n<5){ m=M[(Z.sel+Z.n)%8]; if(!need(m)) return; if(!spots(T.ox,T.oy,T.oz,Z.n*1.257f+rnd(60)*.01f,9,19,&x,&y,&z)) return; if(!zped(4,m,x,y,z+.1f,(float)rnd(360))) return; i=Z.n-1; Z.p[i].k=i; Z.p[i].ax=x; Z.p[i].ay=y; Z.p[i].az=z; op(0x446,"ii",Z.p[i].h,0); return; }
        for(i=0;i<5;i++){ ZP* p=Z.p+i; switch(i){ case 0: op(0x729,"ii",p->h,1); break; case 1: op(0x812,"issfiiiii",p->h,"dnce_M_b","DANCING",4.,1,0,0,0,-1); break; case 2: op(0x5C4,"ii",p->h,999999); break; case 3: op(0x5C5,"ii",p->h,-1); break; } } T.st=1; T.run=g.now; return; }
    if(T.st==2){ if(g.now-Z.t1>1200) finish(1); return; }
    for(i=0;i<Z.n;i++){ ZP* p=Z.p+i; if(p->st==9) continue; if(!zpos(p)){ if(!p->st) finish(2); if(!T.b) return; p->st=9; continue; } if(p->k==4&&g.now-p->t>5200){ p->t=g.now; p->f=!p->f; op(0x5D3,"ifffii",p->h,p->ax+(p->f?4.5f:0),p->ay+(p->f?1.5f:0),p->az,4,9000); } if(d2(p->x,p->y)<2.1f&&!g.kind) k=i+1; if(d2(p->x,p->y)<60) glow(22+i,p->x,p->y,p->z+1.35f,.32f,255,190,60); }
    show((float)Z.err,2,10); strcpy(U.note,k?"E: i\xfete bu":"Tarife uyan\xfd bul"); if(k&&g.ku){ if(Z.p[k-1].k==b->a){ T.st=2; Z.t1=g.now; op(0x639,"ii",Z.p[k-1].h,g.ped); sound(1138); } else { ZP* p=Z.p+k-1; p->st=9; op(0x687,"i",p->h); op(0x5DE,"i",p->h); Z.err++; sound(1085); nq=0; U.st=0; if(Z.err>=2){ finish(2); return; } sub("","Yanl\xfd\xfe ki\xfei! Bir hakk\xfdn kald\xfd, tarifi iyi d\xfc\xfe\xfcn.",0); } } }
/* ---- behind a man on foot who looks back now and then ----------------------------------------------------------------------------------------------------------------------- */
static void golge(void){
    const BEAT* b=T.b; float x,y,z,r; ZP* p=Z.p; if(!zgo(8,1)) return; if(!Z.n){ if(late(14000)) return; if(!need(b->a)) return; if(!spots(T.ox,T.oy,T.oz,atan2f(g.hy,g.hx),14,19,&x,&y,&z)) return; p=zped(4,b->a,x,y,z+.1f,atan2f(g.hy,g.hx)*57.29578f-90); if(!p) return; op(0x446,"ii",p->h,0); op(0x187,"iI",p->h,&p->bl); renk(p->bl,B_HEDEF); op(0x5DE,"i",p->h); p->t=g.now+6000; T.st=1; T.run=g.now; return; }
    if(!zpos(p)){ finish(2); return; } r=d2(p->x,p->y);
    if(T.st==1&&g.now>p->t){ T.st=2; p->t=g.now; sound(1083); } else if(T.st==2&&g.now-p->t>900){ T.st=3; p->t=g.now; op(0x639,"ii",p->h,g.ped); } else if(T.st==3&&g.now-p->t>2600){ T.st=1; p->t=g.now+6000+rnd(6000); op(0x687,"i",p->h); op(0x5DE,"i",p->h); }
    if(T.st==3&&g.now-p->t>500&&r<26&&(g.spd>2.5f||g.kind)&&sees(p->x,p->y,p->z+.7f,g.x,g.y,g.z+.4f)) Z.m+=g.dt*75*ziyan(); else if(r<6) Z.m+=g.dt*55*ziyan(); else if(Z.m>0) Z.m-=g.dt*7; if(T.st>=2) glow(22,p->x,p->y,p->z+1.4f,.8f,255,T.st==3?50:190,50);
    if(r>42) T.v+=g.dt; else{ T.v=0; if(r>6) T.best+=g.dt; } if(Z.m>=100||T.v>5){ p->st=77; finish(2); return; } if(T.st==2) meter(T.best,(float)b->c,"D\xf6n\xfcyor, dur!",0); else if(T.st==3) meter(T.best,(float)b->c,"K\xfdp\xfdrdama!",0); else if(r>42) meter(T.best,(float)b->c,"Kaybediyorsun, yakla\xfe!",0); else if(Z.m>30) meter(Z.m,100,"\xde\xfcphe %%%d",(int)Z.m); else show(T.best,(float)b->c,1); if(T.best>=b->c) finish(1); }
/* ---- away from here -------------------------------------------------------------------------------------------------------------------------------------------------------- */
static void kac(void){
    const BEAT* b=T.b; float r; if(T.st==0){ T.st=1; T.ox=g.x; T.oy=g.y; T.oz=g.z-1; T.run=g.now; } r=d2(T.ox,T.oy); if(g.now-Z.t2>(unsigned)(U.left>6?900:350)){ Z.t2=g.now; sound(1083); } meter(r,(float)b->a,"%d m uzaktas\xfdn",(int)r); if(r<120) glow(22,T.ox,T.oy,T.oz+1,1.2f+.8f*((g.now/200)&1),255,60,40); if(r>=b->a){ fx("EXPLOSION_LARGE",T.ox,T.oy,T.oz+1); finish(1); } }
/* ---- driving -------------------------------------------------------------------------------------------------------------------------------------------------------------------- */
static void rota(void){                                                     /* one checkpoint after the other, every one gives a little time */
    const BEAT* b=T.b; float x,y,z,h,r; int n=b->c; if(b->ref>0) n=rts[b->ref].n;
    if(!T.st){ if(b->ref>0){ T.ox=rts[b->ref].p[T.n][0]; T.oy=rts[b->ref].p[T.n][1]; T.oz=rts[b->ref].p[T.n][2]; } else { static const float K[4]={1,.8f,1.25f,.6f}; if(g.now<T.s2) return; T.s2=g.now+350; if(!T.n&&!Z.pos) T.run=g.now; if(!ahead(b->a*K[Z.k++&3],&x,&y,&z,&h)){ if(Z.k>30) finish(T.n?1:3); return; } T.ox=x; T.oy=y; T.oz=z; } Z.k=0; T.st=1; r=d2(T.ox,T.oy); Z.r0=r; if(!T.n){ T.run=g.now; T.lim=SEC(r/b->b+7); } else T.lim+=SEC(r/b->b); blipat(T.ox,T.oy,T.oz); return; }
    r=d2(T.ox,T.oy); if(r<260) mark(0,T.ox,T.oy,T.oz,4.2f); show((float)T.n,(float)n,0); if(r<(g.kind>=4?16.f:8.5f)&&fabsf(g.z-T.oz)<14){ T.n++; sound(1138); unblip(&T.blip); T.st=0; if(T.n>=n) finish(1); } else if(b->ref<=0&&r>Z.r0+190){ unblip(&T.blip); T.st=0; } }
static void hizb(void){                                                     /* a bomb that wakes below a speed */
    const BEAT* b=T.b; if(T.st==0){ T.run=g.now; if(!Z.t1) Z.t1=g.now; meter(g.spd,(float)b->a,"\xd6nce h\xfdzlan: %d km/s",(int)g.spd); if(g.now-Z.t1>45000){ finish(2); return; } if(g.spd>=b->a+4){ T.st=1; T.run=g.now; sound(1085); nq=0; sub("","Bomba uyand\xfd! Sak\xfdn yava\xfelama.",1); } return; } T.run=g.now;
    if(g.spd>=b->a){ T.best+=g.dt; if(Z.v>0) Z.v-=g.dt*.5f; show(T.best,(float)b->c,1); } else { Z.v+=g.dt; if(g.now-Z.t2>260){ Z.t2=g.now; sound(1083); } meter(3.2f-Z.v,3.2f,"H\xfdzlan! %d km/s alt\xfdndas\xfdn",b->a); if(Z.v>3.2f){ fx("EXPLOSION_SMALL",g.x,g.y,g.z); finish(2); return; } } if(T.best>=b->c) finish(1); }
static void yuk(void){                                                      /* a load that suffers from curves, bumps and hits */
    const BEAT* b=T.b; float ax,ay,l,k; if(Z.go<1){ if(!zgo(8,0)&&!T.b) return; Z.f[0]=g.vx; Z.f[1]=g.vy; Z.f[2]=g.vz; Z.f[3]=g.vhp; T.base=g.veh; return; } if(g.dt>.001f){ k=g.dt*7>1?1:g.dt*7; ax=(g.vx-Z.f[0])/g.dt; ay=(g.vy-Z.f[1])/g.dt; Z.f[4]+=(ax-Z.f[4])*k; Z.f[5]+=(ay-Z.f[5])*k; Z.f[6]+=(fabsf(g.vz-Z.f[2])/g.dt-Z.f[6])*k; l=hyp(Z.f[4],Z.f[5]); if(g.veh!=T.base){ T.base=g.veh; Z.f[3]=g.vhp; } else if(g.kind){ float s=b->b*.01f*ziyan()*(Z.r0>300?300/Z.r0:1),was=Z.m,v=Z.f[6]-13; l-=10; if(l>9) l=9; if(v>9) v=9; if(l>0) Z.m+=l*1.6f*g.dt*s; if(v>0) Z.m+=v*1.2f*g.dt*s; if(g.vhp<Z.f[3]-2) Z.m+=(Z.f[3]-g.vhp)*.2f*s; if(Z.m>was+.001f){ Z.t2=g.now; if(g.now-Z.t3>650&&Z.m<100){ Z.t3=g.now; sound(1083); } } }   /* limits from yuk_olc.py, fitted to a real drive */ Z.f[3]=g.vhp; Z.f[0]=g.vx; Z.f[1]=g.vy; Z.f[2]=g.vz; }
    if(Z.m>=100){ finish(2); return; } if(zgo(8,0)){ finish(1); return; } if(!T.b) return; T.run=g.now; meter(100-Z.m,100,"Y\xfck sa\xf0lam %%%d",(int)(100-Z.m)); { char* e=U.note+strlen(U.note); if(Z.go==1) sprintf(e,"   %d m",(int)d2(T.ox,T.oy)); if(Z.t2&&g.now-Z.t2<450) strcat(U.note,"   Yava\xfe!"); } }
static void yakit(void){                                                    /* the tank is leaking: cans on the road */
    const BEAT* b=T.b; float x,y,z,h,r; if(!need(b->a)) { T.run=g.now; return; } if(!Z.t1){ Z.t1=g.now; Z.v=100; } T.run=g.now; Z.v-=g.dt*(100.f/b->b)*(.75f+g.spd*.0035f); if(Z.v<=0){ finish(2); return; }
    if(!T.st){ float D=90+g.spd*.7f; if(D>190) D=190; if(g.now>=T.s2){ T.s2=g.now+400; if(ahead(D,&x,&y,&z,&h)){ ZP* o; Z.no=0; o=zobj(b->a,x,y,z+.6f,0); if(o){ T.st=1; T.s1=g.now; T.ox=x; T.oy=y; T.oz=z; blipat(x,y,z); renk(T.blip,B_ESYA); } } } if(!T.st&&g.now-Z.t1>16000&&!T.n&&!Z.pos){ finish(3); return; } }
    else { Z.pos=1; r=d2(T.ox,T.oy); glow(0,T.ox,T.oy,T.oz+.8f,1.1f,255,190,60); if(r<4.8f){ T.n++; Z.v+=42; if(Z.v>100) Z.v=100; sound(1138); odel(Z.o); Z.no=0; unblip(&T.blip); T.st=0; } else if(r>280||(g.now-T.s1>9000&&(T.ox-g.x)*g.hx+(T.oy-g.y)*g.hy<-25&&r>45)){ odel(Z.o); Z.no=0; unblip(&T.blip); T.st=0; } }
    meter(Z.v,100,"Yak\xfdt %%%d",(int)Z.v); sprintf(U.note+strlen(U.note),"   Bidon %d / %d",T.n,b->c); if(T.n>=b->c) finish(1); }
static void park(void){                                                     /* between four lights, straight, without touching anything */
    float a,c,s,r,ax,ay,dh; int i,ok; if(!zgo(13,0)) return; if(!T.st){ T.st=1; T.run=g.now; T.v=g.vhp; a=T.oh*.0174533f; if(!ZK.on||!Z.told){ Z.told=1; } blipat(T.ox,T.oy,T.oz); } if(g.vhp>T.v) T.v=g.vhp; if(T.v-g.vhp>70){ finish(2); return; }
    a=T.oh*.0174533f; c=cosf(a); s=sinf(a); for(i=0;i<4;i++){ ax=i&1?1.75f:-1.75f; ay=i&2?3.3f:-3.3f; glow(22+i,T.ox+c*ax-s*ay,T.oy+s*ax+c*ay,T.oz+.4f,.75f,Z.v>0?72:255,Z.v>0?230:190,Z.v>0?120:60); }
    r=d2(T.ox,T.oy); dh=fabsf(g.hx*-s+g.hy*c); ok=g.kind>=1&&g.kind<=2&&r<1.35f&&dh>.978f; if(ok&&g.spd<2.5f) Z.v+=g.dt; else Z.v=0; meter(Z.v,1.2f,!g.kind?"Araca bin":r>=1.35f?"D\xf6rt \xfd\xfe\xfd\xf0\xfdn ortas\xfdna gir":dh<=.978f?"Arac\xfd d\xfczelt":"Dur ve bekle",0); if(Z.v>=1.2f) finish(1); }
static void yanyana(void){                                                  /* side by side with another car */
    const BEAT* b=T.b; float x,y,z,h,a,dx,dy,lon,lat,r; if(!T.st){ if(g.now-T.t0>16000){ finish(3); return; } T.run=g.now; if(!need(b->a)||!need(b->b)||g.now<T.s2) return; T.s2=g.now+400; if(!ahead(42,&x,&y,&z,&h)||zcar(b->a,b->b,x,y,z,turn(h,x-g.x,y-g.y))<0) return; op(0xAF,"ii",Z.c[0].h,1); op(0xAD,"if",Z.c[0].h,13.); op(0xAE,"ii",Z.c[0].h,2); op(0x186,"iI",Z.c[0].h,&Z.c[0].bl); renk(Z.c[0].bl,B_DOST); T.st=1; T.run=g.now; return; }
    if(cgone(0)){ finish(2); return; } cpos(0); h=0; op(0x174,"iF",Z.c[0].h,&h); a=h*.0174533f; dx=-sinf(a); dy=cosf(a); x=g.x-Z.c[0].x; y=g.y-Z.c[0].y; lon=x*dx+y*dy; lat=x*dy-y*dx; r=hyp(x,y); if(g.now>=T.s2){ T.s2=g.now+900; op(0xAD,"if",Z.c[0].h,r>45?8.f:14.f); } if(r>170) T.v+=g.dt; else T.v=0; if(T.v>8){ finish(2); return; }
    if(fabsf(lon)<5&&fabsf(lat)>1.6f&&fabsf(lat)<6.5f) { T.best+=g.dt; show(T.best,(float)b->c,1); } else meter(T.best,(float)b->c,r>14?"Arabaya yeti\xfe: %d m":"Tam yan\xfdna ge\xe7",(int)r); if(T.best>=b->c) finish(1); }
static void konvoy(void){                                                   /* a friend's car, others hunt it. z: their car, h: who sits in it */
    const BEAT* b=T.b; float x,y,z,h,r; int i,k,hp=0,live=0,em=(int)b->z,ep=(int)b->h; if(!T.st){ if(g.now-T.t0>20000){ if(Z.nc<2){ finish(3); return; } T.st=1; } T.run=g.now; if(!need(b->a)||!need(b->b)||!need(em)||!need(ep)||!need(352)||g.now<T.s2) return; T.s2=g.now+400;
        if(!Z.nc){ if(!ahead(40,&x,&y,&z,&h)||zcar(b->a,b->b,x,y,z,turn(h,x-g.x,y-g.y))<0) return; op(0x224,"ii",Z.c[0].h,opt_zor?1400:1900); Z.v=opt_zor?1400.f:1900.f; op(0xAD,"if",Z.c[0].h,15.); op(0xAE,"ii",Z.c[0].h,2); if(g.tgt) op(0xA7,"ifff",Z.c[0].h,g.tx,g.ty,g.z); else op(0xAF,"ii",Z.c[0].h,1); op(0x186,"iI",Z.c[0].h,&Z.c[0].bl); renk(Z.c[0].bl,B_DOST); return; }
        for(k=0;k<4;k++){ static const float A[4]={3.14f,2.6f,-2.6f,2}; float D=66.f+Z.nc*14,c=cosf(A[k]),s=sinf(A[k]); if(node(g.x+(g.hx*c-g.hy*s)*D,g.y+(g.hx*s+g.hy*c)*D,g.z,&x,&y,&z,&h)&&(r=d2(x,y))>30&&r<140&&fabsf(z-g.z)<15) break; } if(k==4||(i=zcar(em,ep,x,y,z,turn(h,g.x-x,g.y-y)))<0) return;
        op(0x1C8,"iiiiI",Z.c[i].h,20,ep,0,&Z.cp[i]); if(Z.cp[i]){ op(0x1B2,"iii",Z.cp[i],28,9999); op(0x2E2,"ii",Z.cp[i],12); op(0x713,"iiiffffiii",Z.cp[i],-1,Z.c[0].h,0.,0.,0.,100.,4,1,35); } op(0xAE,"ii",Z.c[i].h,2); op(0xAD,"if",Z.c[i].h,30.); op(0x186,"iI",Z.c[i].h,&Z.c[i].bl); renk(Z.c[i].bl,B_DUSMAN); if(Z.nc>b->c){ T.st=1; T.run=g.now; } return; }
    if(cgone(0)){ finish(2); return; } cpos(0); op(0x227,"iI",Z.c[0].h,&hp); if(hp<300){ finish(2); return; } T.run=g.now; for(i=1;i<Z.nc;i++){ if(Z.c[i].st) continue; if(cgone(i)){ Z.c[i].st=1; unblip(&Z.c[i].bl); T.n++; continue; } live++; cpos(i); if(g.now>=Z.c[i].t){ Z.c[i].t=g.now+1200; r=hyp(Z.c[i].x-Z.c[0].x,Z.c[i].y-Z.c[0].y); op(0xA7,"ifff",Z.c[i].h,Z.c[0].x,Z.c[0].y,Z.c[0].z); op(0xAD,"if",Z.c[i].h,r>60?36.f:r>18?25.f:18.f); } }
    r=d2(Z.c[0].x,Z.c[0].y); T.best+=g.dt; if(r>190) T.v+=g.dt; else T.v=0; if(T.v>9){ finish(2); return; } meter(hp-300,Z.v-300,"Konvoy %%%d",(int)(100*(hp-300)/(Z.v-300))); sprintf(U.note+strlen(U.note),"   Sald\xfdran %d",live); if(!live||T.best>95) finish(1); }
static void paket(void){                                                    /* throw things at marks beside the road while driving past */
    const BEAT* b=T.b; float x,y,z,h,r; if(T.model!=b->a) T.model=b->a; if(!tload(T.model)){ T.run=g.now; return; }
    if(Z.held){ ZP* o=Z.o; float k=(g.now-Z.t1)*.001f/.6f; if(k>=1){ odel(o); Z.no=0; Z.held=0; r=hyp(o->bx-T.ox,o->by-T.oy); if(r<6.5f){ T.n++; sound(1138); } else { Z.err++; sound(1085); } unblip(&T.blip); T.st=0; if(T.n>=b->c){ finish(1); return; } if(Z.err>3){ finish(2); return; } } else op(0x1BC,"ifff",o->h,o->ax+(o->bx-o->ax)*k,o->ay+(o->by-o->ay)*k,o->az+(o->bz-o->az)*k+2.6f*sinf(k*PI_)); show((float)T.n,(float)b->c,0); return; }
    if(!T.st){ float D=80+g.spd*.9f,px=0,py=0,pz=0; if(!Z.k&&g.now-T.t0>20000){ finish(3); return; } if(D>170) D=170; if(g.now<T.s2) return; T.s2=g.now+350; if(!ahead(D,&x,&y,&z,&h)) return; op(0x2C0,"fffFFF",x,y,z,&px,&py,&pz); r=hyp(px-x,py-y); if(!(px||py)||r>19||r<3||fabsf(pz-z)>4){ float a=h*.0174533f; px=x+cosf(a)*8; py=y+sinf(a)*8; pz=0; op(0x2CE,"fffF",px,py,z+3,&pz); if(fabsf(pz-z)>3) return; } T.ox=px; T.oy=py; T.oz=pz; T.st=1; Z.k=1; T.s1=g.now; blipat(px,py,pz); return; }
    r=d2(T.ox,T.oy); if(r<230) mark(0,T.ox,T.oy,T.oz,2.6f); show((float)T.n,(float)b->c,10); sprintf(U.note,"%d / %d   Kalan hata %d",T.n,b->c,3-Z.err); { float f=(T.ox-g.x)*g.hx+(T.oy-g.y)*g.hy; if(r>250||(f<-22&&r>30)){ if(r<=250) Z.err++; unblip(&T.blip); T.st=0; if(Z.err>3) finish(2); return; } }
    if(g.ku&&g.drv&&r<45){ float dx=T.ox-g.x,dy=T.oy-g.y,lat=dx*g.hy-dy*g.hx,s; ZP* o; Z.no=0; o=zobj(b->a,g.x,g.y,g.z+1.3f,0); if(!o) return; s=lat>11?11:lat<-11?-11:lat; o->ax=g.x; o->ay=g.y; o->az=g.z+1.3f; o->bx=g.x+g.vx*.6f+g.hy*s; o->by=g.y+g.vy*.6f-g.hx*s; o->bz=T.oz+.3f; Z.held=1; Z.t1=g.now; sound(1083); } }
static void devriye(void){                                                  /* through a net of patrol cars: whoever comes near fast is noticed */
    const BEAT* b=T.b; float x,y,z,h,r,R; int i,j,n=b->c>3?3:b->c,in=0; if(!T.st){ if(zgo(9,0)){ finish(1); return; } if(!T.b||!Z.go) return; T.run=g.now; if(g.now-T.t0>15000){ if(!Z.nc){ finish(3); return; } T.st=1; } if(!Z.nc&&d2(T.ox,T.oy)>520){ T.t0=g.now; return; } if(!need(b->a)||!need(b->b)||g.now<Z.t1) return; Z.t1=g.now+300; { float k=(Z.nc+1.f)/(n+1.2f); if(node(g.x+(T.ox-g.x)*k+rnd(50)-25,g.y+(T.oy-g.y)*k+rnd(50)-25,g.z,&x,&y,&z,&h)&&d2(x,y)>55&&zcar(b->a,b->b,x,y,z,turn(h,g.x-x,g.y-y))>=0){ i=Z.nc-1; op(0xAF,"ii",Z.c[i].h,1); op(0xAD,"if",Z.c[i].h,9.); op(0xAE,"ii",Z.c[i].h,0); op(0x186,"iI",Z.c[i].h,&Z.c[i].bl); renk(Z.c[i].bl,B_DUSMAN); } } if(Z.nc>=n) T.st=1; return; }
    R=(g.spd>62?30.f:g.kind?20.f:11.f); for(i=0;i<Z.nc;i++){ if(cgone(i)){ if(!Z.c[i].st){ Z.c[i].st=1; unblip(&Z.c[i].bl); Z.m+=60; } continue; } cpos(i); r=d2(Z.c[i].x,Z.c[i].y); if(r<R){ in=1; Z.m+=g.dt*(26+50*(1-r/R))*ziyan(); } if(r<120) for(j=0;j<6;j++){ float a=j*1.0472f+g.now*.0005f; glow(22+i*6+j,Z.c[i].x+cosf(a)*R,Z.c[i].y+sinf(a)*R,Z.c[i].z+.3f,.6f,255,r<R?40:160,50); } if(r>330&&g.now-Z.c[i].t>4000){ Z.c[i].t=g.now; } }
    if(!in&&Z.m>0) Z.m-=g.dt*5; if(Z.m>=100){ finish(2); return; } if(zgo(9,0)){ finish(1); return; } if(!T.b) return; T.run=g.now; meter(Z.m,100,"Dikkat \xe7""ekme %%%d",(int)Z.m); sprintf(U.note+strlen(U.note),"   %d m",(int)d2(T.ox,T.oy)); }
static void polis(void){                                                    /* the police is after the player: lose them */
    const BEAT* b=T.b; if(!T.st){ if(g.wanted<b->a) op(0x10D,"ii",0,b->a); T.st=1; Z.t1=g.now; T.run=g.now; return; } if(g.wanted>0) Z.k=1; meter((float)(g.wanted>b->a?0:b->a-g.wanted),(float)b->a,"%d y\xfdld\xfdz kald\xfd",g.wanted); if(!g.wanted&&(Z.k||g.now-Z.t1>4000)) finish(1); }
static void ksifre(void){                                                   /* a rhythm on the horn: '.' short, '-' long */
    const BEAT* b=T.b; const char* c=rts_kod[b->a]; int n=(int)strlen(c),i,ok; if(!zgo(9,0)) return; if(!T.st){ T.st=1; T.run=g.now; Z.t2=g.now; } show((float)Z.pos,(float)n,10); { char* o=U.note; for(i=0;i<n;i++) o+=sprintf(o,"%s%s",i<Z.pos?"+":c[i]=='-'?"uzun":"k\xfdsa",i<n-1?"  ":""); }
    if(g.hk&&!Z.held){ Z.held=1; Z.t1=g.now; } else if(!g.hk&&Z.held){ int lng=g.now-Z.t1>430; Z.held=0; Z.t2=g.now; ok=(c[Z.pos]=='-')==lng; if(ok){ Z.pos++; sound(1138); if(Z.pos>=n) finish(1); } else { Z.pos=0; Z.err++; sound(1085); if(Z.err>4) finish(2); } } if(T.b&&Z.pos&&!Z.held&&g.now-Z.t2>3500){ Z.pos=0; sound(1085); } }
/* ---- in the air ----------------------------------------------------------------------------------------------------------------------------------------------------------------- */
static void ring(float x,float y,float z,float R,float fx_,float fy_,int c){ int i; for(i=0;i<14;i++){ float a=i*.4488f+g.now*.0012f; glow(i,x-fy_*cosf(a)*R,y+fx_*cosf(a)*R,z+sinf(a)*R,g.jet?1.1f:2.2f,c?90:i&1?72:176,c?255:i&1?214:66,c?130:240); } }
static void asili(void){                                                    /* stay inside a light in the air */
    const BEAT* b=T.b; float dx,dy,R=g.jet?11.f:g.kind==6?17.f:70.f,r; if(!T.st){ aim(&dx,&dy); T.ox=g.x+dx*260; T.oy=g.y+dy*260; T.oz=g.z+b->a; if(T.oz<45) T.oz=45; T.fx=dx; T.fy=dy; T.st=1; T.run=g.now; blipat(T.ox,T.oy,T.oz); } r=hyp(d2(T.ox,T.oy),g.z-T.oz); { int in=r<R; ring(T.ox,T.oy,T.oz,R>30?30:R,T.fx,T.fy,in); if(in) T.best+=g.dt; if(in) show(T.best,(float)b->c,1); else meter(T.best,(float)b->c,"I\xfe\xfd\xf0\xfdn i\xe7ine gir: %d m",(int)r); } if(T.best>=b->c) finish(1); }
static void alcak(void){ const BEAT* b=T.b; float gz=0,a; op(0x2CE,"fffF",g.x,g.y,g.z,&gz); if(gz<0) gz=0; a=g.z-gz; if(a<b->a&&a>1.5f&&g.spd>60) T.best+=g.dt; if(a>=b->a) meter(T.best,(float)b->c,"Al\xe7""al: %d m",(int)a); else show(T.best,(float)b->c,1); if(T.best>=b->c) finish(1); }
static void birak(void){                                                    /* drop things on marks on the ground */
    const BEAT* b=T.b; float x,y,z,h,r; T.model=b->a; if(!tload(T.model)){ T.run=g.now; return; }
    if(Z.held){ ZP* o=Z.o; o->bz-=9.8f*g.dt; o->x+=o->bx*g.dt; o->y+=o->by*g.dt; o->z+=o->bz*g.dt; if(o->z<=T.oz){ fx("EXPLOSION_SMALL",o->x,o->y,T.oz+.5f); r=hyp(o->x-T.ox,o->y-T.oy); odel(o); Z.no=0; Z.held=0; if(r<(opt_zor?16.f:22.f)){ T.n++; sound(1138); unblip(&T.blip); T.st=0; if(T.n>=b->c) finish(1); } else { Z.err++; sound(1085); if(Z.err>5) finish(2); } return; } op(0x1BC,"ifff",o->h,o->x,o->y,o->z); }
    if(!T.st){ if(g.now<T.s2) return; T.s2=g.now+500; if(!Z.k&&g.now-T.t0>20000){ finish(3); return; } if(!ahead(330+rnd(120),&x,&y,&z,&h)) return; Z.k=1; T.ox=x; T.oy=y; T.oz=z; T.st=1; blipat(x,y,z); return; } r=d2(T.ox,T.oy); { int i; for(i=0;i<10;i++){ float a=i*.6283f+g.now*.0008f; glow(22+i,T.ox+cosf(a)*12,T.oy+sinf(a)*12,T.oz+1.5f,3.2f,i&1?255:176,i&1?190:66,i&1?60:240); } } show((float)T.n,(float)b->c,10); sprintf(U.note,"%d / %d   E: b\xfdrak   %d m",T.n,b->c,(int)r);
    if(r>900){ unblip(&T.blip); T.st=0; return; } if(g.ku&&!Z.held){ ZP* o; Z.no=0; o=zobj(b->a,g.x,g.y,g.z-2.5f,0); if(o){ o->bx=g.vx; o->by=g.vy; o->bz=g.vz; Z.held=1; sound(1083); } } }
/* ---- a boss: a name on a long bar, three phases, a way of fighting of his own and a moment when he is weak ------------------------------------------------------------- */
enum{RS_BOGA,RS_NISAN,RS_KOMUTAN,RS_ZIRH,RS_HAYALET,RS_ARAC};               /* runs you down | marks the ground | hides behind his men | armour with three sources | vanishes | sits in a car */
static void proof(ZP* p,int on){ if(p->f!=on){ p->f=on; op(0x2AB,"iiiiii",p->h,on,on,on,on,on); } }
static void blast(float x,float y,float z,float R,float dmg){                /* looks and sounds like a blast; the harm is measured out here, so it is never the end by itself */
    float dx=g.x-x,dy=g.y-y,r=hyp(dx,dy); fx("EXPLOSION_SMALL",x,y,z+.3f); op(0x18C,"fffi",x,y,z,1159); if(!g.alive||r>R||fabsf(g.z-z)>4.5f) return;
    if(g.kind){ if(g.veh&&g.vhp>420) op(0x224,"ii",g.veh,(int)(g.vhp-dmg*5)); shove(0,0,3.2f); } else { hurt(dmg); r+=.01f; op(0x83C,"ifff",g.ped,dx/r*4,dy/r*4,3.5); } }
static void bosbar(float v,const char* s,int c){ U.rn=bos[T.b->ref].name; U.rf=v; U.rs=s; U.rc=c; }
static void say3(const BOSS* B,int k){ if(k<3&&B->line[k]&&*B->line[k]){ nq=0; U.st=0; sub(B->name,B->line[k],0); } }
static void guard(const BOSS* B,int n){ int i; for(i=Z.n;i<=n&&i<6;i++) if(!spawnfoe(B->gmodel,opt_zor?28:22,Z.p->x,Z.p->y,Z.p->z,g.ped)) break; }
static void halo(const ZP* p,int r,int gr,int b,int n){ int i; for(i=0;i<n;i++){ float a=i*(6.2832f/n)+g.now*.0035f; glow(60+i,p->x+cosf(a)*1.05f,p->y+sinf(a)*1.05f,p->z-.75f+.35f*(i&1),.55f,r,gr,b); } }
static void reis(void){
    const BOSS* B=bos+T.b->ref; ZP* p=Z.p; float x,y,z,r,a; int i,hp=0,H=opt_zor?B->hp:B->hp*3/4,ph; unsigned e; if(!zgo(9,1)) return;
    if(!Z.n){ if(late(16000)) return; i=need(B->model); if(B->wep>1&&!need(wmod(B->wep))) i=0; if(B->gmodel&&(!need(B->gmodel)||!need(wmod(opt_zor?28:22)))) i=0; if(!i) return; if(!spots(T.ox,T.oy,T.oz,atan2f(g.hy,g.hx),13,20,&x,&y,&z)) return; p=zped(20,B->model,x,y,z+.1f,0); if(!p) return;
        op(0x446,"ii",p->h,0); if(B->wep>1) op(0x1B2,"iii",p->h,B->wep,9999); op(0x2E2,"ii",p->h,opt_zor?52:34); op(0x223,"ii",p->h,H); op(0x187,"iI",p->h,&p->bl); renk(p->bl,B_DUSMAN); op(0x639,"ii",p->h,g.ped); proof(p,1); Z.v=(float)H; T.st=1; Z.t1=g.now; Z.t2=g.now+5200; Z.len=0; T.run=g.now; say3(B,0); sound(1150); bosbar(0,"",0); return; }
    if(gone(p)){ slow_=g.now+1100; w_time(.55f); finish(1); return; } zpos(p); op(0x226,"iI",p->h,&hp); r=d2(p->x,p->y); T.run=g.now; e=g.now-Z.t1; reap(); p=Z.p;
    if(Z.q>hp&&T.st==5){ int d=(int)Z.q-hp; hp-=d; if(hp<1) hp=1; op(0x223,"ii",p->h,hp); } Z.q=(float)hp;                       /* twice the harm while he is weak */
    if(r>95) T.v+=g.dt; else T.v=0; if(T.v>7){ finish(2); return; }
    ph=hp>H*2/3?0:hp>H/3?1:2; if(ph>Z.len&&T.st!=1){ Z.len=ph; T.st=1; Z.t1=g.now; proof(p,1); op(0x687,"i",p->h); op(0x639,"ii",p->h,g.ped); say3(B,ph); fx("EXPLOSION_TINY",p->x,p->y,p->z); sound(1085); Z.alarm=0; Z.no=0; unblip(&Z.o[0].bl); unblip(&Z.o[1].bl); unblip(&Z.o[2].bl); memset(Z.o,0,sizeof Z.o); bosbar((float)hp/H,"",0); return; }
    if(T.st==1){ halo(p,255,70,50,8); bosbar(e<1500&&!Z.len?e/1500.f:(float)hp/H,"",0); if(e>1700){ T.st=2; proof(p,0); op(0x5E2,"ii",p->h,g.ped); p->t=g.now; if(Z.t2<g.now+2200) Z.t2=g.now+2200; if(B->gmodel&&(B->style!=RS_KOMUTAN)&&Z.len==2) Z.sel=2; } return; }
    if(Z.sel>0&&g.now>Z.t3){ Z.t3=g.now+400; i=Z.n; guard(B,i); if(Z.n>i) Z.sel--; }                                    /* helpers that are on their way */
    if(T.st==2&&g.now-p->t>7000){ p->t=g.now; op(0x5E2,"ii",p->h,g.ped); } for(i=1;i<Z.n;i++) if(g.now-Z.p[i].t>7000){ Z.p[i].t=g.now; op(0x5E2,"ii",Z.p[i].h,g.ped); }
    if(T.st==5){ halo(p,255,220,60,8); bosbar((float)hp/H,"SERSEMLED\xdd",2); if(e>3400){ T.st=2; op(0x687,"i",p->h); op(0x5E2,"ii",p->h,g.ped); p->t=g.now; Z.t2=g.now+4600-Z.len*900; } return; }
    switch(B->style){
        case RS_BOGA:                                                       /* stands still, then runs at the place where the player is: step aside and he is dazed */
            if(T.st==2){ bosbar((float)hp/H,"",0); if(g.now>Z.t2&&r>5&&r<26){ T.st=3; Z.t1=g.now; op(0x687,"i",p->h); op(0x639,"ii",p->h,g.ped); sound(1085); } }
            else if(T.st==3){ halo(p,255,40,30,8); bosbar((float)hp/H,"HAZIRLANIYOR",1); if(e>(unsigned)(1250-Z.len*200)){ a=atan2f(g.y-p->y,g.x-p->x); Z.f[0]=g.x+cosf(a)*4; Z.f[1]=g.y+sinf(a)*4; T.st=4; Z.t1=g.now; op(0x5D3,"ifffii",p->h,Z.f[0],Z.f[1],g.z-1,7,4000); } }
            else { halo(p,255,40,30,8); bosbar((float)hp/H,"SALDIRIYOR",1); if(r<1.7f&&fabsf(p->z-g.z)<2.5f){ x=g.x-p->x; y=g.y-p->y; a=hyp(x,y)+.01f; hurt(opt_zor?26.f:18.f); if(!g.kind) op(0x83C,"ifff",g.ped,x/a*7,y/a*7,4.); op(0x18C,"fffi",g.x,g.y,g.z,1136); T.st=2; op(0x5E2,"ii",p->h,g.ped); p->t=g.now; Z.t2=g.now+5200-Z.len*900; } else if(e>2600||hyp(p->x-Z.f[0],p->y-Z.f[1])<1.5f){ T.st=5; Z.t1=g.now; op(0x687,"i",p->h); op(0x5C5,"ii",p->h,-1); sound(1138); } } break;
        case RS_NISAN:                                                      /* red rings on the ground: leave them before they go off. After every third volley he has to load */
            bosbar((float)hp/H,Z.no?"\xc7""EMBERDEN \xc7IK!":"",Z.no?1:0);
            if(!Z.no&&g.now>Z.t2&&r<70){ Z.no=2+Z.len; for(i=0;i<Z.no;i++){ ZP* o=Z.o+i; float k=.55f+i*.45f,gz=0; memset(o,0,sizeof *o); o->x=g.x+g.vx*k+(i?rnd(700)*.01f-3.5f:0); o->y=g.y+g.vy*k+(i?rnd(700)*.01f-3.5f:0); op(0x2CE,"fffF",o->x,o->y,g.z+1,&gz); o->z=fabsf(gz-g.z)<4?gz:g.z-1; o->t=g.now+1350+i*430; } sound(1085); }
            for(i=0;i<Z.no;i++){ ZP* o=Z.o+i; int j; if(o->k) continue; if((int)(g.now-o->t)>=0){ o->k=1; blast(o->x,o->y,o->z,3.5f,opt_zor?24.f:16.f); continue; } if(i<4) for(j=0;j<8;j++){ a=j*.7854f; glow(22+i*8+j,o->x+cosf(a)*3.3f,o->y+sinf(a)*3.3f,o->z+.25f,.7f,255,(int)(o->t-g.now)>500?120:30,20); } }
            if(Z.no&&(int)(g.now-Z.o[Z.no-1].t)>250){ memset(Z.o,0,sizeof Z.o); Z.no=0; Z.t2=g.now+4300-Z.len*700; if(++Z.alarm>=3){ Z.alarm=0; T.st=5; Z.t1=g.now; op(0x687,"i",p->h); op(0x5C5,"ii",p->h,-1); } } break;
        case RS_KOMUTAN:                                                    /* nothing hurts him as long as his men stand */
            if(!Z.alarm){ Z.alarm=1; Z.sel=2+Z.len; Z.t3=0; Z.pos=0; Z.t2=g.now; } if(Z.n>1) Z.pos=1; i=Z.sel>0||Z.n>1; if(i&&!Z.pos&&g.now-Z.t2>9000){ Z.sel=0; i=0; } proof(p,i); if(i){ halo(p,70,150,255,8); bosbar((float)hp/H,"KORUMALARI VAR",3); } else bosbar((float)hp/H,"SAVUNMASIZ",2); break;
        case RS_ZIRH:                                                       /* his armour gets its power from three lights: touch them all and it is off for a while */
            if(!Z.alarm){ if(!Z.no){ for(i=0;i<3;i++) if(!spots(p->x,p->y,p->z,Z.w+i*2.094f+rnd(60)*.01f,10,18,&Z.o[i].x,&Z.o[i].y,&Z.o[i].z)){ Z.o[i].x=g.x+cosf(i*2.f)*6; Z.o[i].y=g.y+sinf(i*2.f)*6; Z.o[i].z=g.z-1; } Z.ns=1; for(i=0;i<3;i++){ op(0x18A,"fffI",Z.o[i].x,Z.o[i].y,Z.o[i].z,&Z.o[i].bl); if(Z.o[i].bl){ renk(Z.o[i].bl,B_YER); op(0x168,"ii",Z.o[i].bl,2); } } Z.no=3; Z.w+=.9f; } proof(p,1); halo(p,70,150,255,8);
                { int k=0; for(i=0;i<3;i++){ ZP* o=Z.o+i; if(o->k){ k++; continue; } mark(1+i,o->x,o->y,o->z,1.3f); if(d2(o->x,o->y)<1.9f&&fabsf(g.z-o->z)<4&&!g.kind){ o->k=1; k++; unblip(&o->bl); sound(1138); fx("EXPLOSION_TINY",o->x,o->y,o->z+.5f); } } bosbar((float)hp/H,k==0?"ZIRH A\xc7IK: 3 KAYNAK":k==1?"ZIRH A\xc7IK: 2 KAYNAK":"ZIRH A\xc7IK: 1 KAYNAK",3); if(k==3){ Z.alarm=1; Z.t1=g.now; Z.no=0; memset(Z.o,0,sizeof Z.o); proof(p,0); } } }
            else { halo(p,255,220,60,4); bosbar((float)hp/H,"ZIRH KAPALI: VUR!",2); if(e>(unsigned)(15000-Z.len*2500)){ Z.alarm=0; sound(1085); } } break;
        case RS_HAYALET:                                                    /* gone in smoke, then behind the player's back */
            if(T.st==2){ bosbar((float)hp/H,"",0); if(g.now>Z.t2){ T.st=3; Z.t1=g.now; fx("EXPLOSION_DOOR",p->x,p->y,p->z-.5f); proof(p,1); op(0x687,"i",p->h); op(0x337,"ii",p->h,0); Z.held=0; Z.hid=1; sound(1085); } }
            else if(T.st==3){ bosbar((float)hp/H,"KAYBOLDU: ARKANA BAK!",1); if(e>1100){ a=atan2f(-g.hy,-g.hx)+(rnd(80)-40)*.01f; Z.ns=0; if(spot(g.x,g.y,g.z-1,a,4.5f,&x,&y,&z)||e>1900){ if(e<=1900) op(0xA1,"ifff",p->h,x,y,z+.1f); op(0x337,"ii",p->h,1); Z.hid=0; proof(p,0); fx("EXPLOSION_DOOR",x=e<=1900?x:p->x,e<=1900?y:p->y,p->z-.5f); op(0x5E2,"ii",p->h,g.ped); p->t=g.now; T.st=4; Z.t1=g.now; } } }
            else { halo(p,255,220,60,6); bosbar((float)hp/H,"SAVUNMASIZ",2); if(e>2600){ T.st=2; Z.t2=g.now+5600-Z.len*1200; } } break; }
    if(T.b) show((float)(H-hp),(float)H,4); }
static void zarac(void){                                                    /* the boss sits in an armoured car: mines behind him, then he rams, then his engine is too hot */
    const BOSS* B=bos+T.b->ref; float x,y,z,h,r,a; int i,hp=0,H=opt_zor?B->hp:B->hp*3/4,ph; unsigned e; ZP* c=Z.c;
    if(!Z.nc){ T.run=g.now; if(g.now-T.t0>22000){ finish(3); return; } i=need(B->model); if(!need(B->wep)) i=0; if(!i||g.now<T.s2) return; T.s2=g.now+400; if(!ahead(62,&x,&y,&z,&h)||zcar(B->model,B->wep,x,y,z,turn(h,x-g.x,y-g.y))<0) return; op(0x224,"ii",c->h,H+260); op(0xAF,"ii",c->h,1); op(0xAD,"if",c->h,20.); op(0xAE,"ii",c->h,2); op(0x186,"iI",c->h,&c->bl); renk(c->bl,B_DUSMAN); T.st=1; Z.t1=g.now; Z.q=(float)(H+260); say3(B,0); sound(1150); return; }
    if(cgone(0)){ finish(1); return; } cpos(0); op(0x227,"iI",c->h,&hp); r=d2(c->x,c->y); T.run=g.now; e=g.now-Z.t1; if(Z.q>hp){ int d=(int)((Z.q-hp)*(T.st==3?1.6f:.6f)); hp-=d; if(hp<250) hp=250; op(0x224,"ii",c->h,hp); } Z.q=(float)hp; hp-=260; if(hp<=0){ op(0xAF,"ii",c->h,0); op(0xAD,"if",c->h,0.); if(op(0xDF,"i",Z.cd[0])) op(0x633,"i",Z.cd[0]); blast(c->x,c->y,c->z,0,0); finish(1); return; }
    if(r>300) T.v+=g.dt; else T.v=0; if(T.v>10){ finish(2); return; } ph=hp>H*2/3?0:hp>H/3?1:2; if(ph>Z.len){ Z.len=ph; say3(B,ph); }
    for(i=0;i<6;i++){ ZP* o=Z.o+i; if(!o->k) continue; glow(22+i,o->x,o->y,o->z+.35f,.8f+.4f*((g.now/160)&1),255,30,20); if(d2(o->x,o->y)<3.4f&&fabsf(g.z-o->z)<4&&g.now-o->t>500){ o->k=0; blast(o->x,o->y,o->z,5,24); } else if(g.now-o->t>26000) o->k=0; }
    if(T.st==1){ bosbar((float)hp/H,"MAYIN BIRAKIYOR",1); if(g.now>=T.s2){ T.s2=g.now+900; a=r>90?12.f:r<25?27.f:21.f; op(0xAD,"if",c->h,a); } if(g.now>Z.t3&&r<130){ ZP* o=Z.o+Z.pos++%6; Z.t3=g.now+1500-Z.len*350; o->k=1; o->t=g.now; o->x=c->x; o->y=c->y; o->z=c->z-.6f; } if(e>11000){ T.st=2; Z.t1=g.now; op(0xAF,"ii",c->h,2); op(0xAD,"if",c->h,34.); sound(1085); } }
    else if(T.st==2){ bosbar((float)hp/H,"SANA \xc7""ARPIYOR",1); if(e>(unsigned)(7000+Z.len*1500)){ T.st=3; Z.t1=g.now; op(0xAF,"ii",c->h,1); op(0xAD,"if",c->h,5.); fx("OVERHEAT_CAR_ELECTRIC",c->x,c->y,c->z+.6f); } }
    else { bosbar((float)hp/H,"MOTORU KIZDI: VUR!",2); for(i=0;i<6;i++){ a=i*1.047f+g.now*.004f; glow(60+i,c->x+cosf(a)*2.6f,c->y+sinf(a)*2.6f,c->z+.4f,.8f,255,220,60); } if(e>6000){ T.st=1; Z.t1=g.now; op(0xAD,"if",c->h,21.); } }
    show((float)(H-hp),(float)H,4); }
/* ---- short tasks for the extras ---------------------------------------------------------------------------------------------------------------------------------------------------- */
static int wclass(int w){ return w<16||w==0?0:w<=24&&w>=22?1:w>=25&&w<=27?2:w==28||w==29||w==32?3:w==30||w==31?4:w==33||w==34?5:6; }   /* fists and things to hit with, pistols, shotguns, small automatic ones, rifles, sniper rifles, the rest */
static void kombo(void){ const BEAT* b=T.b; int c=g.kills-T.base; if(c>Z.k){ if(!Z.pos||g.now-Z.t1<=(unsigned)b->b*1000) Z.pos+=c-Z.k; else Z.pos=c-Z.k; Z.t1=g.now; Z.k=c; sound(1138); } if(Z.pos&&g.now-Z.t1>(unsigned)b->b*1000) Z.pos=0; show((float)Z.pos,(float)b->a,0); if(Z.pos>=b->a) finish(1); }
static void silahla(void){ const BEAT* b=T.b; int c=g.kills-T.base; if(c>Z.k){ if(wclass(g.wep)==b->a&&(b->a||!g.kind)){ T.n+=c-Z.k; sound(1138); } Z.k=c; } show((float)T.n,(float)b->b,0); if(T.n>=b->b) finish(1); }
static void geri(void){ const BEAT* b=T.b; float f=g.vx*g.hx+g.vy*g.hy; if(f<-4.5f&&!g.air) T.v+=g.dt; show(T.v,(float)b->a,1); if(T.v>=b->a) finish(1); }
static void fren(void){ const BEAT* b=T.b; if(g.spd>=b->a){ Z.t1=g.now; if(!T.st){ T.st=1; sound(1083); } } if(T.st&&g.spd<6&&g.now-Z.t1<(unsigned)b->b*100+1){ finish(1); return; } if(T.st&&g.now-Z.t1>(unsigned)b->b*100) T.st=0; meter(g.spd,(float)b->a,T.st?"FRENE BAS! %d km/s":"%d km/s",(int)g.spd); }
static void atla(void){ const BEAT* b=T.b; if(g.kind) { T.v=g.spd; Z.t1=g.now; } else if(T.v>=b->a&&g.now-Z.t1<1500&&g.alive){ finish(1); return; } meter(g.kind?g.spd:0,(float)b->a,"%d km/s",(int)(g.kind?g.spd:0)); }
static void selfi(void){ if(!opt_tel){ finish(3); return; } if((T.b->x||T.b->y)&&!zgo(10,1)) return; P.gm=GM_KAM; gm_=0; Z.k=1; show(0,1,4); if(P.on&&P.selfie==1&&P.shot) Z.pos=1; if(Z.pos&&!P.shot) finish(1); }
/* ---- start and every frame --------------------------------------------------------------------------------------------------------------------------------------------------------------- */
static const char* scene_start(const BEAT* b,float* s){                     /* the first line when it is made here, the time in seconds */
    static char tx[200]; memset(&Z,0,sizeof Z); Z.ts=g.now; T.base=0; *s=b->t?(float)b->t:90; show(0,1,4); T.model=0;
    switch(b->type){ case T_ARA: if(b->a==1){ sprintf(Z.num,"%d%d%d%d",1+rnd(9),rnd(10),rnd(10),rnd(10)); sprintf(tx,b->msg,Z.num); Z.fmt=tx; return tx; } break; case T_KOMBO: case T_SILAH: T.base=g.kills; break; case T_KAC: *s=b->b*(opt_zor?1.f:1.3f); break; } return b->msg; }
static void olay(void);                                                     /* sokak.src.c */
static void scene(void){
    switch(T.b->type){ case T_ARA: ara(); break; case T_SORU: soru(); break; case T_KONUS: konus(); break; case T_DINLE: dinle(); break; case T_FOTO: kanit(); break; case T_SINYAL: sinyal(); break; case T_KILIT: kilit(); break; case T_KABLO: kablo(); break; case T_SIFRE: sifre(); break; case T_HAFIZA: hafiza(); break; case T_NABIZ: nabiz(); break; case T_DENGE: denge(); break; case T_HAT: hat(); break;
        case T_SIZ: siz(); break; case T_TASI: tasi(); break; case T_KUR: kur(); break; case T_SAVUN: savun(); break; case T_KORU: koru(); break; case T_YAYA: yaya(); break; case T_SORGU: sorgu(); break; case T_BUL: bul(); break; case T_GOLGE: golge(); break; case T_KAC: kac(); break;
        case T_ROTA: rota(); break; case T_HIZB: hizb(); break; case T_YUK: yuk(); break; case T_YAKIT: yakit(); break; case T_PARK: park(); break; case T_YANYANA: yanyana(); break; case T_KONVOY: konvoy(); break; case T_PAKET: paket(); break; case T_DEVRIYE: devriye(); break; case T_POLIS: polis(); break; case T_KSIFRE: ksifre(); break;
        case T_ASILI: asili(); break; case T_ALCAK: alcak(); break; case T_BIRAK: birak(); break; case T_REIS: if(bos[T.b->ref].style==RS_ARAC) zarac(); else reis(); break; case T_KOMBO: kombo(); break; case T_SILAH: silahla(); break; case T_GERI: geri(); break; case T_FREN: fren(); break; case T_ATLA: atla(); break; case T_SELFI: selfi(); break; case T_OLAY: olay(); break; } }
