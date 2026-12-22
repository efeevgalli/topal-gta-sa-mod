#include <stdio.h>
#include <math.h>
#include <string.h>
#include "poz.c"
/* stdin: kind ang left-pose, then NBON + NLB x (9 rows, 3 position), o f l ; stdout: quats of the right side and head, hand, quats of the left arm */
int main(void){ int kind,i,j,lp; float ang; while(scanf("%d %f %d",&kind,&ang,&lp)==3){ BON b[NBON],m[NLB]; float o[3],f[3],l[3],q[NBON][4]={0},p[NLB][4]={0}; POZ_ z; SOLW_ w;
    for(i=0;i<NBON+NLB;i++){ BON* t=i<NBON?b+i:m+i-NBON; for(j=0;j<9;j++) scanf("%f",&t->r[j/3][j%3]); for(j=0;j<3;j++) scanf("%f",t->p+j); } for(j=0;j<3;j++) scanf("%f",o+j); for(j=0;j<3;j++) scanf("%f",f+j); for(j=0;j<3;j++) scanf("%f",l+j);
    poz_at(kind,o,f,l,b[B_HEAD].p,ang,&z); poz_solve(b,&z,q); for(i=0;i<NBON;i++) printf("%f %f %f %f\n",q[i][0],q[i][1],q[i][2],q[i][3]); printf("%f %f %f\n",z.hand[0],z.hand[1],z.hand[2]);
    if(lp){ sol_at(lp,o,f,l,b[B_HEAD].p,z.hd,&w); sol_solve(m,&w,p); } for(i=0;i<NLB;i++) printf("%f %f %f %f\n",p[i][0],p[i][1],p[i][2],p[i][3]); fflush(stdout); } return 0; }
