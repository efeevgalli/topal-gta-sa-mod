#include <stdio.h>
#include <math.h>
#include <string.h>
#include "poz.c"
/* stdin: kind ang, then NBON x (9 rows, 3 position), o f l ; stdout: quats */
int main(void){ int kind,i,j; float ang; while(scanf("%d %f",&kind,&ang)==2){ BON b[NBON]; float o[3],f[3],l[3],q[NBON][4]={0}; POZ_ z; for(i=0;i<NBON;i++){ for(j=0;j<9;j++) scanf("%f",&b[i].r[j/3][j%3]); for(j=0;j<3;j++) scanf("%f",b[i].p+j); } for(j=0;j<3;j++) scanf("%f",o+j); for(j=0;j<3;j++) scanf("%f",f+j); for(j=0;j<3;j++) scanf("%f",l+j);
    poz_at(kind,o,f,l,b[B_HEAD].p,ang,&z); poz_solve(b,&z,q); for(i=0;i<NBON;i++) printf("%f %f %f %f\n",q[i][0],q[i][1],q[i][2],q[i][3]); printf("%f %f %f\n",z.hand[0],z.hand[1],z.hand[2]); fflush(stdout); } return 0; }
