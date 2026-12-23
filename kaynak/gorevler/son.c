/* the end of a mission: our own MISSION PASSED / MISSION FAILED in place of the game's letters. The game still decides when; only its words are read.
   Written in UTF-8, trc.py makes son.c. No game addresses in here */
static int opt_son=1;
static struct{int k,sum,won,all,pts,cash,resp;unsigned t0,s0;char name[64];}BM; static const char* son_t; static unsigned son_tt;
static int bare(const char* s,char* o,int n,const char** rest){             /* first line without the colour marks; the rest starts after ~n~ */
    int k=0; *rest=0; while(*s&&k<n-1){ if(*s=='~'){ const char* e=strchr(s+1,'~'); if(!e) break; if(s[1]=='n'){ *rest=e+1; break; } s=e+1; continue; } o[k++]=*s++; } while(k>0&&o[k-1]==' ') k--; o[k]=0; return k; }
static int son_kind(const char* b,const char* P,const char* F){ char x[80],y[80]; const char* r; if(!bare(b,x,80,&r)) return 0; if(bare(P,y,80,&r)&&!strcmp(x,y)) return 1; return bare(F,y,80,&r)&&!strcmp(x,y)?2:0; }
#define SONLEN(k) ((k)==1?6800u:5200u)
/* 0: not ours, the game draws; 1: ours; 2: over, the words can go. R: the game's text with the word for respect */
static int son_frame(const char* b,const char* P,const char* F,const char* R_){
    int k=opt_son&&*b?son_kind(b,P,F):0; const char *r,*q; char x[80]; unsigned len; if(!k){ BM.k=0; return 0; }
    if(k!=BM.k){ memset(&BM,0,sizeof BM); BM.k=k; BM.t0=g.now; if(cm>=0) son_t=mis[cm].title; if((cm>=0||g.now-son_tt<5000)&&son_t){ strncpy(BM.name,son_t,63); }
        bare(b,x,80,&r); for(;r;r=q){ char y[80],z[80]; const char* t; bare(r,x,80,&q); if(x[0]=='$'){ BM.cash=atoi(x+1); continue; } bare(R_,y,80,&t); if(t) bare(t,z,80,&t); else z[0]=0; if(*x&&!strcmp(x,z)) BM.resp=1; } }
    len=SONLEN(k); if(BM.s0&&BM.s0-BM.t0+4200>len) len=BM.s0-BM.t0+4200; if(g.now-BM.t0>=len){ BM.k=0; return 2; } return 1; }
static void son_run(void){                                                  /* the result of the extra tasks goes into the same picture */
    if(cm>=0){ son_t=mis[cm].title; son_tt=g.now; } if(BM.k==1&&U.sum==1){ U.sum=2; BM.sum=1; BM.won=U.swon; BM.all=U.sall; BM.pts=U.scash; BM.s0=g.now; } }
static float son_left(void){ unsigned len=SONLEN(BM.k); if(BM.s0&&BM.s0-BM.t0+4200>len) len=BM.s0-BM.t0+4200; return (len-(float)(g.now-BM.t0))*.001f; }
static int son_on(void){ return BM.k&&g.now>=BM.t0&&son_left()>0; }                       /* also over when the game no longer asks */
/* the game's word for a player who died or was caught (w, empty when there is none): 1 = leave it out. MISSION FAILED says it already, both would lie on each other.
   It also waits a moment when a mission has just been lost and our picture is still to come. Outside the missions the word stays */
static struct{int gizle,var;unsigned t0;}OLS;
static int son_soz(const char* w){
    if(!*w){ memset(&OLS,0,sizeof OLS); return 0; } if(!opt_son) return 0; if(!OLS.var){ OLS.var=1; OLS.t0=g.now; } if(BM.k==2) OLS.gizle=1; if(OLS.gizle||BM.k) return 1;
    return (cm>=0||(son_tt&&g.now-son_tt<4000))&&g.now-OLS.t0<2500; }
static void son_forget(void){ memset(&BM,0,sizeof BM); memset(&OLS,0,sizeof OLS); son_t=0; son_tt=0; }
