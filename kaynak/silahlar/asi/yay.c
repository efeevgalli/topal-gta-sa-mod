/* the body answers a hit: every joint hangs on a spring. Pure arithmetic, no game addresses.
   A joint's turn is a vector in world axes (direction = axis, length = angle). Rows of a bone's matrix are its own axes in the world. */
#include <math.h>
#include <string.h>
enum{J_SP,J_SP1,J_NK,J_HD,J_RU,J_RF,J_RH,J_LU,J_LF,J_LT,J_LC,J_RT,J_RC,NJ};
static const int JB[NJ]={2,3,4,5,22,23,24,32,33,41,42,51,52}, JC[NJ]={3,4,5,-1,23,24,-1,33,34,42,43,52,53};      /* bone, and the next bone (gives the direction) */
static const float OM[NJ]={15,16,18,17,13,14,18,13,14,14,14,14,14}, ZE[NJ]={.60f,.55f,.50f,.42f,.45f,.42f,.45f,.45f,.42f,.60f,.55f,.60f,.55f}, LM[NJ]={.50f,.50f,.55f,.70f,.85f,.95f,.75f,.85f,.95f,.55f,.70f,.55f,.70f};
typedef struct{float r[3][3],p[3];}BN;
typedef struct{
    char* p; unsigned t,used; float a[NJ][3],v[NJ][3]; int dead; unsigned td;      /* t: last time it was worked out */
    float pp[3],pv[3]; int havep; float hun,inL,inR; int wb; float wl[3]; unsigned w0,w1; float ww;
    int wrote; float base[NJ][4],out[NJ][4]; unsigned tfall,tacc; BYTE acc0,acc1; int fled; float str; unsigned ls;
}RP;
static float dot3(const float* a,const float* b){ return a[0]*b[0]+a[1]*b[1]+a[2]*b[2]; }
static void cross3(const float* a,const float* b,float* o){ float x=a[1]*b[2]-a[2]*b[1],y=a[2]*b[0]-a[0]*b[2],z=a[0]*b[1]-a[1]*b[0]; o[0]=x; o[1]=y; o[2]=z; }
static float norm3(float* a){ float l=sqrtf(dot3(a,a)); if(!(l>1e-6f)){ a[0]=a[1]=a[2]=0; return 0; } a[0]/=l; a[1]/=l; a[2]/=l; return l; }
static void q_mul(const float* a,const float* b,float* o){ float x=a[3]*b[0]+a[0]*b[3]+a[1]*b[2]-a[2]*b[1],y=a[3]*b[1]-a[0]*b[2]+a[1]*b[3]+a[2]*b[0],z=a[3]*b[2]+a[0]*b[1]-a[1]*b[0]+a[2]*b[3],w=a[3]*b[3]-a[0]*b[0]-a[1]*b[1]-a[2]*b[2]; o[0]=x; o[1]=y; o[2]=z; o[3]=w; }
static void q_vec(const float* e,float k,float* q){ float n=sqrtf(dot3(e,e)),s; if(n<1e-6f){ q[0]=q[1]=q[2]=0; q[3]=1; return; } s=sinf(n*k*.5f)/n; q[0]=e[0]*s; q[1]=e[1]*s; q[2]=e[2]*s; q[3]=cosf(n*k*.5f); }
static void q_turn(const float* q,const float* v,float* o){ float t[3],c[3]; int i; cross3(q,v,t); for(i=0;i<3;i++) t[i]*=2; cross3(q,t,c); for(i=0;i<3;i++) c[i]+=v[i]+q[3]*t[i]; memcpy(o,c,12); }
static void swing(const float* f,const float* t,float w,float* q){             /* shortest turn from one direction to another, w = how much of it */
    float a[3],b[3],x[3],c; memcpy(a,f,12); memcpy(b,t,12); norm3(a); norm3(b); cross3(a,b,x); c=dot3(a,b); if(c>1)c=1; if(c<-1)c=-1; c=acosf(c)*w; if(norm3(x)==0) c=0; x[0]*=c; x[1]*=c; x[2]*=c; q_vec(x,1,q); }
static void lim3(float* a,float m){ float n=sqrtf(dot3(a,a)); if(n>m){ n=m/n; a[0]*=n; a[1]*=n; a[2]*=n; } }
/* how much each joint takes from a hit on the pieces the game knows: 3 body 4 behind 5 left arm 6 right arm 7 left leg 8 right leg 9 head. Minus: the head stays behind for a moment (whiplash) */
static const float HW[7][NJ]={
    /*  SP    SP1   NK    HD    RU    RF    RH   LU    LF    LT    LC    RT    RC */
    { .55f, .90f,-.30f,-.55f, .38f, .22f,.10f, .38f, .22f, .12f, .06f, .12f, .06f},
    {-.30f, .30f, .15f,-.25f, .15f, .12f,.05f, .15f, .12f, .45f, .15f, .45f, .15f},
    { .12f, .40f, .10f,-.15f, .05f, .05f, 0  ,1.25f,1.00f, 0   , 0   , 0   , 0   },
    { .12f, .40f, .10f,-.15f,1.25f,1.00f,.55f, .05f, .05f, 0   , 0   , 0   , 0   },
    { .30f,-.20f, .10f, .15f, .15f, .10f, 0  , .15f, .10f,1.10f,1.35f, .10f, .05f},
    { .30f,-.20f, .10f, .15f, .15f, .10f, 0  , .15f, .10f, .10f, .05f,1.10f,1.35f},
    { .16f, .36f,1.10f,1.40f, .22f, .15f, 0  , .22f, .15f, .05f, 0   , .05f, 0   }};
static float rnd01(void){ static unsigned s=0x1234567; s=s*1664525u+1013904223u; return (s>>8)*(1.f/16777216.f); }
static void jdir(const BN* b,const BN* c,int j,float* o){ int i; if(JC[j]>=0&&(c[j].p[0]!=0||c[j].p[1]!=0||c[j].p[2]!=0)){ for(i=0;i<3;i++) o[i]=c[j].p[i]-b[j].p[i]; if(norm3(o)>0) return; } memcpy(o,b[j].r[0],12); norm3(o); }
/* b: the joints, c: the ends of the joints. d: where the bullet or fist was going (length 1), hp: where it struck (0 = not known), P: 1 = a strong rifle round */
static void yay_hit(RP* r,const BN* b,const BN* c,int piece,const float* d,const float* hp,float P){
    const float* w=HW[piece>=3&&piece<=9?piece-3:0]; int j,i; float u[3],x[3],k; if(P>2.2f) P=2.2f;
    for(j=0;j<NJ;j++) if(w[j]!=0){ jdir(b,c,j,u); cross3(u,d,x); k=w[j]*P*16.5f*(.85f+.3f*rnd01()); for(i=0;i<3;i++) r->v[j][i]+=x[i]*k; }
    if(hp){ float q[3],tw; for(i=0;i<3;i++) q[i]=hp[i]-b[J_SP1].p[i]; tw=(q[0]*d[1]-q[1]*d[0])/.16f; if(tw>1)tw=1; if(tw<-1)tw=-1; if(piece==9) tw*=1.6f; r->v[J_SP1][2]+=tw*P*4.f; r->v[J_SP][2]+=tw*P*2.f; if(piece==9) r->v[J_HD][2]+=tw*P*5.f; }
    for(j=0;j<NJ;j++) lim3(r->v[j],24); r->str+=P; if(r->str>3) r->str=3;
    r->hun+=.42f*P; if(r->hun>1) r->hun=1; if(piece==7){ r->inL+=.6f*P; if(r->inL>1) r->inL=1; } if(piece==8){ r->inR+=.6f*P; if(r->inR>1) r->inR=1; } }
/* the gun pushes back into the arms, the shoulders and the back. f: where the body looks */
/* K: strength, s: share of it that lifts the gun (small in quick fire, or the arms would climb and stay up); the rest only shakes */
static void yay_recoil(RP* r,const BN* b,const BN* c,const float* f,float K,int two,float s){
    static const float U[3]={0,0,1}; float u[3],x[3],bk[3]={-f[0],-f[1],0},S=K*(1-s); int i; static const struct{int j;float w;} T[]={{J_RU,.30f},{J_RF,.95f},{J_RH,1.15f},{J_LU,.28f},{J_LF,.85f}}; int n=two?5:3,k; K*=s;
    for(k=0;k<n;k++){ int j=T[k].j; float g=T[k].w*K*9.f*(.88f+.24f*rnd01())+T[k].w*S*4.2f*(rnd01()-.5f)*2; jdir(b,c,j,u); cross3(u,U,x); for(i=0;i<3;i++) r->v[j][i]+=x[i]*g; if(j==J_RF||j==J_LF) r->v[j][2]+=(rnd01()-.5f)*(K+S*.8f)*3.f; }
    { float g=K+S*(rnd01()-.5f)*1.6f; cross3(U,bk,x); for(i=0;i<3;i++){ r->v[J_SP1][i]+=x[i]*g*2.6f; r->v[J_SP][i]+=x[i]*g*1.3f; r->v[J_HD][i]-=x[i]*g*1.6f; } r->v[J_SP1][2]-=K*1.5f+S*(rnd01()-.5f)*2.f; } for(k=0;k<NJ;k++) lim3(r->v[k],19); }
static void yay_step(RP* r,float dt){
    int j,i,n=(int)(dt/.006f)+1; float h; if(dt<=0) return; h=dt/n;
    for(j=0;j<NJ;j++){ float w=OM[j],z=ZE[j],L=LM[j]; int s; if(r->dead){ w*=.50f; z*=.80f; L*=1.35f; } for(s=0;s<n;s++){ float m; for(i=0;i<3;i++){ r->v[j][i]+=(-w*w*r->a[j][i]-2*z*w*r->v[j][i])*h; r->a[j][i]+=r->v[j][i]*h; } m=sqrtf(dot3(r->a[j],r->a[j])); if(m>L){ float o; for(i=0;i<3;i++) r->a[j][i]*=L/m; o=dot3(r->v[j],r->a[j])/(L*L); if(o>0) for(i=0;i<3;i++) r->v[j][i]-=1.25f*o*r->a[j][i]; } } }
    r->hun-=dt/(r->dead?1.2f:3.2f); if(r->hun<0) r->hun=0; r->inL-=dt/14; if(r->inL<0) r->inL=0; r->inR-=dt/14; if(r->inR<0) r->inR=0; r->str-=dt*1.5f; if(r->str<0) r->str=0; }
/* a falling body: arms, head and legs follow the jerks of the hips */
static void yay_fall(RP* r,const BN* b,const BN* c,const float* hip,float dt){
    static const float W[NJ]={.04f,.07f,.16f,.24f,.30f,.38f,.25f,.30f,.38f,.10f,.20f,.10f,.20f}; float v[3],a[3],u[3],x[3]; int i,j; if(dt<.004f) return;
    if(r->havep){ for(i=0;i<3;i++){ v[i]=(hip[i]-r->pp[i])/dt; if(v[i]>9)v[i]=9; if(v[i]<-9)v[i]=-9; } if(r->havep>1){ for(i=0;i<3;i++) a[i]=v[i]-r->pv[i]; lim3(a,6); for(j=0;j<NJ;j++){ jdir(b,c,j,u); cross3(u,a,x); for(i=0;i<3;i++) r->v[j][i]-=x[i]*W[j]*5.5f; lim3(r->v[j],14); } } memcpy(r->pv,v,12); r->havep=2; } else r->havep=1;
    memcpy(r->pp,hip,12); }
/* everything together: world turn of every joint. f,l: forward and left of the body, sp: walking speed, T: point the left hand goes to (0 = none) */
static void yay_pose(RP* r,const BN* b,const BN* c,const float* f,const float* l,float sp,const float* T,float q[NJ][4]){
    static const float U[3]={0,0,1}; int j,i; float e[NJ][3],x[3],u[3],k; memcpy(e,r->a,sizeof e);
    if(!r->dead){ cross3(U,f,x); k=.20f*r->hun; for(i=0;i<3;i++){ e[J_SP][i]+=x[i]*k; e[J_SP1][i]+=x[i]*k*1.1f; e[J_HD][i]+=x[i]*k*.4f; } }
    for(j=0;j<2;j++){ float in=j?r->inR:r->inL,s,m; int t=j?J_RT:J_LT,cf=j?J_RC:J_LC; float back[3]={-f[0],-f[1],0}; if(in<=.02f||r->dead) continue; jdir(b,c,cf,u); cross3(u,back,x); norm3(x); m=.20f+(sp>.015f?.28f:0); for(i=0;i<3;i++) e[cf][i]+=x[i]*in*m; for(i=0;i<3;i++) e[t][i]-=x[i]*in*m*.45f;
        jdir(b,c,t,u); s=-dot3(u,f)*2.4f; if(s<0)s=0; if(s>1)s=1; if(sp<=.015f) s=.5f; k=(j?1.f:-1.f)*in*(.08f+.16f*s); for(i=0;i<3;i++){ e[J_SP][i]+=f[i]*k*.7f; e[J_SP1][i]+=f[i]*k*.5f; } cross3(U,f,x); for(i=0;i<3;i++) e[J_SP1][i]+=x[i]*in*s*.13f; }
    for(j=0;j<NJ;j++) q_vec(e[j],1,q[j]);
    if(T&&r->ww>.01f){       /* the left hand holds the wound */
        const float *S=b[J_LU].p,*E=b[J_LF].p,*H=c[J_LF].p; float s1[3],s2[3],d[3],pl[3],n[3],m[3],q1[4],q2[4],qi[4],L1,L2,D,a,h; for(i=0;i<3;i++){ s1[i]=E[i]-S[i]; s2[i]=H[i]-E[i]; d[i]=T[i]-S[i]; pl[i]=-U[i]*.75f+l[i]*.75f-f[i]*.10f; }
        L1=sqrtf(dot3(s1,s1)); L2=sqrtf(dot3(s2,s2)); if(L1>.05f&&L2>.05f){ D=norm3(d); if(D>(L1+L2)*.98f) D=(L1+L2)*.98f; if(D<fabsf(L1-L2)+.07f) D=fabsf(L1-L2)+.07f; k=dot3(pl,d); for(i=0;i<3;i++) pl[i]-=k*d[i]; norm3(pl); a=(L1*L1+D*D-L2*L2)/(2*D); h=L1*L1-a*a; h=h>0?sqrtf(h):0;
            for(i=0;i<3;i++){ n[i]=d[i]*a+pl[i]*h; m[i]=d[i]*D-n[i]; } swing(s1,n,r->ww,q1); qi[0]=-q1[0]; qi[1]=-q1[1]; qi[2]=-q1[2]; qi[3]=q1[3]; q_turn(qi,m,x); swing(s2,x,r->ww,q2); q_mul(q[J_LU],q1,q[J_LU]); q_mul(q[J_LF],q2,q[J_LF]); } } }
/* turn in the world -> new rotation of the bone against its parent */
static void yay_local(const BN* b,const float* qw,const float* old,float* o){ float v[4],n; int i; BN t=*b; for(i=0;i<3;i++) norm3(t.r[i]); v[0]=dot3(qw,t.r[0]); v[1]=dot3(qw,t.r[1]); v[2]=dot3(qw,t.r[2]); v[3]=qw[3]; q_mul(old,v,o); n=sqrtf(o[0]*o[0]+o[1]*o[1]+o[2]*o[2]+o[3]*o[3]); if(n>1e-6f) for(i=0;i<4;i++) o[i]/=n; }
static int yay_quiet(const RP* r){ int j; float s=0; for(j=0;j<NJ;j++) s+=dot3(r->a[j],r->a[j])+dot3(r->v[j],r->v[j])*.002f; return s<.0004f&&r->hun<=0&&r->inL<=0&&r->inR<=0&&r->ww<=.01f; }
