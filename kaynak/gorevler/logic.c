/* TopalGorev: what happens on top of the story missions. No game addresses in here: the game side (TopalGorev.c) and the
   test world (test.c) both provide the functions declared in "world". Nothing here can fail or block a mission. */
#include <math.h>
#include <string.h>
#include <stdio.h>
#include <stdarg.h>
enum{T_COL,T_CONE,T_RING,T_SPEED,T_TOP,T_AIRT,T_HOP,T_WHEEL,T_DRIFT,T_NEAR,T_CLEAN,T_KILL,T_HEAD,T_NOHURT,T_CARS,T_HONK,T_REACH,T_RAMP,T_RIVAL,T_CHASE,T_ESCAPE,T_THUGS,T_BOSS,T_DANCE,T_STOP,T_HUNT,T_TAIL,
    /* the kinds of sahne.c */ T_ARA,T_SORU,T_KONUS,T_DINLE,T_FOTO,T_SINYAL,T_KILIT,T_KABLO,T_SIFRE,T_HAFIZA,T_NABIZ,T_DENGE,T_HAT,T_SIZ,T_TASI,T_KUR,T_SAVUN,T_KORU,T_YAYA,T_SORGU,T_BUL,T_GOLGE,T_KAC,T_ROTA,T_HIZB,T_YUK,T_YAKIT,T_PARK,T_YANYANA,T_KONVOY,T_PAKET,T_DEVRIYE,T_POLIS,T_KSIFRE,T_ASILI,T_ALCAK,T_BIRAK,T_REIS,T_KOMBO,T_SILAH,T_GERI,T_FREN,T_ATLA,T_SELFI,T_OLAY};
#define SCENE(t) ((t)>T_TAIL)
enum{K_SAY,K_TASK,K_HELP,K_BAR};
enum{C_ANY,C_FOOT,C_DRIVE,C_CAR,C_BIKE,C_FLY};
enum{E_TURBO,E_TAMIR,E_KALKAN,E_CAN,E_AGIR,E_RADYO,E_BOS,E_N};
typedef struct{short key,grp;unsigned char kind,type,cond,gift;short d;int a,b,c;float x,y,z,h;const char *who,*msg,*text,*win,*lose;int rew;short ref,t;}BEAT;      /* ref: dialogue, route or boss (0 none), t: seconds (0 the kind's own) */
typedef struct{const char *name,*pass,*title;const char*const* keys;int nk;const BEAT* b;int nb,quiet,tier;}MIS;
/* changes inside a mission: a place where the mission waits for a new step, and numbers that are replaced */
typedef struct{const char* q;const char* o[3];int ok;const char* r;}DQ;                /* a question, three ways to answer, the right one, what is said after it */
typedef struct{const char *who,*open;int n;const DQ* q;const char *bad,*close;}DLG;
typedef struct{int n;float p[14][3];}ROTA;
typedef struct{const char* name;int model,wep,hp,style,gmodel;const char* line[3];}BOSS;
typedef struct{short mis,beat,n;int at;unsigned char len,post;float tx,ty;unsigned char was[8];}GATE;
typedef struct{short mis;int at;unsigned char len,was[5],now[5],hard;}EDIT;
#include "gorgen.h"
/* ---- world ------------------------------------------------------------------------------------------------------ */
typedef struct{
    unsigned now; float dt; int mission,passed; int playing,scene,alive; float x,y,z,hx,hy; int ped,veh,kind,drv,jet; /* kind 1 car 2 bike 3 bicycle 4 boat 5 plane 6 helicopter 7 other */
    float spd,vx,vy,vz,fz,uz; int air; float vhp,hp,maxhp,ar; int area,kills,heads,cars,horn,wanted,wep,kK,kJ,ku,kb,kup,kdn,hu,hl,hr,hup,hdn,hk,dig; int pq,pt,pu,pd,pl,pr,pok,pbk,psp,hour,min; int msg,msgn; int tgt; float tx,ty; int gate; }GS;          /* gate: the mission waits at this new step, -1 = it runs */
typedef struct{int h;float x,y,z;}NV;
static GS g;
static int op(int id,const char* f,...);                    /* run one script command: i f s in, I F out; returns its condition */
static void glow(int id,float x,float y,float z,float size,int r,int gr,int b);
static int tload(int model); static void tfree(int model);  /* 1 when the model is in memory */
static int nearveh(NV* o,int max); static void shove(float x,float y,float z); static int svar(int global,int i); static float svarf(int global,int i);
static void w_grav(float k); static void w_time(float k); static void w_traffic(float k);   /* k<0: give back */
static void w_still(int on); static void w_clock(int hour); static void w_weather(int w);              /* w<0: give back */
static void gate_open(int k);                                              /* lets the mission go on */
static int rnd(int n);
static void hurt(float extra);                                             /* takes more from the player, never the last bit */
static int opt_help=1,opt_main=1,opt_zor=1; static float opt_hard=1;
/* ---- what the screen shows --------------------------------------------------------------------------------------- */
static struct{
    int on;
    const char *sw,*st; unsigned s0,s1; int stask;             /* subtitle */
    int card; const char *cw,*ct; float cp,cm; int cunit; unsigned c0; float left; int crew; const char* cres; int cgift; int cmain,colay; int ck; char note[80]; const char *rn,*rs; float rf; int rc;   /* card 1 running 2 won 3 lost 4 dropped; ck: may be skipped; note: own words under the bar; rn..rc: a boss */
    struct{int id;unsigned t0,t1;}ef[3];
    const char* bn; float bf; unsigned b0;
    int sum,swon,sall,scash; const char* stitle; unsigned sum0;
}U;
static void pts_add(int n); static int bits(void); static void bit(int b,int on); static int opt_room;
/* ---- helpers ----------------------------------------------------------------------------------------------------- */
#define SEC(x) ((unsigned)((x)*1000))
static float d2(float x,float y){ float a=x-g.x,b=y-g.y; return sqrtf(a*a+b*b); }
static struct{const char *w,*t;unsigned ms;int task;}q[12]; static int nq;
static void sub(const char* who,const char* t,int isTask){ if(!t||!*t||nq>=12) return; q[nq].w=who; q[nq].t=t; q[nq].task=isTask; q[nq].ms=1700+52*(unsigned)strlen(t); nq++; }
#ifdef SELFTEST
static void sound(int n){ (void)n; }                                        /* the check program has no sound card set up */
#else
static void sound(int n){ op(0x18C,"fffi",0.,0.,0.,n); }
#endif
/* ---- state of one mission ------------------------------------------------------------------------------------------- */
static void ZK_off(void);
static int cm=-1,lastmsg,won,all,cash; static unsigned mt0; static char fired[40];
typedef struct{const BEAT* b;unsigned at;}PD; static PD pd[12]; static int np;
static int barv=-1,barg,barc; static float barm; static unsigned bardead;
#define ISMAIN(b) ((b)>=mb&&(b)<mb+NMB)
static unsigned char gst[NGATE];                                           /* 0 not reached 1 running 2 done */
static int wset;
/* one challenge */
static struct{const BEAT* b; unsigned t0,run,lim,bad,nocond; int st,n,base,obj,blip,model,model2,gun,h[3],drv[3],pas[3],bl[3],nh,dead; float ox,oy,oz,oh,v,best,ang,fx,fy; unsigned s1,s2; int cand[6]; float candhp[6]; int done[8],nd; int airb,counted; }T;
static void unblip(int* b){ if(*b){ op(0x164,"i",*b); *b=0; } }
static void unobj(void){ if(T.obj){ op(0x108,"i",T.obj); T.obj=0; } unblip(&T.blip); }
static void zend(int res); static void scene(void); static const char* scene_start(const BEAT* b,float* s); static void sahne_forget(void); static int kiphead(void); static void anim_off(const char* n);
static struct{int gate,i,fail,res,told,hour,min;unsigned at,st;float w,bad,nov;}CH;          /* the chain of steps the mission waits at */
static void letgo(int killable){
    int i; if(T.b&&SCENE(T.b->type)) zend(killable?1:2); unobj(); for(i=0;i<T.nh;i++){ unblip(&T.bl[i]);
        if(T.drv[i]){ if(!op(0x118,"i",T.drv[i])){ op(0x687,"i",T.drv[i]); } op(0x1C2,"i",T.drv[i]); } if(T.pas[i]){ if(!op(0x118,"i",T.pas[i])) op(0x687,"i",T.pas[i]); op(0x1C2,"i",T.pas[i]); }
        if(T.h[i]){ if(T.b->type==T_THUGS||T.b->type==T_BOSS||T.b->type==T_STOP){ if(!op(0x118,"i",T.h[i])) op(0x687,"i",T.h[i]); op(0x1C2,"i",T.h[i]); } else { if(!op(0x119,"i",T.h[i])){ op(0xAF,"ii",T.h[i],1); op(0xAD,"if",T.h[i],T.b->type==T_HUNT&&killable?0.:14.); } op(0x1C3,"i",T.h[i]); } } }
    if(T.model) tfree(T.model); if(T.model2) tfree(T.model2); if(T.gun) tfree(T.gun); if(T.b&&T.b->type==T_DANCE&&T.st) { T.st=0; anim_off("DANCING"); } T.model=T.model2=T.gun=0; T.nh=0; }
static void finish(int res){                                   /* 1 won 2 lost 3 dropped */
    const BEAT* b=T.b; int mn; if(!b) return; mn=ISMAIN(b); letgo(res==1); if(mn){ CH.res=res; CH.at=g.now+(res==1?2300:res==2?3400:500); } U.card=res+1; U.c0=g.now; U.left=-1; U.cgift=0;
    if(res==1){ if(!mn){ won++; cash+=b->rew; pts_add(b->rew); } sound(1058); U.cp=U.cm; U.cres=b->win&&*b->win?b->win:wintext[rnd(NWIN)]; 
        if(b->gift){ U.cgift=b->gift; if(b->gift=='H'){ op(0x223,"ii",g.ped,(int)g.maxhp); op(0x35F,"ii",g.ped,100); } else if(b->gift=='A') op(0x35F,"ii",g.ped,100);
            else if(b->gift=='M'&&g.wep>=22&&g.wep<=34) op(0x1B2,"iii",g.ped,g.wep,120); else if(b->gift=='Z'&&g.veh){ op(0x224,"ii",g.veh,1000); if(g.kind<=2) op(0xA30,"i",g.veh); }
            else if(b->gift=='N'){ int s=svar(1,520); if(s&&!op(0x118,"i",s)) op(0x2E2,"ii",s,96); } } }
    else if(res==2){ sound(1139); U.cres=b->lose&&*b->lose?b->lose:losetext[rnd(NLOSE)];  }
    else { U.cres=""; if(mn) U.card=0; else all--; }
    if(U.cres&&*U.cres) sub("",U.cres,0); T.b=0; }
static void show(float p,float m,int unit){ U.cp=p>m?m:p; U.cm=m; U.cunit=unit; }      /* unit 0 count 1 seconds 2 km/h 3 metres 4 none 5 damage left 10 own words */
/* a spot on the road ahead (towards the mission's own target when there is one) */
static int node(float x,float y,float z,float* ox,float* oy,float* oz,float* oh){ *ox=*oy=*oz=*oh=0; op(0x3D3,"fffFFFF",x,y,z,ox,oy,oz,oh); return (*ox||*oy)&&fabsf(*ox-x)<60&&fabsf(*oy-y)<60; }
static void aim(float* dx,float* dy){
    float l; *dx=g.hx; *dy=g.hy; if(g.tgt&&(l=d2(g.tx,g.ty))>140){ *dx=*dx*.45f+(g.tx-g.x)/l*.75f; *dy=*dy*.45f+(g.ty-g.y)/l*.75f; }
    l=sqrtf(*dx**dx+*dy**dy); if(l<.05f){ *dx=g.hx; *dy=g.hy; l=1; } *dx/=l; *dy/=l; }
static int ahead(float D,float* x,float* y,float* z,float* h){
    static const float A[7]={0,.3f,-.3f,.6f,-.6f,1,-1}; float dx,dy; int k; aim(&dx,&dy);
    for(k=0;k<7;k++){ float c=cosf(A[k]),s=sinf(A[k]),ex=dx*c-dy*s,ey=dx*s+dy*c,r;
        if(!node(g.x+ex*D,g.y+ey*D,g.z,x,y,z,h)) continue; r=d2(*x,*y);
        if(r>D*.5f&&r<D*1.9f&&fabsf(*z-g.z)<35&&(*x-g.x)*dx+(*y-g.y)*dy>.25f*r) return 1; }
    return 0; }
/* a dot on the map says what it is: the marks add-on draws a picture for each, the plain game a colour. The last two colours are only for extras. */
enum{B_YER,B_ESYA,B_DUSMAN,B_HEDEF,B_DOST};
static void renk(int bl,int what){ int ek=T.b&&!ISMAIN(T.b),c; if(!bl) return; if(what==B_DOST) c=2; else if(ek) c=what==B_DUSMAN?(int)0xB04BFFFE:(int)0xB04BFFFF; else if(what==B_DUSMAN) c=0; else c=what==B_ESYA?1:8; op(0x165,"ii",bl,c); }
static void blipat(float x,float y,float z){ op(0x18A,"fffI",x,y,z,&T.blip); if(T.blip){ renk(T.blip,B_YER); op(0x168,"ii",T.blip,3); } }
static float turn(float h,float dx,float dy){ float r=h*.0174533f; if(-sinf(r)*dx+cosf(r)*dy<0) h+=180; return h>=360?h-360:h; }
static int caron(float x,float y,float z,float h,int i){           /* car with a driver at a node */
    op(0xA5,"ifffI",T.model,x,y,z,&T.h[i]); if(!T.h[i]) return 0; op(0x175,"if",T.h[i],h); op(0x129,"iiiI",T.h[i],20,T.model2,&T.drv[i]); return 1; }
/* ---- starting a challenge --------------------------------------------------------------------------------------------- */
static int condok(int c){
    switch(c){ case C_FOOT: return g.kind==0&&!g.jet; case C_DRIVE: return g.drv&&g.kind>=1&&g.kind<=3; case C_CAR: return g.drv&&g.kind==1; case C_BIKE: return g.drv&&(g.kind==2||g.kind==3);
        case C_FLY: return g.jet||(g.drv&&(g.kind==5||g.kind==6)); } return 1; }
static int fits(const BEAT* b){                                     /* worth starting here and now? 1 yes, 0 wait, -1 no */
    if(!condok(b->cond)) return 0;
    if(b->type==T_REACH&&d2(b->x,b->y)<b->a+130) return -1;
    if(b->type==T_RIVAL&&(d2(b->x,b->y)<450||g.area)) return -1;
    if((b->type==T_COL&&b->c==0||b->type==T_CONE||b->type==T_RAMP||b->type==T_CHASE||b->type==T_ESCAPE||b->type==T_THUGS||b->type==T_BOSS)&&g.area) return 0;
    if((b->type==T_HOP||b->type==T_WHEEL)&&g.kind==1) return 0;
    if(b->type==T_SILAH&&b->a>0){ static const char W[5][4]={{22,23,24},{25,26,27},{28,29,32},{30,31},{33,34}}; int i; if(g.kind) return 0; for(i=0;i<4;i++) if(W[b->a-1][i]&&op(0x491,"ii",g.ped,W[b->a-1][i])) return 1; return 0; }      /* only with such a weapon in the pocket */
    if((b->type==T_RING||b->type==T_ASILI||b->type==T_BIRAK)&&g.z<30&&!g.jet) return 0;
    if(b->type==T_AIRT&&g.kind==3) return 0;
    return 1; }
static void start(const BEAT* b){
    float s=60; const char* line=b->msg; memset(&T,0,sizeof T); T.b=b; T.t0=g.now; T.run=g.now+3200; T.model=0; U.cmain=ISMAIN(b); U.colay=b->type==T_OLAY; if(!U.cmain) all++;
    U.card=1; U.cw=b->who; U.ct=b->text; U.c0=g.now; U.crew=b->rew; U.cp=0; U.cm=1; U.cunit=4; U.left=-1; U.ck=0; if(SCENE(b->type)) line=scene_start(b,&s);
    sub(b->who,line,0); sub(U.cmain?"G\xD6REV":b->type==T_OLAY?"SOKAK OLAYI":"EK G\xD6REV",b->text,1); sound(1150);
    switch(b->type){
        case T_COL: case T_CONE: case T_RING: s=b->b*32.f+25; T.model=b->type==T_RING?0:b->a; show(0,(float)b->b,0); break;
        case T_SPEED: s=b->b*3.5f+45; show(0,(float)b->b,1); break; case T_TOP: s=80; show(0,(float)b->a,2); break;
        case T_AIRT: s=110; show(0,b->a/10.f,1); break; case T_HOP: s=75; show(0,(float)b->a,0); break;
        case T_WHEEL: case T_DRIFT: s=105; show(0,(float)b->a,1); break; case T_NEAR: s=120; show(0,(float)b->a,0); break;
        case T_CLEAN: s=b->b*4.f+30; T.v=g.vhp; show(0,(float)b->b,1); break;
        case T_KILL: s=(float)b->b; T.base=g.kills; show(0,(float)b->a,0); break; case T_HEAD: s=(float)b->b; T.base=g.heads; show(0,(float)b->a,0); break;
        case T_CARS: s=(float)b->b; T.base=g.cars; show(0,(float)b->a,0); break; case T_NOHURT: s=(float)b->b; T.v=g.hp+g.ar; show((float)b->a,(float)b->a,5); break;
        case T_HONK: s=60; T.base=g.horn; show(0,(float)b->a,0); break;
        case T_REACH: T.best=d2(b->x,b->y); s=T.best*1.4f/(g.kind?19.f:5.f)+14+b->b; show(0,T.best,3); break;
        case T_RAMP: s=100; T.model=b->a; show(0,1,4); break;
        case T_RIVAL: s=d2(b->x,b->y)/7.f+120; T.model=b->a; T.model2=b->b; T.best=d2(b->x,b->y); show(0,T.best,3); break;
        case T_CHASE: s=b->h+45; T.model=b->a; T.model2=b->b; show(0,b->h,1); break; case T_ESCAPE: s=110; T.model=b->a; T.model2=b->b; show(0,opt_zor?165.f:130.f,3); break;
        case T_THUGS: s=130; T.model=b->a; show(0,(float)b->c,0); break; case T_BOSS: s=160; T.model=b->a; show(0,1,4); break;
        case T_DANCE: s=60; show(0,(float)b->a,1); break;
        case T_STOP: s=99999; T.model=b->a; T.v=g.vhp; T.base=g.veh; show(0,1,4); break; case T_HUNT: s=(float)b->c+20; T.model=b->a; T.model2=b->b; show(0,100,9); break;
        case T_TAIL: s=b->c*3.f+45; T.model=b->a; T.model2=b->b; show(0,(float)b->c,1); break; }
    if(b->type==T_KILL||b->type==T_HEAD||b->type==T_CARS) T.run=g.now+1500;
    if(SCENE(b->type)){ if(T.b){ T.lim=SEC(s*(opt_hard<1?1:opt_hard)); } return; }
    T.lim=SEC(s*(b->type==T_CHASE||b->type==T_NOHURT||b->type==T_STOP?1:(b->type==T_KILL||b->type==T_HEAD||b->type==T_CARS)&&opt_hard<1?1:opt_hard)); }
/* ---- running it ----------------------------------------------------------------------------------------------------------- */
static void item(void){                                             /* things to collect, cones, rings */
    const BEAT* b=T.b; int ring=b->type==T_RING,foot=b->type==T_COL&&b->c,cone=b->type==T_CONE; float r;
    if(T.model&&!tload(T.model)) return;
    if(T.st==2){ /* a knocked cone flies off */ float k=(g.now-T.s1)*.001f; if(k>.7f||!T.obj){ unobj(); T.st=0; } else { op(0x1BC,"ifff",T.obj,T.ox+T.fx*k*7,T.oy+T.fy*k*7,T.oz+6*k-8*k*k); op(0x177,"if",T.obj,fmodf(k*900,360)); } return; }
    if(!T.st){ float D,x=0,y=0,z=0,h=0; if(g.now<T.s2) return; T.s2=g.now+400;
        if(ring){ float dx,dy; aim(&dx,&dy); D=g.spd/3.6f*5; if(D<110)D=110; if(D>330)D=330; x=g.x+dx*D; y=g.y+dy*D; z=g.z+(g.jet?rnd(9)-3:rnd(30)-8); T.fx=dx; T.fy=dy; T.v=g.jet?9.f:17.f; }
        else if(foot){ float a=rnd(628)*.01f; D=9.f+rnd(9); x=g.x+cosf(a)*D; y=g.y+sinf(a)*D; z=g.z; op(0x2C0,"fffFFF",x,y,z,&x,&y,&z); if((!x&&!y)||d2(x,y)>45||fabsf(z-g.z)>6) return; }
        else{ D=70+g.spd*.75f; if(D>170)D=170; if(!ahead(D,&x,&y,&z,&h)) return; }
        T.ox=x; T.oy=y; T.oz=z+b->h; T.st=1; T.s1=g.now;
        if(!ring){ op(0x29B,"ifffI",T.model,T.ox,T.oy,T.oz,&T.obj); if(!T.obj){ T.st=0; return; } op(0x382,"ii",T.obj,0); }
        blipat(T.ox,T.oy,T.oz); if(!ring&&!cone) renk(T.blip,B_ESYA); return; }
    r=d2(T.ox,T.oy);
    if(ring){ int i; float px=-T.fy,py=T.fx,s; for(i=0;i<14;i++){ float a=i*.4488f+g.now*.0012f; glow(i,T.ox+px*cosf(a)*T.v,T.oy+py*cosf(a)*T.v,T.oz+sinf(a)*T.v,g.jet?1.1f:2.4f,i&1?72:176,i&1?214:66,i&1?240:232); }
        s=(g.x-T.ox)*T.fx+(g.y-T.oy)*T.fy; if(s>-2){ float lx=(g.x-T.ox)*px+(g.y-T.oy)*py,lz=g.z-T.oz; int in=s<60&&lx*lx+lz*lz<(T.v*1.25f)*(T.v*1.25f); unobj(); T.st=0; if(in){ T.n++; sound(1138);  } } else if(r>520){ unobj(); T.st=0; } }
    else{ glow(0,T.ox,T.oy,T.oz+.2f,cone?.5f:1.1f,255,190,60); if(!cone) op(0x177,"if",T.obj,fmodf(g.now*.12f,360));
        if(r<(g.kind?(cone?2.9f:4.6f):1.7f)&&fabsf(g.z-T.oz)<5){ T.n++; sound(1138); if(cone){ T.st=2; T.s1=g.now; T.fx=g.hx; T.fy=g.hy; unblip(&T.blip); } else { unobj(); T.st=0; } }
        else{ float f=(T.ox-g.x)*g.hx+(T.oy-g.y)*g.hy; if(r>260||(g.now-T.s1>9000&&f<-25&&r>45)){ unobj(); T.st=0; } } }
    show((float)T.n,(float)b->b,0); if(T.n>=b->b){ unobj(); finish(1); } }
static void ramp(void){
    const BEAT* b=T.b; if(!tload(T.model)) return;
    if(!T.st){ float x,y,z,h,dx,dy,gz=0; if(g.now<T.s2) return; T.s2=g.now+500; if(!ahead(125,&x,&y,&z,&h)) return; dx=x-g.x; dy=y-g.y; h=turn(h,dx,dy); op(0x2CE,"fffF",x,y,z+2,&gz); if(fabsf(gz-z)>3) gz=z;
        op(0x29B,"ifffI",T.model,x,y,gz+1.15f,&T.obj); if(!T.obj) return; op(0x177,"if",T.obj,h); T.ox=x; T.oy=y; T.oz=gz; T.oh=h; T.st=1; T.n=0; blipat(x,y,gz); return; }
    { float r=d2(T.ox,T.oy),a=T.oh*.0174533f; int i; if(r<220) for(i=0;i<6;i++){ float s=(i&1)*7.4f-3.7f,k=(float)(i/2)*3-4; glow(i,T.ox+cosf(a)*s-sinf(a)*k,T.oy+sinf(a)*s+cosf(a)*k,T.oz+.35f+i/2*.9f,.45f,i&1?72:176,i&1?214:66,240); }
      if(r<9) T.s1=g.now; if(T.s1&&g.now-T.s1<2500&&g.air){ T.v+=g.dt; if(T.v>.3f){  finish(1); return; } } else T.v=0;
      if(r>240||(T.s1&&g.now-T.s1>4000&&r>70)||(!T.s1&&g.now-T.s2>6000&&(T.ox-g.x)*g.hx+(T.oy-g.y)*g.hy<-30&&r>60)){ unobj(); T.st=0; T.s1=0; } } (void)b; }
static void rival(void){
    const BEAT* b=T.b; float me=d2(b->x,b->y),he=T.best,x,y,z,v;
    if(!T.st){ float h,dx,dy; if(!tload(T.model)||!tload(T.model2)||g.now<T.s2) return; T.s2=g.now+500; if(!ahead(32,&x,&y,&z,&h)) return; dx=b->x-g.x; dy=b->y-g.y; if(!caron(x,y,z+1,turn(h,dx,dy),0)) return;
        T.nh=1; op(0xA7,"ifff",T.h[0],b->x,b->y,b->z); op(0xAD,"if",T.h[0],24.); op(0xAE,"ii",T.h[0],2); op(0x186,"iI",T.h[0],&T.bl[0]); renk(T.bl[0],B_DUSMAN); tfree(T.model); tfree(T.model2); T.model=T.model2=0; T.st=1; T.best=d2(b->x,b->y); T.run=g.now; return; }
    if(op(0x119,"i",T.h[0])||op(0x118,"i",T.drv[0])){ finish(1); return; }
    op(0xAA,"iFFF",T.h[0],&x,&y,&z); he=sqrtf((x-b->x)*(x-b->x)+(y-b->y)*(y-b->y)); T.v=he;
    if(g.now>=T.s2){ T.s2=g.now+1500; v=(opt_zor?26:23)+(he-me)*.07f; if(v<(opt_zor?18:15))v=opt_zor?18.f:15.f; if(v>42)v=42; op(0xAD,"if",T.h[0],v); if(g.now-T.s1>12000){ T.s1=g.now; op(0xA7,"ifff",T.h[0],b->x,b->y,b->z); } }
    show(T.best-me,T.best,3); U.cunit=me<=he?6:7;                        /* 6 ahead, 7 behind */
    if(me<55){ finish(1); return; } if(he<40){ finish(2); } }
static void chase(void){
    const BEAT* b=T.b; int i,esc=b->type==T_ESCAPE,live=0; float x,y,z,r,far_=0,near_=9999;
    if(!T.st){ float h; int k; if(!esc) T.gun=352; if(!tload(T.model)||!tload(T.model2)||(T.gun&&!tload(T.gun))||g.now<T.s2) return; T.s2=g.now+500;
        for(k=0;k<4;k++){ static const float A[4]={3.14f,2.6f,-2.6f,2}; float D=62.f+T.nh*14,c=cosf(A[k]),s=sinf(A[k]),ex=g.hx*c-g.hy*s,ey=g.hx*s+g.hy*c; if(node(g.x+ex*D,g.y+ey*D,g.z,&x,&y,&z,&h)&&(r=d2(x,y))>32&&r<130&&fabsf(z-g.z)<15) break; }
        if(k==4) return; i=T.nh; if(!caron(x,y,z+1,turn(h,g.x-x,g.y-y),i)) return; T.nh++;
        if(!esc){ op(0x1C8,"iiiiI",T.h[i],20,T.model2,0,&T.pas[i]); if(T.pas[i]){ op(0x1B2,"iii",T.pas[i],28,9999); op(0x2E2,"ii",T.pas[i],14); op(0x713,"iiiffffiii",T.pas[i],g.ped,-1,0.,0.,0.,1000.,8,0,35); } }
        op(0xAF,"ii",T.h[i],esc?4:2); op(0xAD,"if",T.h[i],esc?30.:34.); op(0xAE,"ii",T.h[i],2); op(0x186,"iI",T.h[i],&T.bl[i]); renk(T.bl[i],B_DUSMAN);
        if(T.nh>=b->c){ T.st=1; T.run=g.now; T.s1=g.now; tfree(T.model); tfree(T.model2); if(T.gun) tfree(T.gun); T.model=T.model2=T.gun=0; } return; }
    for(i=0;i<T.nh;i++){ if(op(0x119,"i",T.h[i])||op(0x118,"i",T.drv[i])){ if(T.bl[i]){ unblip(&T.bl[i]);  } continue; } live++; op(0xAA,"iFFF",T.h[i],&x,&y,&z); r=d2(x,y); if(r>far_) far_=r; if(r<near_) near_=r; }
    if(!live){ finish(1); return; }
    if(esc){ float far2=opt_zor?165.f:130.f; show(near_,far2,3); if(near_>far2){ T.v+=g.dt; if(T.v>2.5f) finish(1); } else T.v=0; }
    else{ if(near_<190) T.best+=g.dt; else{ T.v+=g.dt; if(T.v>9){ finish(1); return; } } show(T.best,b->h,1); if(T.best>=b->h) finish(1); } }
static void thugs(void){
    const BEAT* b=T.b; int i,boss=b->type==T_BOSS,need=boss?1:b->c,live=0,hp=0,wm=b->b==5?336:b->b==2?333:b->b==3?334:b->b==22?346:b->b==25?349:b->b==28?352:b->b==32?372:0; float x,y,z,r,near_=9999;
    if(need>3) need=3;
    if(!T.st){ float a; T.gun=wm; if(!tload(T.model)||(wm&&!tload(wm))||g.now<T.s2) return; T.s2=g.now+350; a=atan2f(g.hy,g.hx)+3.14159f+(rnd(240)-120)*.01f; x=g.x+cosf(a)*19; y=g.y+sinf(a)*19; z=g.z; op(0x2C0,"fffFFF",x,y,z,&x,&y,&z);
        if((!x&&!y)||(r=d2(x,y))<9||r>48||fabsf(z-g.z)>6) return; i=T.nh; op(0x9A,"iifffI",20,T.model,x,y,z,&T.h[i]); if(!T.h[i]) return; T.nh++;
        if(b->b) op(0x1B2,"iii",T.h[i],b->b,9999); op(0x2E2,"ii",T.h[i],opt_zor?45:25); if(opt_zor&&!boss) op(0x223,"ii",T.h[i],150); if(boss){ op(0x223,"ii",T.h[i],b->c); op(0x446,"ii",T.h[i],0); } op(0x5E2,"ii",T.h[i],g.ped); op(0x187,"iI",T.h[i],&T.bl[i]); renk(T.bl[i],B_DUSMAN);
        if(T.nh>=need){ T.st=1; T.run=g.now; tfree(T.model); if(wm) tfree(wm); T.model=T.gun=0; } return; }
    for(i=0;i<T.nh;i++){ if(op(0x118,"i",T.h[i])){ if(T.bl[i]){ unblip(&T.bl[i]);  } continue; } live++; op(0xA0,"iFFF",T.h[i],&x,&y,&z); r=d2(x,y); if(r<near_) near_=r; if(boss) op(0x226,"iI",T.h[i],&hp);
        if(g.now-T.s1>7000) op(0x5E2,"ii",T.h[i],g.ped); }
    if(g.now-T.s1>7000) T.s1=g.now; if(boss) show((float)(b->c-hp),(float)b->c,4); else show((float)(T.nh-live),(float)T.nh,0);
    if(!live) finish(1); else if(near_>110) finish(3); }
/* ---- steps that belong to the mission itself ------------------------------------------------------------------------------ */
static void stopat(void){                                           /* drive to a spot and stop there; somebody may be waiting */
    const BEAT* b=T.b; float x,y,z,h,r; int fixed=b->x!=0||b->y!=0,i;
    if(!T.st){ if(fixed){ T.ox=b->x; T.oy=b->y; T.oz=g.z; } else { static const float K[4]={1,.75f,1.3f,.55f}; if(g.now<T.s2) return; T.s2=g.now+400; if(!ahead(b->h*K[T.n++&3],&x,&y,&z,&h)) return; T.ox=x; T.oy=y; T.oz=z; T.oh=h; }
        T.st=1; T.best=d2(T.ox,T.oy)+1; T.v=g.vhp; T.base=g.veh; blipat(T.ox,T.oy,T.oz); return; }
    r=d2(T.ox,T.oy);
    if(fixed&&!T.airb&&r<90){ T.airb=1; if(node(T.ox,T.oy,g.z,&x,&y,&z,&h)&&fabsf(x-T.ox)<28&&fabsf(y-T.oy)<28){ T.ox=x; T.oy=y; T.oz=z; T.oh=h; unblip(&T.blip); blipat(x,y,z); } else T.oz=g.z; }
    if(!fixed&&r>T.best+420){ letgo(0); T.model=b->a; T.st=0; return; }
    if(b->a&&!T.nh&&r<150&&tload(T.model)){ float a=T.oh*.0174533f,gz=0; x=T.ox+cosf(a)*5.5f; y=T.oy+sinf(a)*5.5f; op(0x2CE,"fffF",x,y,T.oz+3,&gz); if(fabsf(gz-T.oz)>3) gz=T.oz; op(0x9A,"iifffI",4,T.model,x,y,gz+.2f,&T.h[0]); if(T.h[0]){ T.nh=1; op(0x173,"if",T.h[0],fmodf(T.oh+90,360)); tfree(T.model); T.model=0; } }
    if(b->c){ if(g.veh!=T.base||g.vhp>T.v){ T.base=g.veh; T.v=g.vhp; } if(T.v-g.vhp>b->c){ finish(2); return; } }
    if(r<230) for(i=0;i<9;i++){ float a=i*.698f+g.now*.001f; glow(i,T.ox+cosf(a)*3.6f,T.oy+sinf(a)*3.6f,T.oz+.35f,.8f,i%3?72:176,i%3?214:66,240); }
    show(T.best-r,T.best,8); if(r<(g.kind?(fixed?10.f:7.f):3.5f)&&fabsf(g.z-T.oz)<9&&g.spd<9) T.fx+=g.dt; else T.fx=0; if(T.fx>.6f) finish(1); }
static void quarry(void){                                           /* a car in front: ram it until it stops, or follow it */
    const BEAT* b=T.b; int tail=b->type==T_TAIL,hp=0; float x,y,z,h,r,v;
    if(!T.st){ if(!tload(T.model)||!tload(T.model2)||g.now<T.s2) return; T.s2=g.now+400; if(!ahead(tail?48.f:58.f,&x,&y,&z,&h)||!caron(x,y,z+1,turn(h,x-g.x,y-g.y),0)) return;
        T.nh=1; if(!tail) op(0x224,"ii",T.h[0],opt_zor?860:640); op(0xAF,"ii",T.h[0],1); op(0xAD,"if",T.h[0],tail?14.:20.); op(0xAE,"ii",T.h[0],2); op(0x186,"iI",T.h[0],&T.bl[0]); renk(T.bl[0],tail?B_HEDEF:B_DUSMAN); tfree(T.model); tfree(T.model2); T.model=T.model2=0; T.st=1; T.run=g.now; return; }
    if(op(0x119,"i",T.h[0])||op(0x118,"i",T.drv[0])){ finish(tail?2:1); return; }
    op(0xAA,"iFFF",T.h[0],&x,&y,&z); r=d2(x,y); if(g.now>=T.s2){ T.s2=g.now+900; v=tail?(r>60?9.f:14.5f):23-(r-30)*.07f; if(!tail){ if(v<11)v=11; if(v>23)v=23; } op(0xAD,"if",T.h[0],v); }
    if(r>(tail?180.f:290.f)) T.v+=g.dt; else T.v=0; if(T.v>9){ finish(2); return; }
    if(tail){ if(r>9&&r<(opt_zor?72:85)) T.best+=g.dt; show(T.best,(float)b->c,1); if(T.best>=b->c) finish(1); }
    else { op(0x227,"iI",T.h[0],&hp); show(opt_zor?(860-hp)/4.6f:(640-hp)/2.4f,100,9); if(hp<=400){ op(0x633,"i",T.drv[0]); finish(1); } } }
static void dance(void){
    if(T.st==0){ if(g.kJ&&g.spd<2){ op(0x4ED,"s","DANCING"); T.st=1; T.s2=g.now; } return; }
    if(T.st==1){ static const char* A[4]={"dnce_M_a","dnce_M_b","dnce_M_d","dnce_M_e"}; if(!op(0x4EE,"s","DANCING")){ if(g.now-T.s2>5000) finish(3); return; } op(0x812,"issfiiiii",g.ped,A[rnd(4)],"DANCING",4.,1,0,0,0,T.b->a*1000); T.st=2; T.s1=g.now; T.lim+=SEC(T.b->a); T.ox=g.x; T.oy=g.y; sound(1057); return; }
    { float k=(g.now-T.s1)*.001f; int i; for(i=0;i<6;i++){ float a=i*1.0472f+k*2.2f; glow(i,g.x+cosf(a)*2.2f,g.y+sinf(a)*2.2f,g.z-.6f+.5f*sinf(k*5+i),.6f,i%3==0?255:72,i%3==1?255:90,i%3==2?255:160); } show(k,(float)T.b->a,1); if(d2(T.ox,T.oy)>3){ finish(2); return; } if(k>=T.b->a){ finish(1); } } }
static void near_miss(void){
    NV v[24]; int n=nearveh(v,24),i,j; if(g.spd<60) return;
    for(i=0;i<n;i++){ float rx=v[i].x-g.x,ry=v[i].y-g.y,lon=rx*g.hx+ry*g.hy,lat=rx*g.hy-ry*g.hx; if(v[i].h==g.veh||fabsf(v[i].z-g.z)>2.5f) continue; lon=fabsf(lon); lat=fabsf(lat);
        for(j=0;j<T.nd&&T.done[j]!=v[i].h;j++); if(j<T.nd) continue; for(j=0;j<6&&T.cand[j]!=v[i].h;j++);
        if(lon<3.6f&&lat<3.4f&&lat>1.1f){ if(j==6){ for(j=0;j<6&&T.cand[j];j++); if(j<6){ T.cand[j]=v[i].h; T.candhp[j]=g.vhp; } } }
        else if(j<6&&lon>6){ T.cand[j]=0; if(g.vhp>=T.candhp[j]-1){ T.n++; sound(1138);  if(T.nd==8){ memmove(T.done,T.done+1,7*sizeof(int)); T.nd=7; } T.done[T.nd++]=v[i].h; } } } }
static void run(void){
    const BEAT* b=T.b; unsigned el; int c; float v;
    if(!g.playing&&!kiphead()){ T.bad+=(unsigned)(g.dt*1000); T.t0+=(unsigned)(g.dt*1000); T.run+=(unsigned)(g.dt*1000); if(T.bad>(ISMAIN(b)?7000u:2600u)) finish(3); return; } T.bad=0;
    if(!condok(b->cond)&&!(b->type==T_DANCE&&T.st)){ T.nocond+=(unsigned)(g.dt*1000); if(ISMAIN(b)&&T.nocond>2500&&T.nocond<2600&&!nq&&!U.st) sub("\xDDPUCU",b->cond==C_FOOT?"Ara\xE7tan in, bu ad\xFDm yaya.":b->cond==C_FLY?"Yeniden havalan.":"Araca geri d\xF6n.",0); if(T.nocond>(ISMAIN(b)?60000u:8000u)){ finish(ISMAIN(b)?2:3); return; } } else T.nocond=0;
    el=g.now>T.run?g.now-T.run:0; U.left=b->type==T_DANCE&&T.st?-1:(T.lim>el?(T.lim-el)*.001f:0); if(b->type==T_RIVAL||b->type==T_CLEAN) U.left=-1; if(b->type==T_CHASE||b->type==T_STOP||(SCENE(b->type)&&(el<200||T.run>g.now))) U.left=-1;
    if(SCENE(b->type)&&(!T.nocond||b->type==T_ATLA)) scene(); else switch(b->type){
        case T_COL: case T_CONE: case T_RING: item(); break;
        case T_SPEED: if(g.spd>=b->a&&!T.nocond) T.v+=g.dt; show(T.v,(float)b->b,1); if(T.v>=b->b) finish(1); break;
        case T_TOP: if(g.spd>T.v) T.v=g.spd; show(g.spd,(float)b->a,2); if(g.spd>=b->a) finish(1); break;
        case T_AIRT: if(g.air&&!T.nocond){ T.v+=g.dt; if(!T.airb){ T.airb=1;  } } else T.airb=0; show(T.v,b->a/10.f,1); if(T.v*10>=b->a) finish(1); break;
        case T_HOP: if(g.air) T.v+=g.dt; else{ if(T.v>.22f){ T.n++; sound(1138); } T.v=0; } show((float)T.n,(float)b->a,0); if(T.n>=b->a) finish(1); break;
        case T_WHEEL: if(g.fz>.24f&&g.spd>12&&!g.air&&!T.nocond) T.v+=g.dt; show(T.v,(float)b->a,1); if(T.v>=b->a) finish(1); break;
        case T_DRIFT: v=sqrtf(g.vx*g.vx+g.vy*g.vy); if(v>8&&!g.air&&!T.nocond){ float k=(g.vx*g.hx+g.vy*g.hy)/v; if(k<.965f&&k>.2f) T.v+=g.dt; } show(T.v,(float)b->a,1); if(T.v>=b->a) finish(1); break;
        case T_NEAR: near_miss(); show((float)T.n,(float)b->a,0); if(T.n>=b->a) finish(1); break;
        case T_CLEAN: if(T.nocond){ T.v=g.vhp; break; } if(g.vhp>T.v) T.v=g.vhp; if(T.v-g.vhp>b->a){ finish(2); break; } if(g.spd>25) T.best+=g.dt; show(T.best,(float)b->b,1); if(T.best>=b->b) finish(1); break;
        case T_KILL: c=g.kills-T.base; show((float)c,(float)b->a,0); if(c>=b->a) finish(1); break;
        case T_HEAD: c=g.heads-T.base; show((float)c,(float)b->a,0); if(c>=b->a) finish(1); break;
        case T_CARS: c=g.cars-T.base; show((float)c,(float)b->a,0); if(c>=b->a) finish(1); break;
        case T_NOHURT: v=g.hp+g.ar; if(v>T.v) T.v=v; v=b->a-(T.v-v); show(v<0?0:v,(float)b->a,5); if(v<0) finish(2); else if(el>=T.lim) finish(1); return;
        case T_HONK: c=g.horn-T.base; show((float)c,(float)b->a,0); if(c>=b->a) finish(1); break;
        case T_REACH: v=d2(b->x,b->y); show(T.best-v,T.best,3); U.cunit=8; if(v<b->a) finish(1); break;
        case T_RAMP: ramp(); break; case T_RIVAL: rival(); break; case T_CHASE: case T_ESCAPE: chase(); break; case T_THUGS: case T_BOSS: thugs(); break; case T_DANCE: dance(); break; case T_STOP: stopat(); break; case T_HUNT: case T_TAIL: quarry(); break; }
    if(!T.b) return; if(!SCENE(b->type)&&ISMAIN(b)&&!T.st&&!T.n&&g.now-T.t0>16000&&(T.model||b->type==T_STOP)){ finish(3); return; }        /* nothing could be placed: the mission must not wait for it */
    if(ISMAIN(b)) U.ck=CH.fail>=2||g.now-CH.st>150000; else U.ck=1; if(g.kK&&U.ck){ finish(3); return; }
    el=g.now>T.run?g.now-T.run:0; if(el>=T.lim){ if(SCENE(b->type)){ finish(2); return; } if((b->type==T_COL||b->type==T_CONE||b->type==T_RING||b->type==T_RAMP||b->type==T_THUGS||b->type==T_BOSS||b->type==T_CHASE||b->type==T_ESCAPE||b->type==T_RIVAL||b->type==T_HUNT||b->type==T_TAIL)&&T.st==0&&T.n==0) finish(3); else if(b->type==T_CHASE) finish(1); else finish(2); } }
/* ---- help from a character ------------------------------------------------------------------------------------------------------------ */
static struct{int on;unsigned t0,t1,tick;float v;}F[E_N];
static void eff_end(int e){ int i; if(!F[e].on) return; F[e].on=0; if(e==E_AGIR) w_time(-1); if(e==E_BOS) w_traffic(-1); for(i=0;i<3;i++) if(U.ef[i].t1&&U.ef[i].id==e) U.ef[i].t1=0; }
static void eff_start(int e){
    static const int D[E_N]={20,0,15,0,10,0,60}; int i; F[e].on=1; F[e].t0=g.now; F[e].t1=g.now+SEC(D[e]); F[e].tick=g.now; F[e].v=0;
    switch(e){ case E_TAMIR: if(g.veh){ op(0x224,"ii",g.veh,1000); if(g.kind<=2) op(0xA30,"i",g.veh); } break; case E_CAN: op(0x223,"ii",g.ped,(int)g.maxhp); op(0x35F,"ii",g.ped,100); break; case E_AGIR: w_time(.55f); break; case E_BOS: w_traffic(0); break;
        case E_RADYO: if(g.veh) op(0x41E,"i",1+rnd(10)); break; case E_KALKAN: F[e].v=g.hp+g.ar; break; }
    if(!D[e]){ F[e].on=0; return; } for(i=0;i<3;i++) if(!U.ef[i].t1){ U.ef[i].id=e; U.ef[i].t0=g.now; U.ef[i].t1=F[e].t1; break; } }
static void eff_run(void){
    int e; for(e=0;e<E_N;e++) if(F[e].on){ if(g.now>=F[e].t1||!g.alive||g.scene){ eff_end(e); continue; } if(!g.playing) continue;
        if(e==E_TURBO&&g.drv&&(g.kind==1||g.kind==2)&&!g.air&&g.spd>25&&g.spd<215){ float f=(g.vx*g.hx+g.vy*g.hy); if(f>6) shove(g.hx*5.5f*g.dt,g.hy*5.5f*g.dt,0); if(g.now-F[e].tick>90){ F[e].tick=g.now; } glow(20,g.x-g.hx*2.4f,g.y-g.hy*2.4f,g.z-.2f,.8f,255,120,30); }
        if(e==E_KALKAN){ if(g.hp+g.ar<F[e].v&&g.hp<g.maxhp) op(0x223,"ii",g.ped,(int)g.maxhp); glow(21,g.x,g.y,g.z+1.5f,.5f,80,220,255); } } }
/* ---- fireworks after a passed mission ------------------------------------------------------------------------------------------------ */
static struct{float x,y,z;unsigned t;int c;}fw[4]; static int fwn;
static void fire_start(void){ int i; float a=atan2f(g.hy,g.hx); for(i=0;i<4;i++){ float b=a+(i-1.5f)*.5f; fw[i].x=g.x+cosf(b)*45; fw[i].y=g.y+sinf(b)*45; fw[i].z=g.z+24+rnd(10); fw[i].t=g.now+900+i*850; fw[i].c=rnd(4); } fwn=4; }
static void fire_run(void){
    static const BYTE3 C[4]={{72,214,240},{176,66,232},{255,190,60},{90,255,130}}; int i,j,n=40,live=0; for(i=0;i<fwn;i++){ float k; if(g.now<fw[i].t){ live=1; continue; } k=(g.now-fw[i].t)*.001f; if(k>1.8f) continue; live=1;
        for(j=0;j<12;j++){ float a=j*.5236f,e=(j%3-1)*.6f,r=13*(1-expf(-k*2.4f)),f=1-k/1.8f; glow(n++,fw[i].x+cosf(a)*cosf(e)*r,fw[i].y+sinf(a)*cosf(e)*r,fw[i].z+sinf(e)*r-3.2f*k*k,1.7f*f+.1f,(int)(C[fw[i].c].r*f),(int)(C[fw[i].c].g*f),(int)(C[fw[i].c].b*f)); if(n>84) n=40; } }
    if(!live) fwn=0; }
/* ---- mission begin / end ------------------------------------------------------------------------------------------------------------- */
static unsigned slow_; static void fx_run(int all);
static void quiet_all(void){ int e; for(e=0;e<E_N;e++) eff_end(e); if(T.b){ letgo(0); T.b=0; } np=0; nq=0; U.card=0; U.bn=0; barv=-1; U.st=0; U.rn=0; fx_run(1); if(slow_){ slow_=0; w_time(-1); } CH.gate=-1; CH.res=0; }
static void begin_mission(int m){
    quiet_all(); cm=m; memset(fired,0,sizeof fired); memset(gst,0,sizeof gst); CH.gate=-1; if(opt_main){ w_clock(amb[m][0]); if(amb[m][1]>=0){ w_weather(amb[m][1]); wset=1; } } lastmsg=g.msgn; won=all=cash=0; mt0=g.now; U.on=1; U.sum=0; U.ef[0].t1=U.ef[1].t1=U.ef[2].t1=0; }
static void save_soon(void);
static void end_mission(void){                                  /* a short result card, only when the mission was passed and something was tried */
    const MIS* m=mis+cm; int pass=g.passed&&*m->pass; quiet_all(); if(wset){ w_weather(-1); wset=0; } cm=-1; if(!pass){ U.on=0; cash=0; return; } save_soon();
    if(!g.area&&!m->quiet) fire_start(); if(all<=0){ U.on=0; return; } U.sum=1; U.sum0=0; U.swon=won; U.sall=all; U.scash=cash; U.stitle=m->title; }
static void beat(const BEAT* b){
    const char* L[4]; int i; if(b->grp>=0&&b->grp<40){ if(fired[b->grp]) return; fired[b->grp]=1; }
    L[0]=b->msg; L[1]=b->text; L[2]=b->win; L[3]=b->lose;
    if(b->kind==K_BAR){ barg=b->a; barv=b->b; barc=b->c; barm=0; bardead=0; U.bn=b->text; U.b0=g.now; U.bf=1; return; }
    if(np<12){ pd[np].b=b; pd[np].at=g.now+SEC(b->d); np++; } (void)L; (void)i; }
static void bar_run(void){
    int h,dead; float hp=0; if(barv<0) return; h=svar(barg,barv); if(!h){ if(g.now-U.b0>120000) barv=-1; U.bf=-1; return; } dead=op(barc?0x119:0x118,"i",h);
    if(!dead){ int v=0; op(barc?0x227:0x226,"iI",h,&v); hp=(float)v; if(barc) hp-=250; if(hp<0) hp=0; if(hp>barm) barm=hp; U.bf=barm>0?hp/barm:1; bardead=0; } else { U.bf=barm>0?0.f:-1.f; if(!bardead) bardead=g.now; if(barm>0&&g.now-bardead>2200){  barv=-1; U.bn=0; } else if(g.now-bardead>90000){ barv=-1; U.bn=0; } } }
/* ---- the mission waits at a new step ----------------------------------------------------------------------------------------------------- */
static void gate_close(int k){ int j; for(j=0;j<NGATE;j++) if(gates[j].beat==gates[k].beat) gst[j]=2; gate_open(k); CH.gate=-1; }
static void gate_run(void){                                        /* the steps of a chain one after the other; whatever goes wrong, the mission is let go */
    int k=g.gate,i; const BEAT* b; if(k<0){ if(CH.gate>=0&&T.b&&ISMAIN(T.b)) finish(3); CH.gate=-1; return; }
    if(gst[k]==2||!opt_main||gates[k].mis!=cm){ gate_open(k); return; }
    if(k!=CH.gate){ memset(&CH,0,sizeof CH); CH.gate=k; CH.at=g.now+600; CH.st=g.now; ZK_off(); gst[k]=1; }
    for(i=0;i<np;i++) pd[i].at+=(unsigned)(g.dt*1000); b=mb+gates[k].beat+CH.i; if(T.b==b) return;
    if(CH.res){ if(CH.res==2){ CH.fail++; } else { CH.i++; CH.fail=0; ZK_off(); CH.st=g.now; } i=CH.res; CH.res=0; CH.nov=0; CH.told=0; if(CH.i>=gates[k].n){ gate_close(k); return; } if(i==2&&CH.fail==2) sub("\xDDPUCU","K tu\xFEu art\xFDk bu ad\xFDm\xFD ge\xE7""er.",0); return; }
    if(!g.playing){ if(!g.scene&&g.alive){ CH.bad+=g.dt; if(CH.bad>25) gate_close(k); } CH.at=g.now+500; return; } CH.bad=0; if(T.b) finish(3); CH.res=0; if((int)(g.now-CH.at)<0||nq) return;
    if(!condok(b->cond)){ CH.nov+=g.dt; if(CH.nov>1.5f&&!CH.told){ CH.told=1; sub("\xDDPUCU",b->cond==C_FLY?"\xD6nce havalan.":b->cond==C_FOOT?"\xD6nce ara\xE7tan in.":"\xD6nce bir arac\xFDn direksiyonuna ge\xE7.",0); } if(CH.nov>100||g.kK&&CH.nov>4){ CH.res=3; CH.at=g.now; } return; }
    nq=0; U.st=0; start(b); if(CH.fail) for(i=0;i<nq;i++) if(!q[i].task){ memmove(q+i,q+i+1,(nq-1-i)*sizeof q[0]); nq--; i--; } }
static void subs(void){ if(U.st&&g.now>=U.s1) U.st=0; if(!U.st&&nq&&!g.scene){ U.sw=q[0].w; U.st=q[0].t; U.stask=q[0].task; U.s0=g.now; U.s1=g.now+q[0].ms; memmove(q,q+1,(nq-1)*sizeof q[0]); nq--; } }
#include "oda.c"
#include "tel.c"
#include "sahne.c"
#include "figur.c"
#include "mahalle.c"
#include "sokak.c"
#include "kayit.c"
#include "son.c"
#include "saka.c"
/* ---- every frame ---------------------------------------------------------------------------------------------------------------------- */
static void tick(void){
    const MIS* m; int i; if(g.mission>=0) tel_early();
    if(g.mission!=cm&&!(cm>=0&&g.mission<0&&0)){ if(cm>=0) end_mission(); if(g.mission>=0) begin_mission(g.mission); }
    if(fwn) fire_run(); saka_run(); fig_run(); mah_run(); toast_run(); save_run(); son_run();
    tel_tick(); oda_tick(); if(opt_room) dress_run();
    if(cm<0){ w_still(0); if(U.sum){ if(!U.sum0){ if(g.playing) U.sum0=g.now; } else if(g.now-U.sum0>7500){ U.sum=0; if(opt_room&&roomok()&&cash>0&&!(bits()&B_IPUCU)){ bit(B_IPUCU,1); sub("\xDDPUCU","Puanlar\xFDn Grove Street'te ge\xE7iyor: CJ'in evinin tam kar\xFE\xFDs\xFDndaki ev.",0); } } }
        job_run(); olay_run(); car_run(); if(T.b) run(); else if(U.card>1&&g.now-U.c0>4200) U.card=0; eff_run(); subs(); fx_run(0); U.on=U.sum||T.b||U.card||U.st||nq||R.st||R.near_>=0||MH.near_||ntq||F[E_TURBO].on||F[E_KALKAN].on; return; }
    m=mis+cm; U.on=1;
    if(mt0&&g.playing){ mt0=0; if(opt_main) w_clock(amb[cm][0]); for(i=0;i<m->nb;i++) if(m->b[i].key<0) beat(m->b+i); }
    if(g.msgn!=lastmsg){ lastmsg=g.msgn; if(g.msg>=0){ int first=1; for(i=0;i<m->nb;i++) if(m->b[i].key==g.msg&&!(m->b[i].grp>=0&&fired[m->b[i].grp])){ if(first&&m->b[i].kind!=K_SAY&&m->b[i].kind!=K_BAR){ int j,k=0; for(j=0;j<np;j++) if(pd[j].b->kind==K_SAY) pd[k++]=pd[j]; np=k; first=0; } beat(m->b+i); } } }
    /* waiting extras */
    for(i=0;i<np;i++){ const BEAT* b=pd[i].b; int go=0; if(!g.playing||g.now<pd[i].at) continue;
        if(b->kind==K_SAY){ sub(b->who,b->msg,0); sub(b->who,b->text,0); sub(b->who,b->win,0); go=1; }
        else if(b->kind==K_HELP){ if(!opt_help) go=1; else if(!nq&&!U.st&&condok(b->cond)){ sub(b->who,b->msg,0); sub("YARDIM",efftext[b->a],1); sound(1057); eff_start(b->a); go=1; } }
        else if(!T.b&&U.card<2&&!nq){ int f=fits(b); if(f>0){ start(b); go=1; } else if(f<0) go=1; }
        if(!go&&g.now-pd[i].at>95000) go=1; if(go){ memmove(pd+i,pd+i+1,(np-i-1)*sizeof(PD)); np--; i--; } }
    gate_run(); w_still(CH.gate>=0); if(T.b) run(); fx_run(0); if(slow_&&g.now>slow_){ slow_=0; w_time(-1); } else if(U.card>1&&g.now-U.c0>4200) U.card=0;
    eff_run(); bar_run();
    if(opt_zor){ static float last; float all_=g.hp+g.ar,d=last-all_; if(g.playing&&g.alive&&d>.5f&&d<80&&!F[E_KALKAN].on){ hurt(d*.3f); all_-=d*.3f; } last=g.playing&&g.alive?all_:0; }          /* hits in a mission hurt 30 % more */
    subs(); }
static void hard_reset(void){ int e; saka_forget(); sahne_forget(); oda_forget(); tel_forget(); fig_forget(); mah_forget(); olay_forget(); save_forget(); son_forget(); for(e=0;e<E_N;e++) eff_end(e); T.b=0; memset(&T,0,sizeof T); memset(&CH,0,sizeof CH); CH.gate=-1; slow_=0; cm=-1; np=nq=0; fwn=0; memset(&U,0,sizeof U); barv=-1; if(wset){ w_weather(-1); wset=0; } memset(gst,0,sizeof gst); }
