/* Topal holds the phone: the right arm (shoulder, elbow, wrist) is aimed at a point, the head looks at the phone. Pure arithmetic, no game addresses.
   Rows of a matrix are the directions of the bone's own axes in the world: X along the bone, Y of the hand is the palm, Z the thumb; Y of the head is the face. */
enum{B_NECK,B_HEAD,B_CLAV,B_UP,B_FORE,B_HAND,B_FIN,B_FIN2,NBON}; static const int BONID[NBON]={4,5,21,22,23,24,25,26};
typedef struct{float r[3][3],p[3];}BON; typedef struct{float hand[3],rot[3][3],pole[3],look[3],lw,ls,hd[3][3];}POZ_;                                         /* ls: 1 = look out of the eyes into the lens of the phone */
static const float LENS[3]={.062f,.058f,.101f},EYE[3]={.087f,.095f,0};       /* the lens at the top of the phone, 1 cm before the glass, against the hand; the middle of the eyes against the head */
static float v_dot(const float* a,const float* b){ return a[0]*b[0]+a[1]*b[1]+a[2]*b[2]; }
static void v_cross(const float* a,const float* b,float* o){ float x=a[1]*b[2]-a[2]*b[1],y=a[2]*b[0]-a[0]*b[2],z=a[0]*b[1]-a[1]*b[0]; o[0]=x; o[1]=y; o[2]=z; }
static float v_norm(float* a){ float l=sqrtf(v_dot(a,a)); int i; if(l<1e-6f){ a[0]=1; a[1]=a[2]=0; return 0; } for(i=0;i<3;i++) a[i]/=l; return l; }
static void v_perp(float* a,const float* n){ float k=v_dot(a,n); int i; for(i=0;i<3;i++) a[i]-=k*n[i]; }
static void m_local(float a[3][3],float par[3][3],float* q){                 /* own rows and the parent's rows -> rotation against the parent, as x y z w */
    float m[3][3],t; int i,j; for(i=0;i<3;i++) for(j=0;j<3;j++) m[i][j]=v_dot(a[i],par[j]); t=m[0][0]+m[1][1]+m[2][2];
    if(t>0){ float s=sqrtf(t+1)*2; q[3]=s/4; q[0]=(m[1][2]-m[2][1])/s; q[1]=(m[2][0]-m[0][2])/s; q[2]=(m[0][1]-m[1][0])/s; }
    else { int a_=m[0][0]>m[1][1]?0:1,b,c; float s; if(m[2][2]>m[a_][a_]) a_=2; b=(a_+1)%3; c=(a_+2)%3; s=sqrtf(m[a_][a_]-m[b][b]-m[c][c]+1)*2; q[a_]=s/4; q[3]=(m[b][c]-m[c][b])/s; q[b]=(m[a_][b]+m[b][a_])/s; q[c]=(m[a_][c]+m[c][a_])/s; } }
static void q_mix(float* q,const float* t,float w){                          /* q goes towards t */
    float d=q[0]*t[0]+q[1]*t[1]+q[2]*t[2]+q[3]*t[3],a=1-w,b=w,s=1,l=0; int i; if(d<0){ d=-d; s=-1; } if(d<.9995f){ float o=acosf(d),k=sinf(o); a=sinf((1-w)*o)/k; b=sinf(w*o)/k; } for(i=0;i<4;i++){ q[i]=q[i]*a+t[i]*b*s; l+=q[i]*q[i]; } l=sqrtf(l); for(i=0;i<4;i++) q[i]/=l; }
static void rows_xy(const float* x,const float* y,float r[3][3]){ int i; for(i=0;i<3;i++){ r[1][i]=y[i]; r[0][i]=x[i]; } v_norm(r[1]); v_perp(r[0],r[1]); v_norm(r[0]); v_cross(r[0],r[1],r[2]); }     /* Y exactly, X as near as possible */
static void poz_solve(const BON* b,const POZ_* z,float q[NBON][4]){          /* fills HEAD, UP, FORE, HAND, FIN, FIN2 */
    float d[3],e[3],u[3][3],f[3][3],h[3][3],pl[3],L1=0,L2=0,D,a,k,n[3]; int i,j; static const float FQ[2][4]={{0,0,.10f,.995f},{0,0,.46f,.888f}};
    for(i=0;i<3;i++){ float x=b[B_FORE].p[i]-b[B_UP].p[i],y=b[B_HAND].p[i]-b[B_FORE].p[i]; L1+=x*x; L2+=y*y; d[i]=z->hand[i]-b[B_UP].p[i]; } L1=sqrtf(L1); L2=sqrtf(L2); if(L1<.05f) L1=.05f; if(L2<.05f) L2=.05f;
    D=v_norm(d); if(D>(L1+L2)*.985f) D=(L1+L2)*.985f; if(D<fabsf(L1-L2)+.06f) D=fabsf(L1-L2)+.06f; for(i=0;i<3;i++) pl[i]=z->pole[i]; v_perp(pl,d); if(v_norm(pl)==0){ pl[0]=pl[1]=0; pl[2]=-1; v_perp(pl,d); v_norm(pl); }
    a=(L1*L1+D*D-L2*L2)/(2*D); k=L1*L1-a*a; k=k>0?sqrtf(k):0; for(i=0;i<3;i++){ e[i]=d[i]*a+pl[i]*k; u[0][i]=e[i]; f[0][i]=d[i]*D-e[i]; } v_norm(u[0]); v_norm(f[0]);
    v_cross(f[0],u[0],n); if(v_dot(n,n)<1e-6f) v_cross(d,pl,n); v_norm(n); for(i=0;i<3;i++) u[2][i]=f[2][i]=n[i]; v_cross(u[2],u[0],u[1]); v_cross(f[2],f[0],f[1]); memcpy(h,z->rot,sizeof h);
    { float c[3][3],t[3][3]; memcpy(c,b[B_CLAV].r,sizeof c); m_local(u,c,q[B_UP]); m_local(f,u,q[B_FORE]); m_local(h,f,q[B_HAND]); memcpy(q[B_FIN],FQ[0],16); memcpy(q[B_FIN2],FQ[1],16);
      memcpy(t,b[B_HEAD].r,sizeof t); { float w[3],ax[3],an,cs,sn,lk[3],ey[3]={0,0,0},lim=.75f+.40f*z->ls; int pass; for(i=0;i<3;i++) lk[i]=z->look[i]+(b[B_UP].p[i]+d[i]*D+h[0][i]*LENS[0]+h[1][i]*LENS[1]+h[2][i]*LENS[2]-z->look[i])*z->ls;
        for(pass=0;pass<4;pass++){ memcpy(t,b[B_HEAD].r,sizeof t); for(i=0;i<3;i++) w[i]=lk[i]-b[B_HEAD].p[i]-ey[i]*z->ls; v_norm(w); v_cross(t[1],w,ax); an=v_dot(t[1],w); an=acosf(an>1?1:an<-1?-1:an); if(an>lim) an=lim; an*=z->lw; if(v_norm(ax)>0){ cs=cosf(an); sn=sinf(an);
          for(j=0;j<3;j++){ float cr[3],dt=v_dot(ax,t[j]); v_cross(ax,t[j],cr); for(i=0;i<3;i++) t[j][i]=t[j][i]*cs+cr[i]*sn+ax[i]*dt*(1-cs); } } for(i=0;i<3;i++) ey[i]=t[0][i]*EYE[0]+t[1][i]*EYE[1]; } } memcpy(c,b[B_NECK].r,sizeof c); m_local(t,c,q[B_HEAD]); memcpy(((POZ_*)z)->hd,t,sizeof t); } }
/* the poses. o: base of the neck, f: forward, l: left (both level). k: 0 at the pocket .. 1 in the pose */
enum{PZ_BAK,PZ_SELFIE,PZ_KULAK,PZ_CEP};
static void poz_at(int kind,const float* o,const float* f,const float* l,const float* head,float ang,POZ_* z){
    float x[3],y[3],h[3],e[3]; int i; static const float T[4][3]={{.335f,-.045f,-.13f},{0,0,0},{.115f,-.118f,.03f},{.045f,-.245f,-.55f}}; const float* t=T[kind]; float c=cosf(ang),s=sinf(ang);
    for(i=0;i<3;i++){ float up=i==2?1.f:0.f; e[i]=head[i]+f[i]*.10f+up*.07f; h[i]=o[i]+f[i]*t[0]+l[i]*t[1]+up*t[2]; z->pole[i]=-up-l[i]*.55f-f[i]*.15f; }
    if(kind==PZ_SELFIE) for(i=0;i<3;i++){ float up=i==2?1.f:0.f,v=f[i]*(c*.54f)+l[i]*(s*.54f-.22f)+up*.085f; h[i]=o[i]+v; z->pole[i]=-up-l[i]*.35f; }
    for(i=0;i<3;i++){ float up=i==2?1.f:0.f; y[i]=e[i]-h[i]; x[i]=kind==PZ_BAK?l[i]*.9f+f[i]*.42f+up*.12f:l[i]*.8f+f[i]*.6f+up*.22f; }
    if(kind==PZ_KULAK) for(i=0;i<3;i++){ float up=i==2?1.f:0.f; x[i]=f[i]*.65f+l[i]*.08f+up*.75f; y[i]=f[i]*-.45f+l[i]*.84f+up*.30f; }
    if(kind==PZ_CEP) for(i=0;i<3;i++){ float up=i==2?1.f:0.f; x[i]=f[i]*.35f+l[i]*.1f-up; y[i]=l[i]; }
    v_norm(y); rows_xy(x,y,z->rot); for(i=0;i<3;i++){ z->hand[i]=h[i]; z->look[i]=h[i]+z->rot[0][i]*.05f+(i==2?-.02f:0); } z->ls=kind==PZ_SELFIE?1.f:0;
    z->lw=kind==PZ_BAK?.85f:kind==PZ_SELFIE?1.f:kind==PZ_CEP?.35f:.0f; }
static void poz_mix(POZ_* a,const POZ_* b,float w){ int i; float x[3],y[3]; for(i=0;i<3;i++){ a->hand[i]+=(b->hand[i]-a->hand[i])*w; a->pole[i]+=(b->pole[i]-a->pole[i])*w; a->look[i]+=(b->look[i]-a->look[i])*w; x[i]=a->rot[0][i]+(b->rot[0][i]-a->rot[0][i])*w; y[i]=a->rot[1][i]+(b->rot[1][i]-a->rot[1][i])*w; } a->lw+=(b->lw-a->lw)*w; a->ls+=(b->ls-a->ls)*w; v_norm(y); rows_xy(x,y,a->rot); }
/* selfie poses of the free left arm: they stand still instead of playing an animation of the game over and over. hd: 1 = measured from the head (as it is turned), 0 = from the neck.
   All in forward, left, up. The left hand: X along the fingers, Y the palm, the thumb is -Z. fin: how far the fingers are closed */
enum{L_CLAV,L_UP,L_FORE,L_HAND,L_FIN,L_FIN2,NLB}; static const int BONIL[NLB]={31,32,33,34,35,36}; enum{NPOZ=6};
typedef struct{float hd,h[3],x[3],y[3],pole[3],fin;}SOL_; typedef struct{float hand[3],rot[3][3],pole[3],fin;}SOLW_;
static const SOL_ SOL[NPOZ]={{0},
    {0,{.17f,.37f,.10f},{.05f,.16f,1},{1,-.22f,-.02f},{-.35f,.5f,-1},.04f},            /* hello */
    {0,{.21f,.34f,.03f},{.18f,-1,.10f},{-1,-.18f,.02f},{-.25f,.45f,-1},.92f},        /* thumb up */
    {1,{-.075f,.135f,.055f},{-.45f,-.85f,.30f},{.75f,-.45f,.1f},{.15f,1,.35f},.16f},   /* hand behind the head */
    {1,{.115f,.215f,-.015f},{.10f,-.62f,.78f},{-.55f,-.72f,-.30f},{-.1f,.7f,-1},.22f}, /* at the glasses */
    {1,{.165f,.055f,-.105f},{-.22f,-.30f,.93f},{-.90f,-.10f,-.30f},{.05f,.45f,-1},.62f}}; /* thinking */
static void sol_at(int k,const float* neck,const float* f,const float* l,const float* head,float hd[3][3],SOLW_* o){
    const SOL_* s=SOL+k; const float *F=s->hd>0?hd[1]:f,*L=s->hd>0?hd[2]:l,*O=s->hd>0?head:neck; float U[3]={0,0,1},x[3],y[3]; int i; if(s->hd>0) for(i=0;i<3;i++) U[i]=hd[0][i];
    for(i=0;i<3;i++){ o->hand[i]=O[i]+F[i]*s->h[0]+L[i]*s->h[1]+U[i]*s->h[2]; x[i]=F[i]*s->x[0]+L[i]*s->x[1]+U[i]*s->x[2]; y[i]=F[i]*s->y[0]+L[i]*s->y[1]+U[i]*s->y[2]; o->pole[i]=f[i]*s->pole[0]+l[i]*s->pole[1]+(i==2?s->pole[2]:0); }
    v_norm(x); v_norm(y); v_perp(y,x); v_norm(y); for(i=0;i<3;i++){ o->rot[0][i]=x[i]; o->rot[1][i]=y[i]; } v_cross(x,y,o->rot[2]); o->fin=s->fin; }
static void sol_solve(const BON* b,const SOLW_* z,float q[NLB][4]){          /* fills UP, FORE, HAND, FIN, FIN2 */
    float d[3],e[3],u[3][3],f[3][3],h[3][3],pl[3],L1=0,L2=0,D,a,k,n[3],c[3][3]; int i;
    for(i=0;i<3;i++){ float x=b[L_FORE].p[i]-b[L_UP].p[i],y=b[L_HAND].p[i]-b[L_FORE].p[i]; L1+=x*x; L2+=y*y; d[i]=z->hand[i]-b[L_UP].p[i]; } L1=sqrtf(L1); L2=sqrtf(L2); if(L1<.05f) L1=.05f; if(L2<.05f) L2=.05f;
    D=v_norm(d); if(D>(L1+L2)*.985f) D=(L1+L2)*.985f; if(D<fabsf(L1-L2)+.06f) D=fabsf(L1-L2)+.06f; for(i=0;i<3;i++) pl[i]=z->pole[i]; v_perp(pl,d); if(v_norm(pl)==0){ pl[0]=pl[1]=0; pl[2]=-1; v_perp(pl,d); v_norm(pl); }
    a=(L1*L1+D*D-L2*L2)/(2*D); k=L1*L1-a*a; k=k>0?sqrtf(k):0; for(i=0;i<3;i++){ e[i]=d[i]*a+pl[i]*k; u[0][i]=e[i]; f[0][i]=d[i]*D-e[i]; } v_norm(u[0]); v_norm(f[0]);
    v_cross(f[0],u[0],n); if(v_dot(n,n)<1e-6f) v_cross(d,pl,n); v_norm(n); for(i=0;i<3;i++) u[2][i]=f[2][i]=n[i]; v_cross(u[2],u[0],u[1]); v_cross(f[2],f[0],f[1]); memcpy(h,z->rot,sizeof h);
    memcpy(c,b[L_CLAV].r,sizeof c); m_local(u,c,q[L_UP]); m_local(f,u,q[L_FORE]); m_local(h,f,q[L_HAND]); for(i=0;i<2;i++){ float g=z->fin*(i?1.05f:.85f),*o=q[L_FIN+i]; o[0]=o[1]=0; o[2]=sinf(g); o[3]=cosf(g); } }
/* the arm on its way from pose a to pose b (m 0..1), joint by joint; returns how strongly it replaces the arm of the animation. 0 = no pose */
static float sol_arm(int a,int b,float m,const BON* bl,const float* neck,const float* f,const float* l,const float* head,float hd[3][3],float q[NLB][4]){
    SOLW_ s; float p[NLB][4]; int i; sol_at(a?a:b,neck,f,l,head,hd,&s); sol_solve(bl,&s,q); if(!a) return a==b?0:m; if(!b) return 1-m; if(a!=b){ sol_at(b,neck,f,l,head,hd,&s); sol_solve(bl,&s,p); for(i=L_UP;i<NLB;i++) q_mix(q[i],p[i],m); } return 1; }
