/* marks on the screen. quad4 takes four corners in pixels */
#include "silfont.h"
static float S_; static int SW_,SH_; static unsigned now_;
static void quad4(const float* p,float u0,float v0,float u1,float v1,unsigned a,unsigned b);      /* p: 4 corners: left top, right top, left bottom, right bottom */
#define TU (1/1024.f)
#define TV (1/512.f)
#define WHIT 0xFFFFFFFFu
#define GOLD 0xFFFFC24Bu
#define CYAN 0xFF48D6F0u
#define VIOL 0xFFB042E8u
#define RED  0xFFFF4A5Au
#define DARK 0xD0140C22u
static unsigned al(unsigned c,float a){ unsigned k; if(a<0)a=0; if(a>1)a=1; k=(unsigned)((c>>24)*a+.5f); return (c&0xFFFFFF)|k<<24; }
static unsigned mx(unsigned a,unsigned b,float t){ unsigned o=0; int i; if(t<0)t=0; if(t>1)t=1; for(i=0;i<32;i+=8) o|=(unsigned)(((a>>i)&255)*(1-t)+((b>>i)&255)*t+.5f)<<i; return o; }
static float ease(float t){ if(t<0)t=0; if(t>1)t=1; return 1-(1-t)*(1-t)*(1-t); }
/* a picture turned by ang round (cx,cy) pixels; its own centre lies ox,oy units from there before turning */
static void spr(int i,float cx,float cy,float ox,float oy,float k,float ang,unsigned a){
    const ICO* s=ico+i; float w=s->w*.75f*k*.5f*S_,h=s->h*.75f*k*.5f*S_,c=cosf(ang),n=sinf(ang),p[8]; int j; for(j=0;j<4;j++){ float x=ox*S_+(j&1?w:-w),y=oy*S_+(j&2?h:-h); p[2*j]=cx+x*c-y*n; p[2*j+1]=cy+x*n+y*c; } quad4(p,s->x*TU,s->y*TV,(s->x+s->w)*TU,(s->y+s->h)*TV,a,a); }
static void rect(float x0,float y0,float x1,float y1,float u0,float v0,float u1,float v1,unsigned a,unsigned b){ float p[8]; p[0]=p[4]=x0; p[2]=p[6]=x1; p[1]=p[3]=y0; p[5]=p[7]=y1; quad4(p,u0,v0,u1,v1,a,b); }
static float twid(int f,const char* s){ float w=0; for(;*s;s++) w+=gly[f][(unsigned char)*s].adv; return w; }
static void text(int f,const char* s,float x,float y,float k,unsigned c,float a,float align){       /* x,y pixels, y = baseline */
    int p; x-=twid(f,s)*align*k*S_; for(p=0;p<2;p++){ const char* t=s; float q=x,o=p?0:1.7f*S_; unsigned c2=p?al(c,a):al(0xD8000000u,a); for(;*t;t++){ const GLY* g=&gly[f][(unsigned char)*t]; if(g->w){ float X=q+g->ox*k*S_+o,Y=y+g->oy*k*S_+o; rect(X,Y,X+g->w*.75f*k*S_,Y+g->h*.75f*k*S_,g->x*TU,g->y*TV,(g->x+g->w)*TU,(g->y+g->h)*TV,c2,c2); } q+=g->adv*k*S_; } } }
typedef struct{unsigned t0; float x,y; int kind,head,arm; float str;}MARK;        /* kind 1 hit, 2 kill */
static void draw_mark(const MARK* m){
    float t=(now_-m->t0)*.001f,L=m->kind==2?.55f:.24f,k,a,in; int i; unsigned c; if(!m->kind||t>=L) return; k=t/L; a=k<.45f?1:1-(k-.45f)/.55f;
    c=m->kind==2?(m->head?GOLD:mx(RED,VIOL,k)):m->head?GOLD:m->arm?CYAN:WHIT; in=m->kind==2?19+9*ease(k*1.7f):15+7*(1-ease(t/.13f))+2.5f*m->str;
    for(i=0;i<4;i++) spr(m->kind==2?I_KALIN:I_CIZ,m->x,m->y,0,-in,m->kind==2?.86f:.60f+.10f*m->str,(i*90+45)*.0174533f,al(c,a));
    if(m->kind==2){ float r=.45f+1.05f*ease(k*1.3f); spr(I_HALKA,m->x,m->y,0,0,r,0,al(c,(1-k)*.75f)); if(m->head) spr(I_KAFA,m->x,m->y-(60+16*ease(k))*S_,0,0,.62f+.25f*(1-ease(t/.12f)),0,al(GOLD,a)); } }
typedef struct{unsigned t0; char s[40]; unsigned c;}YAZ;
static void draw_text(const YAZ* z,int row){ float t=(now_-z->t0)*.001f,a,k; if(!z->s[0]||t>=1.6f) return; a=t<.08f?t/.08f:t>1.1f?1-(t-1.1f)/.5f:1; k=1+.45f*(1-ease(t/.16f)); text(0,z->s,SW_*.5f,(668+row*44)*S_-ease((t-1.1f)*2)*14*S_,k*.92f,z->c,a,.5f); }
typedef struct{unsigned t0; float ang,str;}YON;                                    /* ang: 0 = ahead, + = to the right */
static void draw_dir(const YON* y){ float t=(now_-y->t0)*.001f,a,k; if(!y->t0||t>=1.15f) return; a=t<.05f?1:1-(t-.05f)/1.1f; a*=a; k=1+.12f*(1-ease(t/.14f)); spr(I_YAY,SW_*.5f,SH_*.5f,0,-222*k,.80f+.25f*y->str,y->ang,al(mx(VIOL,RED,.45f+.55f*y->str),a*(.55f+.45f*y->str))); }
static void draw_name(const char* s,unsigned c,unsigned t0){
    float t=(now_-t0)*.001f,a,in,x1,w,y,h; const ICO* i=ico+I_PANEL; if(!s||t>=2.3f) return; if(!c) c=GOLD; a=t>1.9f?1-(t-1.9f)/.4f:1; in=ease(t/.28f); w=(twid(0,s)*.62f+46)*S_; h=42*S_; x1=(float)SW_+(1-in)*w; y=640*S_;
    { float r=14*S_,x0=x1-w,u=i->x*TU,u1=(i->x+i->w*.5f)*TU,v=i->y*TV,v1=(i->y+i->h)*TV; rect(x0,y,x0+r,y+h,u,v,u1,v1,al(DARK,a),al(DARK,a)); i=ico+I_DOLU; u=(i->x+4)*TU; v=(i->y+4)*TV; rect(x0+r,y,x1,y+h,u,v,u,v,al(DARK,a),al(0xD0221036u,a)); rect(x0+13*S_,y+9*S_,x0+17*S_,y+h-9*S_,u,v,u,v,al(c,a),al(c,a)); }
    text(0,s,x1-w+28*S_,y+31*S_,.62f,WHIT,a,0); }
/* ---- the crosshair: every class of gun has its own; it opens with the spread and with every shot -------------------------------------------- */
enum{H_TAB,H_SMG,H_POMPA,H_TUFEK,H_MINI,H_ROKET,H_ALEV};
typedef struct{int on,cls,who,low,dry; float x,y,r,spin,reload,boom,mov,k;}HAIR;        /* who: 0 nobody 1 enemy 2 friend; reload 0..1, <0 = none; boom: opening after a shot; mov: smoothed gap */
#define GREEN 0xFF6BE58Au
static void arc(float cx,float cy,float r,float a0,float a1,float k,unsigned c){          /* radians from the top, clockwise; constant thickness; the pointed ends fade */
    const ICO* s=ico+I_SERIT; int n=4+(int)((a1-a0)*r*.22f),i; float h=s->h*.375f*k*S_,u=(s->x+s->w*.5f)*TU,p[8],R=r*S_; if(n>40) n=40;
    for(i=0;i<n;i++){ float t0=(float)i/n,t1=(i+1.f)/n,b0=a0+(a1-a0)*t0,b1=a0+(a1-a0)*t1,s0=sinf(b0),c0=-cosf(b0),s1=sinf(b1),c1=-cosf(b1),e0=t0*(1-t0)*9,e1=t1*(1-t1)*9; if(e0>1)e0=1; if(e1>1)e1=1;
        p[0]=cx+s0*(R+h); p[1]=cy+c0*(R+h); p[2]=cx+s1*(R+h); p[3]=cy+c1*(R+h); p[4]=cx+s0*(R-h); p[5]=cy+c0*(R-h); p[6]=cx+s1*(R-h); p[7]=cy+c1*(R-h); quad4(p,u,s->y*TV,u,(s->y+s->h)*TV,al(c,e0),al(c,e1)); } }
#define RD .0174533f
static void draw_hair(const HAIR* h){
    float x=h->x,y=h->y,g=h->mov+h->boom*9,k=h->k,a=.95f; int i; unsigned c=h->who==1?0xFFFF5563u:h->who==2?GREEN:WHIT,d=h->low?GOLD:h->who?c:CYAN; if(h->dry) a=.45f; if(h->who==2) a=.7f; g*=k;
    if(h->reload>=0){ float f=h->reload; arc(x,y,17*k,0,6.2832f,k*.8f,al(DARK,.45f)); if(f>.02f) arc(x,y,17*k,0,6.2832f*f,k,CYAN); spr(I_NOKTA,x,y,0,0,k*.8f,0,al(WHIT,.6f)); return; }
    switch(h->cls){
    case H_TAB: g+=5*k; for(i=0;i<3;i++) spr(I_TIK,x,y,0,-g-6*k,k,(i==0?90:i==1?180:270)*RD,al(c,a)); break;                         /* open at the top: the target stays visible */
    case H_SMG: g+=5*k; for(i=0;i<4;i++) spr(I_TIK,x,y,0,-g-5*k,k*.92f,(45+90*i)*RD,al(c,a)); break;
    case H_POMPA: g=g*1.12f+9*k; for(i=0;i<4;i++) arc(x,y,g,(i*90-31)*RD,(i*90+31)*RD,k,al(c,a)); break;                                /* the ring is where the pellets go */
    case H_TUFEK: g+=5*k; for(i=0;i<4;i++) spr(I_UZUN,x,y,0,-g-11*k,k,(90*i)*RD,al(c,a)); break;
    case H_MINI: g=g*.9f+13*k; for(i=0;i<3;i++) arc(x,y,g,h->spin+(i*120-38)*RD,h->spin+(i*120+38)*RD,k*1.1f,al(c,a)); for(i=0;i<3;i++) spr(I_OK,x,y,0,-g-9*k,k*.62f,h->spin+(i*120+60)*RD,al(h->who?c:VIOL,a)); break;
    case H_ALEV: g=g*.6f+17*k; for(i=0;i<2;i++) arc(x,y,g,(i*180+52)*RD,(i*180+128)*RD,k*1.1f,al(c,a)); spr(I_OK,x,y,0,-g,k*.7f,0,al(0xFFFF9A3Cu,a)); break;
    case H_ROKET: g=30*k+h->boom*14*k; break; }
    if(h->cls==H_ROKET){ float w=10.4f*k*S_; int q; const ICO* s=ico+I_KOSE; for(q=0;q<4;q++){ float sx=q&1?1.f:-1.f,sy=q&2?1.f:-1.f,p[8]; int j; for(j=0;j<4;j++){ p[2*j]=x+sx*(g*S_-(j&1?w:-w)); p[2*j+1]=y+sy*(g*.80f*S_-(j&2?w:-w)); } quad4(p,s->x*TU,s->y*TV,(s->x+s->w)*TU,(s->y+s->h)*TV,al(c,a),al(c,a)); }
        for(i=0;i<3;i++) spr(I_OK,x,y+(12+9*i)*k*S_,0,0,k*(.78f-.16f*i),0,al(i?mx(CYAN,VIOL,i*.5f):CYAN,a*(1-.18f*i))); }
    spr(I_NOKTA,x,y,0,0,k*(1+.25f*h->boom),0,al(d,h->dry?.6f:1.f)); }
