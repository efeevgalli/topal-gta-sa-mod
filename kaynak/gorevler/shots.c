/* draws the panels into a picture with the same code the game uses; background = a screenshot */
#include <stdlib.h>
#include "logic.c"
#include "draw.c"
static unsigned char *atl,*atl0,*atl1,*scr; static int AW=1024,AH=512; static void usetex(int k){ if(!atl0) atl0=atl; if(k&&!atl1){ FILE* f=fopen("tel.raw","rb"); atl1=malloc(1024*1024*4); fread(atl1,1,1024*1024*4,f); fclose(f); } atl=k?atl1:atl0; AH=k?1024:512; }
static int is_sul(int v){ return v==77; } static void paint_sul(int v,int l){} static void photo(void){} static int photo_state(void){ return 0; } static void hand_(int a,int b,float c){} static void hand_forget(void){} static float fstat_(int id){ return id==3?18432.f:id==4?96310.f:22000.f; } static int istat(int id){ return id==147?41:id==181?1:sget(id); }
static void quad(float x0,float y0,float x1,float y1,float u0,float v0,float u1,float v1,unsigned a,unsigned b){
    int X,Y; for(Y=(int)ceilf(y0-.5f);Y+.5f<y1;Y++) for(X=(int)ceilf(x0-.5f);X+.5f<x1;X++){ float tx=(X+.5f-x0)/(x1-x0),ty=(Y+.5f-y0)/(y1-y0),u=(u0+(u1-u0)*tx)*AW-.5f,v=(v0+(v1-v0)*ty)*AH-.5f,c[4]={0},fu=u-floorf(u),fv=v-floorf(v),aa; int i,j,k; unsigned char*d; unsigned col=mx(a,b,tx);
        if(X<0||Y<0||X>=SW_||Y>=SH_) continue; for(j=0;j<2;j++) for(i=0;i<2;i++){ int px=(int)floorf(u)+i,py=(int)floorf(v)+j; unsigned char* q; if(px<0)px=0; if(py<0)py=0; if(px>=AW)px=AW-1; if(py>=AH)py=AH-1; q=atl+4*(py*AW+px); for(k=0;k<4;k++) c[k]+=q[k]*(i?fu:1-fu)*(j?fv:1-fv); }
        d=scr+3*(Y*SW_+X); aa=c[3]/255*(col>>24)/255; d[0]=(unsigned char)(d[0]*(1-aa)+c[0]*((col>>16)&255)/255*aa+.5f); d[1]=(unsigned char)(d[1]*(1-aa)+c[1]*((col>>8)&255)/255*aa+.5f); d[2]=(unsigned char)(d[2]*(1-aa)+c[2]*(col&255)/255*aa+.5f); } }
#include "sakasahte.h"
static int op(int id,const char* f,...){ return 0; } static void glow(int id,float x,float y,float z,float s,int r,int gr,int b){} static int tload(int m){ return 1; } static void tfree(int m){} static int nearveh(NV* o,int m){ return 0; } static void shove(float x,float y,float z){} static int story_=0; static int svar(int a,int b){ return story_; }
static void hurt(float e){} static void w_grav(float k){} static void w_time(float k){} static void w_traffic(float k){} static int rnd(int n){ return rand()%n; } static void w_still(int on){ (void)on; } static void w_clock(int h){} static void w_weather(int w){} static void gate_open(int k){}
static const BEAT* step(const char* n,int type){ int i; for(i=0;i<NGATE;i++) if(gates[i].mis==(cm=0,0)||1) if(!strcmp(mis[gates[i].mis].name,n)&&mb[gates[i].beat].type==type){ cm=gates[i].mis; return mb+gates[i].beat; } return mb; }
static void stage(const char* n,int type,float p,float m,int unit,float left,int line){ const BEAT* b=step(n,type); start(b); nq=0; U.c0=g.now-2500; U.cp=p; U.cm=m; U.cunit=unit; U.left=left; U.sw=line?b->who:"G\xD6REV"; U.st=line?b->msg:b->text; U.stask=!line; U.s0=g.now-1500; U.s1=g.now+3000; }
static const BEAT* find(int mi,int type){ int i; for(i=0;i<mis[mi].nb;i++) if(mis[mi].b[i].kind==K_TASK&&mis[mi].b[i].type==type) return mis[mi].b+i; return 0; }
static int midx(const char* n){ int i; for(i=0;i<NMIS;i++) if(!strcmp(mis[i].name,n)) return i; return 0; }
int main(int c,char** v){ /* shots w h in.raw out.raw scene */
    FILE* f; const BEAT* b; int s=atoi(v[5]); SW_=atoi(v[1]); SH_=atoi(v[2]); atl=malloc(AW*AH*4); scr=malloc(SW_*SH_*3); f=fopen("gor.raw","rb"); fread(atl,1,AW*AH*4,f); fclose(f); f=fopen(v[3],"rb"); fread(scr,1,SW_*SH_*3,f); fclose(f);
    g.now=100000; g.playing=1; U.on=1; cm=0; srand(s);
    if(s==0){ cm=midx("SWEET3"); b=find(cm,T_COL); start(b); nq=0; U.c0=g.now-2500; U.cp=1; U.left=71; U.sw="EK G\xD6REV"; U.st=b->text; U.stask=1; U.s0=g.now-1500; U.s1=g.now+3000; }
    if(s==1){ cm=midx("SYN6"); U.sw=mis[cm].b[0].who; U.st=mis[cm].b[0].msg; U.s0=g.now-1500; U.s1=g.now+2000; U.ef[0].id=E_TURBO; U.ef[0].t0=g.now-6000; U.ef[0].t1=g.now+14000; U.bn="TORENO'NUN HEL\xDDKOPTER\xDD"; U.bf=.8f; }
    if(s==2){ cm=midx("FINALEA"); U.bn="BIG SMOKE"; U.bf=.62f; b=find(cm,T_HEAD); start(b); nq=0; U.c0=g.now-2500; U.cp=3; U.left=48; U.sw=b->who; U.st=b->msg; U.s0=g.now-1500; U.s1=g.now+3000; }
    if(s==3){ cm=-1; U.sum=1; U.sum0=g.now-3000; U.swon=1; U.sall=2; U.scash=250; U.stitle=mis[midx("SWEET3")].title; }
    if(s==4){ int i; cm=midx("SMOKE3"); b=0; for(i=0;i<mis[cm].nb;i++) if(mis[cm].b[i].gift=='N') b=mis[cm].b+i; start(b); nq=0; U.card=2; U.cp=U.cm; U.c0=g.now-1000; U.sw=""; U.st=b->win; U.stask=0; U.s0=g.now-1000; U.s1=g.now+3000; }
    if(s==5){ cm=midx("SYN1"); b=find(cm,T_RIVAL); g.x=-2040; g.y=180; start(b); nq=0; U.c0=g.now-2500; U.cunit=6; U.cm=3100; U.cp=1240; U.sw="Kurye Necati"; U.st=b->msg; U.s0=g.now-1500; U.s1=g.now+3000; U.left=-1; }
    if(s==6) stage("CRASH4",T_HUNT,42,100,9,81,1); if(s==7) stage("CRASH4",T_THUGS,1,3,0,96,0);
    if(s==8) stage("SMOKE2",T_STOP,310,520,8,-1,1); if(s==9) stage("SWEET4",T_TAIL,12.4f,20,1,74,0);
    if(s==10) stage("SWEET1",T_STOP,120,200,8,-1,0); if(s==11){ stage("HEIST2",T_STOP,120,240,8,-1,0); U.card=2; U.cp=U.cm; U.c0=g.now-900; U.sw=""; U.st=mb[0].win; U.st=step("HEIST2",T_STOP)->win; U.stask=0; }
    draw_all(); f=fopen(v[4],"wb"); fwrite(scr,1,SW_*SH_*3,f); fclose(f); return 0; }
