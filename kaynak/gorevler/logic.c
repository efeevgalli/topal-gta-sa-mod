/* TopalGorev: what happens on top of the story missions. No game addresses in here: the game side (TopalGorev.c) and the
   test world (test.c) both provide the functions declared in "world". Nothing here can fail or block a mission. */
#include <math.h>
#include <string.h>
#include <stdio.h>
#include <stdarg.h>
enum{T_OLAY,NTYPE};                                                          /* the only thing that is played on top of the game: an event in the street */
enum{K_TASK=1};
enum{C_ANY,C_FOOT,C_DRIVE,C_CAR,C_BIKE,C_FLY};
enum{E_TURBO,E_KALKAN,E_N};
typedef struct{short key,grp;unsigned char kind,type,cond,gift;short d;int a,b,c;float x,y,z,h;const char *who,*msg,*text,*win,*lose;int rew;short ref,t;}BEAT;      /* rew: dollars, t: seconds */
/* a story mission: the name of its script, the name the game writes down when it is passed, its title, the points it pays, the story counter it raises
   and the value of that counter afterwards; esik: this very value counts, not just any rise; bol: the part of the story */
typedef struct{const char *name,*pass,*title;short rew;int var;short rank,esik,bol;}MIS;
typedef struct{short mis;int at;unsigned char len,was[5],now[5];}EDIT;       /* Zorluk=2: a number of the mission that is replaced */
#include "gorgen.h"
/* ---- world ------------------------------------------------------------------------------------------------------ */
typedef struct{
    unsigned now; float dt; int mission,passed; int playing,scene,alive; float x,y,z,hx,hy; int ped,veh,kind,drv,jet; /* kind 1 car 2 bike 3 bicycle 4 boat 5 plane 6 helicopter 7 other */
    float spd,vx,vy,vz,fz,uz; int air; float vhp,hp,maxhp,ar; int area,kills,heads,cars,horn,wanted,wep,kK,kJ,ku,kb,kup,kdn,hu,hl,hr,hup,hdn,hk,dig; int pq,pt,pu,pd,pl,pr,pok,pbk,psp,hour,min;}GS;
typedef struct{int h;float x,y,z;}NV;
static GS g;
static int op(int id,const char* f,...);                    /* run one script command: i f s in, I F out; returns its condition */
static void glow(int id,float x,float y,float z,float size,int r,int gr,int b);
static int tload(int model); static void tfree(int model);  /* 1 when the model is in memory */
static int nearveh(NV* o,int max); static void shove(float x,float y,float z); static int svar(int global,int i); static float svarf(int global,int i);
static void w_grav(float k); static void w_weather(int w);              /* less than 0: give back */
static void w_still(int on); static void w_clock(int hour); static void w_weather(int w);              /* w<0: give back */
static int rnd(int n);
static void hurt(float extra);                                             /* takes more from the player, never the last bit */
static int opt_zor=0; static float opt_hard=1;
/* ---- what the screen shows --------------------------------------------------------------------------------------- */
static struct{
    int on;
    const char *sw,*st; unsigned s0,s1; int stask;             /* subtitle */
    int card; const char *cw,*ct; float cp,cm; int cunit; unsigned c0; float left; int crew; const char* cres; int ck; char note[80];   /* card 1 running 2 won 3 lost 4 dropped; ck: may be skipped; note: own words under the bar */
    struct{int id;unsigned t0,t1;}ef[3];
    int sum,spts;  unsigned sum0;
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
static int cm=-1,sayac;                                                     /* the mission that runs, its story counter when it began */
static struct{const BEAT* b; unsigned t0,run,lim,bad,nocond; int st,n,base,obj,blip,model,model2,gun,h[3],drv[3],pas[3],bl[3],nh,dead; float ox,oy,oz,oh,v,best,ang,fx,fy; unsigned s1,s2; int cand[6]; float candhp[6]; int done[8],nd; int airb,counted; }T;
static void unblip(int* b){ if(*b){ op(0x164,"i",*b); *b=0; } }
static void unobj(void){ if(T.obj){ op(0x108,"i",T.obj); T.obj=0; } unblip(&T.blip); }
static void zend(int res); static void scene(void); static const char* scene_start(const BEAT* b,float* s); static void sahne_forget(void); static void anim_off(const char* n);
static void letgo(int won){ if(T.b) zend(won?1:2); unobj(); }
static void finish(int res){                                   /* 1 won 2 lost 3 dropped */
    const BEAT* b=T.b; if(!b) return; letgo(res==1); U.card=res+1; U.c0=g.now; U.left=-1; U.cres="";
    if(res==1){ op(0x109,"ii",0,b->rew); sound(1058); U.cp=U.cm; U.cres=b->win; } else if(res==2){ sound(1139); U.cres=b->lose; }
    if(U.cres&&*U.cres) sub("",U.cres,0); T.b=0; }
static void show(float p,float m,int unit){ U.cp=p>m?m:p; U.cm=m; U.cunit=unit; }      /* unit 0 count 1 seconds 2 km/h 3 metres 4 none 5 damage left 10 own words */
/* a spot on the road ahead */
static int node(float x,float y,float z,float* ox,float* oy,float* oz,float* oh){ *ox=*oy=*oz=*oh=0; op(0x3D3,"fffFFFF",x,y,z,ox,oy,oz,oh); return (*ox||*oy)&&fabsf(*ox-x)<60&&fabsf(*oy-y)<60; }
static void aim(float* dx,float* dy){
    float l; *dx=g.hx; *dy=g.hy;
    l=sqrtf(*dx**dx+*dy**dy); if(l<.05f){ *dx=g.hx; *dy=g.hy; l=1; } *dx/=l; *dy/=l; }
static int ahead(float D,float* x,float* y,float* z,float* h){
    static const float A[7]={0,.3f,-.3f,.6f,-.6f,1,-1}; float dx,dy; int k; aim(&dx,&dy);
    for(k=0;k<7;k++){ float c=cosf(A[k]),s=sinf(A[k]),ex=dx*c-dy*s,ey=dx*s+dy*c,r;
        if(!node(g.x+ex*D,g.y+ey*D,g.z,x,y,z,h)) continue; r=d2(*x,*y);
        if(r>D*.5f&&r<D*1.9f&&fabsf(*z-g.z)<35&&(*x-g.x)*dx+(*y-g.y)*dy>.25f*r) return 1; }
    return 0; }
/* a dot on the map says what it is: the marks add-on draws a picture for each, the plain game a colour. The last two colours are only for extras. */
enum{B_YER,B_ESYA,B_DUSMAN,B_HEDEF,B_DOST};
static void renk(int bl,int what){ int ek=T.b!=0,c; if(!bl) return; if(what==B_DOST) c=2; else if(ek) c=what==B_DUSMAN?(int)0xB04BFFFE:(int)0xB04BFFFF; else if(what==B_DUSMAN) c=0; else c=what==B_ESYA?1:8; op(0x165,"ii",bl,c); }
static void blipat(float x,float y,float z){ op(0x18A,"fffI",x,y,z,&T.blip); if(T.blip){ renk(T.blip,B_YER); op(0x168,"ii",T.blip,3); } }
static float turn(float h,float dx,float dy){ float r=h*.0174533f; if(-sinf(r)*dx+cosf(r)*dy<0) h+=180; return h>=360?h-360:h; }
/* ---- starting a challenge --------------------------------------------------------------------------------------------- */
static int condok(int c){
    switch(c){ case C_FOOT: return g.kind==0&&!g.jet; case C_DRIVE: return g.drv&&g.kind>=1&&g.kind<=3; case C_CAR: return g.drv&&g.kind==1; case C_BIKE: return g.drv&&(g.kind==2||g.kind==3);
        case C_FLY: return g.jet||(g.drv&&(g.kind==5||g.kind==6)); } return 1; }
static void start(const BEAT* b){
    float s=60; const char* line; memset(&T,0,sizeof T); T.b=b; T.t0=g.now; T.run=g.now+3200; U.card=1; U.cw=b->who; U.ct=b->text; U.c0=g.now; U.crew=b->rew; U.cp=0; U.cm=1; U.cunit=4; U.left=-1; U.ck=0;
    line=scene_start(b,&s); sub(b->who,line,0); sub("SOKAK OLAYI",b->text,1); sound(1150); T.lim=SEC(s*(opt_hard<1?1:opt_hard)); }
/* ---- running it ----------------------------------------------------------------------------------------------------------- */
/* ---- steps that belong to the mission itself ------------------------------------------------------------------------------ */
static void run(void){
    unsigned el,d=(unsigned)(g.dt*1000); if(!g.playing){ T.bad+=d; T.t0+=d; T.run+=d; if(T.bad>2600) finish(3); return; } T.bad=0;
    if(!condok(T.b->cond)){ T.nocond+=d; if(T.nocond>8000){ finish(3); return; } } else T.nocond=0;
    el=g.now>T.run?g.now-T.run:0; U.left=T.lim>el&&el>=200?(T.lim-el)*.001f:-1; if(!T.nocond) scene();
    if(!T.b) return; U.ck=1; if(g.kK){ finish(3); return; } el=g.now>T.run?g.now-T.run:0; if(el>=T.lim) finish(2); }
/* ---- turbo and shield from the courier ------------------------------------------------------------------------------------------------- */
static struct{int on;unsigned t0,t1,tick;float v;}F[E_N];
static void eff_end(int e){ int i; if(!F[e].on) return; F[e].on=0; for(i=0;i<3;i++) if(U.ef[i].t1&&U.ef[i].id==e) U.ef[i].t1=0; }
static void eff_start(int e){
    static const int D[E_N]={20,15}; int i; F[e].on=1; F[e].t0=g.now; F[e].t1=g.now+SEC(D[e]); F[e].tick=g.now; F[e].v=e==E_KALKAN?g.hp+g.ar:0;
    for(i=0;i<3;i++) if(!U.ef[i].t1){ U.ef[i].id=e; U.ef[i].t0=g.now; U.ef[i].t1=F[e].t1; break; } }
static void eff_run(void){
    int e; for(e=0;e<E_N;e++) if(F[e].on){ if(g.now>=F[e].t1||!g.alive||g.scene){ eff_end(e); continue; } if(!g.playing) continue;
        if(e==E_TURBO&&g.drv&&(g.kind==1||g.kind==2)&&!g.air&&g.spd>25&&g.spd<215){ float f=(g.vx*g.hx+g.vy*g.hy); if(f>6) shove(g.hx*5.5f*g.dt,g.hy*5.5f*g.dt,0); if(g.now-F[e].tick>90){ F[e].tick=g.now; } glow(20,g.x-g.hx*2.4f,g.y-g.hy*2.4f,g.z-.2f,.8f,255,120,30); }
        if(e==E_KALKAN){ if(g.hp+g.ar<F[e].v&&g.hp<g.maxhp) op(0x223,"ii",g.ped,(int)g.maxhp); glow(21,g.x,g.y,g.z+1.5f,.5f,80,220,255); } } }
/* ---- fireworks over Grove Street (mahalle.src.c lights them) ------------------------------------------------------------------------------ */
static struct{float x,y,z;unsigned t;int c;}fw[4]; static int fwn;
static void fire_run(void){
    static const unsigned char C[4][3]={{72,214,240},{176,66,232},{255,190,60},{90,255,130}}; int i,j,n=40,live=0; for(i=0;i<fwn;i++){ float k; if(g.now<fw[i].t){ live=1; continue; } k=(g.now-fw[i].t)*.001f; if(k>1.8f) continue; live=1;
        for(j=0;j<12;j++){ float a=j*.5236f,e=(j%3-1)*.6f,r=13*(1-expf(-k*2.4f)),f=1-k/1.8f; glow(n++,fw[i].x+cosf(a)*cosf(e)*r,fw[i].y+sinf(a)*cosf(e)*r,fw[i].z+sinf(e)*r-3.2f*k*k,1.7f*f+.1f,(int)(C[fw[i].c][0]*f),(int)(C[fw[i].c][1]*f),(int)(C[fw[i].c][2]*f)); if(n>84) n=40; } }
    if(!live) fwn=0; }
static void fx_run(int all); static void save_soon(void);
/* ---- the story pays: every mission raises a counter of the game by one when it is passed, so it pays once and only once --------------------- */
static void quiet_all(void){ int e; for(e=0;e<E_N;e++) eff_end(e); if(T.b){ letgo(0); T.b=0; } nq=0; U.card=0; U.st=0; fx_run(1); }
static void begin_mission(int m){ quiet_all(); cm=m; sayac=mis[m].var?svar(1,mis[m].var):0; U.on=1; U.sum=0; }
static int gecti(int m,int n){ return mis[m].esik?sayac<mis[m].esik&&n>=mis[m].esik:n>sayac; }
static void end_mission(void){
    int m=cm,k,pass=g.passed; quiet_all(); cm=-1; U.on=0;
    for(k=m;k<NMIS;k++) if(mis[k].var&&!strcmp(mis[k].name,mis[m].name)&&gecti(k,svar(1,mis[k].var))){ pass=1; if(mis[k].rew<=0) continue; pts_add(mis[k].rew); U.sum=1; U.sum0=0; U.spts=mis[k].rew; break; }
    if(pass) save_soon(); }
static int bitti(int m){ return mis[m].var&&svar(1,mis[m].var)>=mis[m].rank; }                                  /* is this mission behind the player? */
static void bolum(int b,int* n,int* all,int* p){ int m; *n=*all=*p=0; for(m=0;m<NMIS;m++) if(mis[m].bol==b&&mis[m].rew>0){ ++*all; *p+=mis[m].rew; *n+=bitti(m); } }      /* a part of the story: missions passed, all of them, all their points */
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
/* a game from before the story paid: once it gets the points of the missions it has passed, less what is there and what was bought for good */
static int harcanan(void){ int i,s=0; for(i=0;i<NIT;i++) if(i!=I_JET&&i!=I_ARAC&&IT[i].b&&(bits()&IT[i].b)) s+=IT[i].p; for(i=0;i<canlv();i++) s+=60+30*i; for(i=1;i<=NKI;i++) if(kown(i)) s+=KI[i].p; for(i=1;i<4;i++) if(lown(i)) s+=LOOKP[i]; return s; }
static void telafi(void){
    int m,s=0; if(!g.playing||onmis()||(bits()&B_HIKAYE)) return; for(m=0;m<NMIS;m++) if(bitti(m)) s+=mis[m].rew; s-=pts()+harcanan(); bit(B_HIKAYE,1); if(s>0) pts_add(s); }
static void tick(void){
    if(g.mission>=0) tel_early(); if(g.mission!=cm){ if(cm>=0) end_mission(); if(g.mission>=0) begin_mission(g.mission); }
    if(fwn) fire_run(); saka_run(); fig_run(); mah_run(); toast_run(); save_run(); son_run(); tel_tick(); oda_tick(); if(opt_room) dress_run();
    if(cm<0){ telafi(); if(U.sum){ if(!U.sum0){ if(g.playing) U.sum0=g.now; } else if(g.now-U.sum0>7500){ U.sum=0; if(opt_room&&roomok()&&!(bits()&B_IPUCU)){ bit(B_IPUCU,1); sub("\xDDPUCU","Puanlar\xFDn Grove Street'te ge\xE7iyor: CJ'in evinin tam kar\xFE\xFDs\xFDndaki ev.",0); } } } olay_run(); car_run(); }
    if(T.b) run(); else if(U.card>1&&g.now-U.c0>4200) U.card=0; eff_run(); fx_run(0);
    if(cm>=0&&opt_zor){ static float last; float all_=g.hp+g.ar,d=last-all_; if(g.playing&&g.alive&&d>.5f&&d<80&&!F[E_KALKAN].on){ hurt(d*.3f); all_-=d*.3f; } last=g.playing&&g.alive?all_:0; }          /* Zorluk=2: hits in a mission hurt 30 % more */
    subs(); U.on=cm>=0||U.sum||T.b||U.card||U.st||nq||R.st||R.near_>=0||MH.near_||ntq||F[E_TURBO].on||F[E_KALKAN].on; }
static void hard_reset(void){ int e; saka_forget(); sahne_forget(); oda_forget(); tel_forget(); fig_forget(); mah_forget(); olay_forget(); save_forget(); son_forget(); for(e=0;e<E_N;e++) eff_end(e); memset(&T,0,sizeof T); cm=-1; nq=0; fwn=0; memset(&U,0,sizeof U); }
