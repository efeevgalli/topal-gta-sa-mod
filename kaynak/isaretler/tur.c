#define DENEME
#include <windows.h>
static unsigned char MEM[0x1200000]; 
#define AT(T,a) (*(T volatile*)(MEM+((DWORD)(a)-0x400000)))
#include "TopalIsaret.c"
static const char* DG[]={"0","1","2","3","4","5","6","7","8"};
int main(void){ static const char* N[]={"yer","dusman","dusman araci","dost","arac","esya","ek","ek dusman","baslangic","nokta","hedef","kapi","kullan"}; static const char* T[]={"","car","ped","object","place","start","","pickup"}; static const int C[]={0,1,2,3,4,5,6,7,8,EKC,EKD,0x12345678}; int t,c,f,bad=0; (void)install; (void)render3; (void)markers3; (void)set_blip; (void)set_area; (void)cone_blip; (void)cone_door; (void)gate; (void)b_coord; (void)b_ent; (void)dot;
  for(t=1;t<8;t++){ if(t==6) continue; printf("%-7s",T[t]); for(c=0;c<12;c++) for(f=0;f<(C[c]==7?2:1);f++){ int k; AT(int,BL)=C[c]; AT(BYTE,BL+0x25)=(BYTE)(2|(f?8:0)); AT(BYTE,BL+0x26)=(BYTE)(3|t<<2); AT(BYTE,BL+0x24)=0; k=kindof(0); if(k<0||k>=NK) bad++; printf(" %s%s:%s",c<9?"":c==9?"ek":c==10?"ekd":"rgb",c<9?(f?"7d":DG[c]):"",N[k]);
      { int red=C[c]==0||C[c]==5||(C[c]==7&&!f); if(t<5||t==7) if(red!=(k==K_DUSMAN||k==K_DARAC)) bad++; if((C[c]==8||C[c]==4)&&t<5&&k!=K_GIT&&k!=K_HEDEF) bad++; if(C[c]==(int)EKC&&k!=K_EK) bad++; if(C[c]==(int)EKD&&k!=K_EKD) bad++; } } printf("\n"); }
  AT(BYTE,BL+0x24)=8; AT(int,BL)=0; for(t=1;t<6;t++){ AT(BYTE,BL+0x26)=(BYTE)(3|t<<2); if((kindof(0)==K_BASLA)!=(t>=4)) bad++; } printf("wrong kinds %d\n",bad); return bad; }
