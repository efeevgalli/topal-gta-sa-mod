#include <windows.h>
#include <stdio.h>
#include <math.h>
#include "poz.c"
/* every change between two poses, frame by frame, for different standing positions: no jumps, nothing broken, hand where it should be, still at the end */
static float smooth_(float x){ x=x<0?0:x>1?1:x; return x*x*(3-2*x); }
static float R_(float a,float b){ return a+(b-a)*(rand()/(float)RAND_MAX); }
static void rot_(BON* b,const float* base,float s){ int i; for(i=0;i<9;i++) b->r[i/3][i%3]=base[i]+R_(-s,s); v_norm(b->r[0]); v_perp(b->r[1],b->r[0]); v_norm(b->r[1]); v_cross(b->r[0],b->r[1],b->r[2]); }
int main(void){
    static const float B0[14][12]={{.31f,0,.95f,.95f,-.03f,-.31f,0,1,0,.01f,0,.48f},{.14f,-.13f,.98f,.99f,.08f,-.13f,0,1,0,.05f,0,.59f},{-.11f,-.98f,-.17f,-.99f,.1f,.06f,0,0,0,.01f,0,.48f},{-.01f,-.15f,-.99f,-.96f,-.26f,.05f,0,0,0,-.01f,-.19f,.44f},{.08f,-.13f,-.99f,-.96f,-.27f,-.04f,0,0,0,-.01f,-.23f,.17f},{-.18f,-.04f,-.98f,-.13f,.99f,-.02f,0,0,0,.01f,-.27f,-.1f},{-.15f,.91f,-.37f,.13f,.39f,.91f,0,0,0,-.01f,-.27f,-.18f},{0,.91f,.41f,.2f,-.4f,.89f,0,0,0,-.01f,-.23f,-.2f},
      {-.16f,.98f,-.09f,-.99f,-.16f,.05f,0,0,0,.01f,0,.48f},{.01f,.15f,-.99f,-.94f,.33f,.05f,0,0,0,-.02f,.19f,.46f},{.21f,.08f,-.97f,-.92f,.36f,-.17f,0,0,0,-.02f,.24f,.19f},{.21f,.11f,-.97f,-.47f,-.86f,-.2f,0,0,0,.04f,.26f,-.08f},{-.1f,-.4f,-.91f,-.5f,-.77f,.39f,0,0,0,.06f,.27f,-.16f},{-.43f,-.84f,-.34f,-.28f,-.23f,.93f,0,0,0,.05f,.25f,-.2f}};
    int a,b,n,i,j,fr,bad=0,chk=0; float worst=0,still=0,reach=0,f[3]={1,0,0},l[3]={0,1,0}; srand(7);
    for(n=0;n<60;n++){ BON m[14]; float ang=R_(-.6f,.6f); for(i=0;i<14;i++){ rot_(m+i,B0[i],.05f); for(j=0;j<3;j++) m[i].p[j]=B0[i][9+j]+R_(-.01f,.01f); }
      for(a=0;a<NPOZ;a++) for(b=0;b<NPOZ;b++){ float q0[NLB][4],an[NLB][4]; if(a==b) continue;
        for(fr=0;fr<=50;fr++){ float lm=fr/23.f,mm,ql[NLB][4]={0},q[NBON][4]={0}; int la,lb=b,k; POZ_ z; SOLW_ s; if(lm>=1){ lm=1; la=lb; } else la=a; for(i=0;i<NLB;i++){ an[i][0]=an[i][1]=0; an[i][2]=.1f; an[i][3]=.995f; }
            poz_at(PZ_SELFIE,m[0].p,f,l,m[1].p,ang,&z); poz_solve(m,&z,q); mm=smooth_(lm);
            if(la||lb){ mm=sol_arm(la,lb,mm,m+8,m[0].p,f,l,m[1].p,z.hd,ql); sol_at(lb?lb:la,m[0].p,f,l,m[1].p,z.hd,&s); for(i=L_UP;i<NLB;i++) q_mix(an[i],ql[i],mm);
              if(la==lb&&la){ float D=0,L=0,x,y; for(k=0;k<3;k++){ x=s.hand[k]-m[9].p[k]; D+=x*x; x=m[10].p[k]-m[9].p[k]; L+=x*x; } x=sqrtf(L); L=0; for(k=0;k<3;k++){ y=m[11].p[k]-m[10].p[k]; L+=y*y; } x+=sqrtf(L); if(sqrtf(D)/x>reach) reach=sqrtf(D)/x; } }
            for(i=L_UP;i<NLB;i++){ float d=0,q2=0,c; for(k=0;k<4;k++){ d+=an[i][k]*q0[i][k]; q2+=an[i][k]*an[i][k]; } chk++; if(!(fabsf(q2-1)<.01f)){ if(bad++<5) printf("turn broken pose %d->%d frame %d bone %d %g\n",a,b,fr,i,q2); } if(fr){ c=2*acosf(fabsf(d)>1?1:fabsf(d))*57.3f; if(c>worst&&c<400){ worst=c; if(c>40) printf("jump %.0f deg pose %d->%d frame %d bone %d\n",c,a,b,fr,i); } if(fr>25&&c>still) still=c; } } memcpy(q0,an,sizeof q0); } } }
    printf("checks %d broken %d, biggest step in one frame %.1f deg, movement in a finished pose %.3f deg, reach %.2f of the arm\n",chk,bad,worst,still,reach); return bad>0; }
