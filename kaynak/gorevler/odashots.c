/* panels of the fan house over pictures of the room */
#define main main_old
#include "shots.c"
#undef main
static int hand_lens(float* a,float* b){ (void)a; (void)b; return 0; }
static int dress(int k){ return 1; } static int st_[400]; static int sget(int id){ return st_[id]; } static void sset(int id,int v){ st_[id]=v; } static int onmis(void){ return 0; } static int roomok(void){ return 1; } static void music(int k){} static int guns(int* t,int m){ return 0; }
int main(int c,char** v){ int s=atoi(v[5]); FILE* f; story_=0; put_(185,B_ILK|B_NEFES|B_CAN); st_[SY]=912; st_[SA]=1340; if(s<12) return main_old(c,v);
    SW_=atoi(v[1]); SH_=atoi(v[2]); atl=malloc(AW*AH*4); scr=malloc(SW_*SH_*3); f=fopen("gor.raw","rb"); fread(atl,1,AW*AH*4,f); fclose(f); f=fopen(v[3],"rb"); fread(scr,1,SW_*SH_*3,f); fclose(f); g.now=100000; g.dt=.033f; U.on=1; cm=-1; R.st=3; R.near_=-1; srand(5);
    if(s>=30){ static int o_; static const char* TX="Ballas arabas\xFDn\xFD ka\xE7\xFDrmadan \xF6nce Big Smoke'un verdi\xF0i paketi al, sonra Grove Street'e d\xF6n ve kimseye g\xF6r\xFCnmeden garaja gir."; R.st=0; U.sw="Big Smoke"; U.st=(char*)TX; U.s0=g.now-1500; U.s1=g.now+2000; if(s!=33){ cm=0; g.playing=1; U.card=1; U.ct="Yoldaki 3 hamburgeri Big Smoke i\xE7in topla."; U.cw="Big Smoke"; U.cp=1; U.cm=3; U.crew=8; U.left=71; U.c0=g.now-3000; } if(s==31||s==33){ P.on=1; P.a0=g.now-2000; P.sel=0; } if(s==32){ R.st=3; cm=-1; R.ui=UI_DUKKAN; } } if(s==12){ R.ui=UI_DUKKAN; R.sel=0; U.sw="Kurye Necati"; U.st="Se\xE7 be\xF0""en al. Veresiye yok."; U.s0=g.now-1500; U.s1=g.now+2000; } if(s==13){ R.ui=UI_PANO; R.sel=5; } if(s==14){ int i; R.ui=UI_ATARI; arc_new(); g.hu=1; for(i=0;i<520;i++){ g.now+=33; g.hl=A.x>.5f+.35f*sinf(i*.05f); g.hr=!g.hl; arc_run(); } A.over=0; }
    if(s==15){ R.ui=UI_YUMRUK; R.pun=0; R.u0=g.now-560; } if(s==16){ R.ui=UI_YUMRUK; R.pun=2; R.hit=934; R.u0=g.now-1500; tell("900'\xFC ge\xE7tin: +10 puan!",1); } if(s==17){ R.ui=UI_CARK; R.field=3; tell("Z\xFDrh\xFDn doldu.",1); }
    if(s==18){ R.near_=5; U.sw="Kurye Necati"; U.st="Hayran odas\xFDna ho\xFE geldin! \xDDlk ziyarete 20 puan hediye."; U.s0=g.now-1500; U.s1=g.now+2000; }
    if(s>=20){ static int dummy; put_(s==20?212:640,B_ILK|(s==20?B_KIY*4:s==21?B_KIY:B_KIY*7)); story_=s==22?2:99; R.near_=-1; R.ui=UI_GARD; R.sel=s==20?3:s==21?2:5; st_[SKI]=s==20?3:s==21?1:3; if(s==20) tell("Artik senin.",1); if(s==22) tell("\xD6nce \"A Home in the Hills\" g\xF6revini bitir.",0); }
    draw_all(); f=fopen(v[4],"wb"); fwrite(scr,1,SW_*SH_*3,f); fclose(f); return 0; }
