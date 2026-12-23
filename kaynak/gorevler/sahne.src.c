/* people, cars and things of an event in the street, and how everything is given back. Written in UTF-8, trc.py makes sahne.c. Included by logic.c after tel.c: no game addresses in here */
static void mark(int id,float x,float y,float z,float r);                  /* the game's own column of light on the ground, for this frame */
#define NZP 10
#define NZO 8
#define PI_ 3.14159265f
typedef struct{int h,bl,st,k,f;float x,y,z,ax,ay,az,bx,by,bz;unsigned t;}ZP;
static struct{ int ns,n,no,nc,nm; unsigned ts,t1,t2,t3; float sx[20],sy[20],v; ZP p[NZP],o[NZO],c[4]; int cd[4],cp[4],mod[7]; const char* an; int k,err,pos,len,sel; }Z;
static struct{int h;unsigned t;}FX_[4];
static void fx(const char* n,float x,float y,float z){ int i; for(i=0;i<4&&FX_[i].h;i++); if(i==4) return; op(0x64B,"sfffiI",n,x,y,z,1,&FX_[i].h); if(FX_[i].h){ op(0x64C,"i",FX_[i].h); FX_[i].t=g.now; } }
static void fx_run(int all){ int i; for(i=0;i<4;i++) if(FX_[i].h&&(all||g.now-FX_[i].t>2600)){ op(0x650,"i",FX_[i].h); FX_[i].h=0; } }
static void sahne_forget(void){ memset(&Z,0,sizeof Z); memset(FX_,0,sizeof FX_); }
static float hyp(float x,float y){ return sqrtf(x*x+y*y); }
static int sees(float x,float y,float z,float X,float Y,float Z_){ return op(0x6BD,"ffffffiiiii",x,y,z,X,Y,Z_,1,0,0,0,0); }
static int need(int m){ int i; if(m<=0) return 1; for(i=0;i<Z.nm&&Z.mod[i]!=m;i++); if(i==Z.nm){ if(Z.nm>=7) return 0; Z.mod[Z.nm++]=m; } return tload(m); }
static int wmod(int w){ static const short W[][2]={{4,335},{8,339},{9,341},{16,342},{18,344},{2,333},{3,334},{5,336},{6,337},{7,338},{22,346},{23,347},{24,348},{25,349},{28,352},{29,353},{30,355},{31,356},{32,372}}; int i; for(i=0;i<(int)(sizeof W/sizeof*W);i++) if(W[i][0]==w) return W[i][1]; return 0; }
static int gone(ZP* p){ return !p->h||op(0x118,"i",p->h); }
static int zpos(ZP* p){ if(gone(p)) return 0; op(0xA0,"iFFF",p->h,&p->x,&p->y,&p->z); return 1; }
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
static void cpos(int i){ op(0xAA,"iFFF",Z.c[i].h,&Z.c[i].x,&Z.c[i].y,&Z.c[i].z); }
static void zend(int res){                                                  /* gives everything back */
    int i;  for(i=0;i<Z.n;i++){ ZP* p=Z.p+i; unblip(&p->bl); if(!p->h) continue; if(!op(0x118,"i",p->h)&&!op(0xDF,"i",p->h)){ op(0x687,"i",p->h); if(p->st==77&&res!=1) op(0x5DD,"iifi",p->h,g.ped,90.,20000); else op(0x5DE,"i",p->h); } op(0x1C2,"i",p->h); p->h=0; }
    for(i=0;i<Z.nc;i++){ unblip(&Z.c[i].bl); if(Z.cp[i]){ if(!op(0x118,"i",Z.cp[i])) op(0x687,"i",Z.cp[i]); op(0x1C2,"i",Z.cp[i]); } if(Z.cd[i]){ if(!op(0x118,"i",Z.cd[i])) op(0x687,"i",Z.cd[i]); op(0x1C2,"i",Z.cd[i]); } if(Z.c[i].h){ if(!op(0x119,"i",Z.c[i].h)){ op(0xAF,"ii",Z.c[i].h,1); op(0xAD,"if",Z.c[i].h,14.); } op(0x1C3,"i",Z.c[i].h); } }
    for(i=0;i<Z.no;i++) odel(Z.o+i); if(Z.an){ const char* a_=Z.an; Z.an=0; if(strcmp(a_,"DANCING")) op(0x4EF,"s",a_); else anim_off(a_); } for(i=0;i<Z.nm;i++) tfree(Z.mod[i]); memset(&Z,0,sizeof Z); }
static int late(int ms){ if(g.now-Z.ts>(unsigned)ms){ finish(3); return 1; } return 0; }
static int spawnfoe(int model,int wep,float cx,float cy,float cz,int who){ float x,y,z; ZP* p; if(!need(model)||(wep&&!need(wmod(wep)))) return 0; if(!spots(cx,cy,cz,rnd(628)*.01f,30,44,&x,&y,&z)) return 0; if(Z.ns>14) Z.ns=1; p=zped(20,model,x,y,z+.1f,0); if(!p) return 0; zfoe(p,wep,who); return 1; }
static void reap(void){ int i; for(i=0;i<Z.n;i++) if(gone(Z.p+i)&&!Z.p[i].k){ unblip(&Z.p[i].bl); op(0x1C2,"i",Z.p[i].h); Z.k++; memmove(Z.p+i,Z.p+i+1,(Z.n-1-i)*sizeof(ZP)); Z.n--; i--; } }
/* ---- start and every frame --------------------------------------------------------------------------------------------------------------------------------------------------------------- */
static const char* scene_start(const BEAT* b,float* s){ memset(&Z,0,sizeof Z); Z.ts=g.now; T.base=0; *s=b->t?(float)b->t:90; show(0,1,4); return b->msg; }
static void olay(void);                                                     /* sokak.src.c */
static void scene(void){ olay(); }
