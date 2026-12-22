/* fifty hidden figures all over the map, their shelf in the fan house, and the small notices at the top of the screen. Written in UTF-8, trc.py makes figur.c.
   Included by logic.c after sahne.c: no game addresses in here */
/* ---- notices: one after the other ------------------------------------------------------------------------------------------ */
enum{TK_FIG,TK_YER,TK_KAYIT,TK_ODUL};                                       /* v: all figures or the sign of a save, m: figures of the row */
#define GOLDC 0xFFFFC24Bu
#define VIOLC 0xFFB042E8u
#define CYANC 0xFF48D6F0u
typedef struct{int k,v,m;const char* h;char t[48],s[96];unsigned c1,c2;}TOAST; static TOAST TQ[6]; static int ntq; static unsigned tq0;
static void toast(int k,const char* h,const char* t,const char* s,int v,int m,unsigned c1,unsigned c2){ TOAST* q; if(ntq>=6) return; q=TQ+ntq++; if(ntq==1) tq0=0; q->k=k; q->v=v; q->m=m; q->h=h; q->c1=c1; q->c2=c2; strncpy(q->t,t,47); q->t[47]=0; strncpy(q->s,s,95); q->s[95]=0; }
static unsigned toastlen(const TOAST* q){ return q->k==TK_KAYIT?2600:q->k==TK_ODUL?6500:5000; }
static int son_on(void);
static void toast_run(void){ if(!ntq) return; if(!tq0&&son_on()) return; if(!tq0){ if(!g.scene) tq0=g.now; return; } if(g.scene&&TQ->k!=TK_KAYIT){ tq0+=(unsigned)(g.dt*1000); return; } if(g.now-tq0>toastlen(TQ)){ ntq--; memmove(TQ,TQ+1,ntq*sizeof(TOAST)); tq0=0; } }
/* ---- the figures ------------------------------------------------------------------------------------------------------------- */
#define NFIG 50
static const struct{float x,y,z;int h;const char* c;}FG[NFIG]={
#include "figyer.c"
};
static const char* const SERN[5]={"Grove kap\xfc\xfeonlu","Adana 01","Sultan pilotu","Maskeli Efsane","Gece tak\xfdm\xfd"}; static const char* const SERY[5]={"Los Santos","K\xfdrlar","San Fierro","\xc7\xf6l","Las Venturas"}; static const char SERO[5]={0,1,1,2,2};      /* cities the story must have opened */
static const unsigned SERC[5]={0xFF58D070u,0xFFFF8A2Au,0xFF3CC8FFu,0xFFFFC24Bu,0xFFB45AF0u};
#define M_FIG 18815
static int opt_fig=1;
static struct{int h[4],id[4],req; unsigned t; int hint,blip; unsigned b0; float bx,by,bz; int bc,chim[4],sh[NFIG],shreq; unsigned lt; int first;}FI;
static int fgot(int i){ return sget(SF1+i/25)>>(i%25)&1; }
static int fcount(int s){ int i,n=0; for(i=s<0?0:s*10;i<(s<0?NFIG:s*10+10);i++) n+=fgot(i); return n; }
static int fig_on(void){ return opt_fig&&modelok(M_FIG); }
static void fig_forget(void){ memset(&FI,0,sizeof FI); ntq=0; tq0=0; }
static void fig_unreq(void){ if(FI.req){ tfree(FI.req); FI.req=0; } }
static void fig_del(int k){ if(FI.h[k]){ op(0x108,"i",FI.h[k]); FI.h[k]=0; } }
static void fig_take(int k){
    int i=FI.id[k],s=i/10,n; char t[96]; fig_del(k); if(fgot(i)) return; sset(SF1+i/25,sget(SF1+i/25)|1<<(i%25)); FI.b0=g.now; FI.bx=FG[i].x; FI.by=FG[i].y; FI.bz=FG[i].z; FI.bc=s; pts_add(5); n=fcount(-1); sound(1058); if(FI.hint==i+1){ FI.hint=0; unblip(&FI.blip); }
    sprintf(t,"%s serisi  %d / 10",SERY[s],fcount(s)); toast(TK_FIG,"G\xddZL\xdd F\xddG\xdcR",SERN[s],t,n,fcount(s),SERC[s],SERC[s]);
    if(n==1) sub("\xddPUCU","Hayran odas\xfdndaki rafta yerini ald\xfd. Haritada toplam 50 tane var.",0);
    if(fcount(s)==10){ pts_add(50); sprintf(t,"%s serisi rafta tamamland\xfd. +50 puan",SERY[s]); toast(TK_ODUL,"SER\xdd TAMAM",SERN[s],t,0,0,SERC[s],GOLDC); }
    if(n==NFIG){ pts_add(300); toast(TK_ODUL,"KOLEKS\xddYON TAMAM","Alt\xfdn Sultan senin!","Telefonda Sultan sayfas\xfdnda seni bekliyor. +300 puan",0,0,GOLDC,VIOLC); sub("Kurye Necati","Elli fig\xfcr\xfcn hepsi mi? Boyay\xfd ellerimle parlatt\xfdm, Alt\xfdn Sultan haz\xfdr.",0); } }
static void fig_near(void){                                                 /* which places are close enough to put a figure there */
    int i,k,c[4],n=0; float r; for(i=0;i<NFIG&&n<4;i++) if(!fgot(i)&&(r=d2(FG[i].x,FG[i].y))<90&&fabsf(g.z-FG[i].z)<70) c[n++]=i;
    for(k=0;k<4;k++) if(FI.h[k]){ for(i=0;i<n&&c[i]!=FI.id[k];i++); if(i<n) c[i]=-1; else if(fgot(FI.id[k])||d2(FG[FI.id[k]].x,FG[FI.id[k]].y)>105||fabsf(g.z-FG[FI.id[k]].z)>80) fig_del(k); }
    for(i=0;i<n;i++) if(c[i]>=0){ int m=M_FIG+c[i]/10; for(k=0;k<4&&FI.h[k];k++); if(k==4) return; if(FI.req&&FI.req!=m) fig_unreq(); FI.req=m; if(!tload(m)) return; op(0x29B,"ifffI",m,FG[c[i]].x,FG[c[i]].y,FG[c[i]].z,&FI.h[k]); fig_unreq(); if(!FI.h[k]) return; op(0x382,"ii",FI.h[k],0); op(0x177,"if",FI.h[k],(float)FG[c[i]].h); FI.id[k]=c[i]; FI.chim[k]=0; return; }
    fig_unreq(); }
static void fig_run(void){
    int i,k; float r; if(!fig_on()) return;
    if(FI.b0){ float q=(g.now-FI.b0)*.001f; if(q>1.3f) FI.b0=0; else for(i=0;i<4;i++){ float a=i*1.5708f+q*7,f=1-q/1.3f; unsigned c=SERC[FI.bc]; glow(92+i,FI.bx+cosf(a)*(.25f+q*.8f),FI.by+sinf(a)*(.25f+q*.8f),FI.bz+.2f+q*1.7f,.18f+.35f*f,(int)((c>>16&255)*f),(int)((c>>8&255)*f),(int)((c&255)*f)); } }
    if(g.area){ for(k=0;k<4;k++) fig_del(k); fig_unreq(); if(FI.blip) unblip(&FI.blip); return; }
    if(g.now-FI.t>(FI.req?60u:400u)){ FI.t=g.now; fig_near();
        if(FI.hint){ int h=FI.hint-1; if(fgot(h)){ FI.hint=0; unblip(&FI.blip); } else if(busy()||T.b) unblip(&FI.blip); else if(!FI.blip){ op(0x18A,"fffI",FG[h].x,FG[h].y,FG[h].z,&FI.blip); if(FI.blip){ op(0x165,"ii",FI.blip,(int)0xB04BFFFF); op(0x168,"ii",FI.blip,3); } } } }
    for(k=0;k<4;k++) if(FI.h[k]){ i=FI.id[k]; r=d2(FG[i].x,FG[i].y); if(r>48) continue; op(0x177,"if",FI.h[k],fmodf(FG[i].h+720+28*sinf(g.now*.0016f),360));
        if(!g.scene){ unsigned c=SERC[i/10]; float f=.55f+.25f*sinf(g.now*.004f+i),q=r>30?(48-r)/18:1; f*=q; glow(88+k,FG[i].x,FG[i].y,FG[i].z+.22f,.50f,(int)((c>>16&255)*f),(int)((c>>8&255)*f),(int)((c&255)*f)); }
        if(r<22&&!FI.chim[k]&&g.playing&&fabsf(g.z-FG[i].z)<9){ FI.chim[k]=1; sound(1138); if(!FI.first&&!fcount(-1)&&!busy()&&!nq&&!U.st){ FI.first=1; sub("\xddPUCU","Yak\xfdnda bir \xfe""ey parl\xfdyor. I\xfe\xfd\xf0\xfd takip et, gizli bir fig\xfcr var.",0); } }
        if(r<1.35f&&!g.kind&&!g.jet&&g.alive&&g.playing&&fabsf(g.z-1-FG[i].z)<1.7f) fig_take(k); } }
static int fig_hinted(void){ return FI.hint!=0; }
/* the clue from Necati: a mark on the map and a sentence */
static const char* fig_clue(int* pay){                                      /* what the phone says; *pay: the points are due */
    int i,b=-1,left=0; float r,best=1e9f; *pay=0; if(!fig_on()) return "Fig\xfcrler bu kurulumda yok."; if(fcount(-1)==NFIG) return "Hepsini buldun, saklanacak fig\xfcr kalmad\xfd!"; if(busy()||T.b) return "G\xf6rev s\xfdras\xfdnda fig\xfcr aranmaz.";
    if(FI.hint){ sub("Kurye Necati",FG[FI.hint-1].c,0); return "\xdd\xfe""aret haritada duruyor."; }
    for(i=0;i<NFIG;i++) if(!fgot(i)){ left++; if(istat(181)<SERO[i/10]) continue; r=d2(FG[i].x,FG[i].y); if(r<best){ best=r; b=i; } } if(b<0) return "Kalanlar daha a\xe7\xfdlmayan b\xf6lgelerde."; *pay=1; FI.hint=b+1; FI.t=0; sub("Kurye Necati",FG[b].c,0); return "Mor y\xfdld\xfdz haritada."; }
/* ---- the shelf in the room ---------------------------------------------------------------------------------------------------- */
static const float RAFZ[5]={3.02f,2.46f,1.90f,1.34f,.78f};
#define RAFX (-6.83f)
#define RAFY(c) (-4.86f+(c)*.472f)
static void shelf_run(void){                                                /* a few in every frame, so the room does not stop */
    int i,n=0; if(!fig_on()) return; for(i=0;i<NFIG&&n<3;i++) if(!FI.sh[i]&&fgot(i)){ int m=M_FIG+i/10; if(FI.shreq&&FI.shreq!=m) tfree(FI.shreq); FI.shreq=m; if(!tload(m)) return; op(0x29B,"ifffI",m,RX+RAFX,RY+RAFY(i%10),RZ+RAFZ[i/10],&FI.sh[i]); if(!FI.sh[i]) return; op(0x566,"ii",FI.sh[i],RAREA); op(0x382,"ii",FI.sh[i],0); op(0x177,"if",FI.sh[i],270.f+(i*37%17)-8); n++; } if(!n&&FI.shreq){ tfree(FI.shreq); FI.shreq=0; }
    if(fcount(-1)==NFIG) for(i=0;i<8;i++){ float k=fmodf(g.now*.0003f+i*.125f,1); glow(88+i,RX-6.55f,RY-4.95f+k*4.45f,RZ+3.62f,.30f,255,190+(i&1)*30,70); } }
static void shelf_clear(void){ int i; for(i=0;i<NFIG;i++) if(FI.sh[i]){ op(0x108,"i",FI.sh[i]); FI.sh[i]=0; } if(FI.shreq){ tfree(FI.shreq); FI.shreq=0; } }
static void shelf_cam(void){ op(0x15F,"ffffff",RX-3.32f,RY-2.735f,RZ+1.80f,0.,0.,0.); op(0x160,"fffi",RX-6.83f,RY-2.735f,RZ+1.74f,2); }
static void shelf_view(int on){ int i; for(i=1;i<3;i++) if(R.ped[i]) op(0x337,"ii",R.ped[i],!on); }                    /* the dancers stand in the picture */
