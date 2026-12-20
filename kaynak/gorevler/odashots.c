/* panels of the fan house over pictures of the room */
#define main main_old
#include "shots.c"
#undef main
static int st_[400]; static int sget(int id){ return st_[id]; } static void sset(int id,int v){ st_[id]=v; } static int onmis(void){ return 0; } static int roomok(void){ return 1; } static void music(int k){} static int guns(int* t,int m){ return 0; }
int main(int c,char** v){ int s=atoi(v[5]); FILE* f; st_[SP]=0; put_(185,B_ILK|B_NEFES|B_CAN); st_[SY]=912; st_[SA]=1340; if(s<12) return main_old(c,v);
    SW_=atoi(v[1]); SH_=atoi(v[2]); atl=malloc(AW*AH*4); scr=malloc(SW_*SH_*3); f=fopen("gor.raw","rb"); fread(atl,1,AW*AH*4,f); fclose(f); f=fopen(v[3],"rb"); fread(scr,1,SW_*SH_*3,f); fclose(f); g.now=100000; g.dt=.033f; U.on=1; cm=-1; R.st=3; R.near_=-1; srand(5);
    if(s==12){ R.ui=UI_DUKKAN; R.sel=0; U.sw="Kurye Necati"; U.st="Se\xE7 be\xF0""en al. Veresiye yok."; U.s0=g.now-1500; U.s1=g.now+2000; } if(s==13){ R.ui=UI_PANO; R.sel=5; } if(s==14){ int i; R.ui=UI_ATARI; arc_new(); g.hu=1; for(i=0;i<520;i++){ g.now+=33; g.hl=A.x>.5f+.35f*sinf(i*.05f); g.hr=!g.hl; arc_run(); } A.over=0; }
    if(s==15){ R.ui=UI_YUMRUK; R.pun=0; R.u0=g.now-560; } if(s==16){ R.ui=UI_YUMRUK; R.pun=2; R.hit=934; R.u0=g.now-1500; tell("900'\xFC ge\xE7tin: +10 puan!",1); } if(s==17){ R.ui=UI_CARK; R.field=3; tell("Z\xFDrh\xFDn doldu.",1); }
    if(s==18){ R.near_=5; U.sw="Kurye Necati"; U.st="Hayran odas\xFDna ho\xFE geldin! \xDDlk ziyarete 20 puan hediye."; U.s0=g.now-1500; U.s1=g.now+2000; }
    draw_all(); f=fopen(v[4],"wb"); fwrite(scr,1,SW_*SH_*3,f); fclose(f); return 0; }
