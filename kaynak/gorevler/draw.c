/* draws the state U. Only needs quad(x0,y0,x1,y1,u0,v0,u1,v1,colour left,colour right) in pixels of a SW x SH screen */
#include "gorfont.h"
static float S_,OX_; static int SW_,SH_;
static void quad(float x0,float y0,float x1,float y1,float u0,float v0,float u1,float v1,unsigned a,unsigned b);
#define CYAN 0xFF48D6F0u
#define VIOL 0xFFB042E8u
#define WHIT 0xFFFFFFFFu
#define DARK 0xD0140C22u
#define GOLD 0xFFFFC24Bu
#define GREY 0xFFB9AECBu
enum{FA,FB,FS};
static unsigned al(unsigned c,float a){ unsigned k; if(a<0)a=0; if(a>1)a=1; k=(unsigned)((c>>24)*a+.5f); return (c&0xFFFFFF)|k<<24; }
static unsigned mx(unsigned a,unsigned b,float t){ unsigned o=0; int i; if(t<0)t=0; if(t>1)t=1; for(i=0;i<32;i+=8) o|=(unsigned)(((a>>i)&255)*(1-t)+((b>>i)&255)*t+.5f)<<i; return o; }
#define TU (1/1024.f)
#define TV (1/512.f)
static void ic(int i,float x,float y,float k,unsigned a,unsigned b){ const ICO* s=ico+i; float f=S_*.75f*k; x=floorf(x*S_+.5f); y=floorf(y*S_+.5f); quad(x,y,x+s->w*f,y+s->h*f,s->x*TU,s->y*TV,(s->x+s->w)*TU,(s->y+s->h)*TV,a,b); }
static void box(float x,float y,float w,float h,unsigned a,unsigned b){ const ICO* s=ico+I_DOLU; float u=(s->x+4)*TU,v=(s->y+4)*TV; quad(x*S_,y*S_,(x+w)*S_,(y+h)*S_,u,v,u,v,a,b); }
/* rounded box from a small rounded picture: 9 pieces */
static void rbox(int pic,float r,float x,float y,float w,float h,unsigned a,unsigned b){
    const ICO* s=ico+pic; int i,j; float p=r*4/3,X[4],Y[4],Us[4],Vs[4]; if(h<2*r) r=h/2; if(w<2*r) r=w/2;
    X[0]=floorf(x*S_+.5f); X[1]=X[0]+r*S_; X[3]=floorf((x+w)*S_+.5f); X[2]=X[3]-r*S_; Y[0]=floorf(y*S_+.5f); Y[1]=Y[0]+r*S_; Y[3]=floorf((y+h)*S_+.5f); Y[2]=Y[3]-r*S_;
    Us[0]=(float)s->x; Us[1]=s->x+p; Us[3]=(float)(s->x+s->w); Us[2]=Us[3]-p; Vs[0]=(float)s->y; Vs[1]=s->y+p; Vs[3]=(float)(s->y+s->h); Vs[2]=Vs[3]-p;
    for(j=0;j<3;j++) for(i=0;i<3;i++) quad(X[i],Y[j],X[i+1],Y[j+1],Us[i]*TU,Vs[j]*TV,Us[i+1]*TU,Vs[j+1]*TV,mx(a,b,(X[i]-X[0])/(X[3]-X[0]+.01f)),mx(a,b,(X[i+1]-X[0])/(X[3]-X[0]+.01f))); }
static void panel(float x,float y,float w,float h,float a){ rbox(I_PANEL,14,x,y,w,h,al(DARK,a),al(0xD0221036u,a)); }
static float twid(int f,const char* s){ float w=0; for(;*s;s++) w+=gly[f][(unsigned char)*s].adv; return w; }
static void textn(int f,const char* s,int n,float x,float y,unsigned c,float a,int edge){          /* y = baseline */
    int p; const char* e=s+n; c=al(c,a); for(p=edge?0:1;p<2;p++){ const char* t=s; float q=x; unsigned k=p?c:al(0xE0000000u,a); for(;t<e&&*t;t++){ const GLY* g=&gly[f][(unsigned char)*t]; if(g->w){ float o=p?0:1.6f,X=floorf((q+g->ox+o)*S_+.5f),Y=floorf((y+g->oy+o)*S_+.5f),F=S_*.75f; quad(X,Y,X+g->w*F,Y+g->h*F,g->x*TU,g->y*TV,(g->x+g->w)*TU,(g->y+g->h)*TV,k,k); } q+=g->adv; } } }
static void text(int f,const char* s,float x,float y,unsigned c,float a,int edge,float align){ textn(f,s,(int)strlen(s),x-twid(f,s)*align,y,c,a,edge); }
/* word wrap; returns the number of lines, widest line in *mw */
static int wrap(int f,const char* s,float w,int* st,int* ln,int max,float* mw){
    int n=0,i=0,len=(int)strlen(s); *mw=0; while(i<len&&n<max){ float q=0; int j=i,last=-1; float lw=0; while(j<len){ q+=gly[f][(unsigned char)s[j]].adv; if(q>w&&last>i) break; j++; if(j>=len||s[j]==' '){ last=j; lw=q; } } if(last<0){ last=len; lw=q; } st[n]=i; ln[n]=last-i; if(lw>*mw)*mw=lw; n++; i=last; while(i<len&&s[i]==' ') i++; } return n; }
static float ease(float t){ if(t<0)t=0; if(t>1)t=1; return 1-(1-t)*(1-t)*(1-t); }
static float pass_(unsigned t0,float in){ return ease((g.now-t0)*.001f/in); }
static void num(char* o,int v){ char t[16]; int n,i; sprintf(t,"%d",v); n=(int)strlen(t); for(i=0;i<n;i++){ *o++=t[i]; if(i<n-1&&(n-1-i)%3==0&&t[i]!='-') *o++='.'; } *o=0; }
static void pbar(float x,float y,float w,float h,float v,unsigned a,unsigned b,float k){ if(v<0)v=0; if(v>1)v=1; rbox(I_HAP,10.7f,x,y,w,h,al(0x50FFFFFFu,k),al(0x50FFFFFFu,k)); if(v*w>=h) rbox(I_HAP,10.7f,x,y,w*v,h,al(a,k),al(mx(a,b,v),k)); else if(v>0) rbox(I_HAP,10.7f,x,y,h,h,al(a,k*v*w/h),al(a,k*v*w/h)); }
#define LX 50.f
#define LB 742.f
static void draw_card(void){
    int st[4],ln[4],n,i; float mw,w=420,y,h,a=1,x=LX,v; char t[64],m[24]; unsigned c=U.cmain?GOLD:0xFFC47CFFu,c2=U.cmain?0xFFFF9A2Eu:VIOL; float age=(g.now-U.c0)*.001f; n=wrap(FA,U.ct,w-40,st,ln,4,&mw);
    if(U.card==1) x-=(1-pass_(U.c0,.35f))*460; else if(age>3.7f) a=1-(age-3.7f)*2; if(a<=0) return; h=70+n*31+(U.cunit==4?10:52)+(U.card==1?30:0); y=LB-h; if(U.card==2){ c=c2=0xFF46CD6Eu; } if(U.card==3){ c=c2=0xFFE14650u; } if(U.card==4) c=c2=0xFF8C8499u;
    panel(x,y,w,h,a); rbox(I_HAP,10.7f,x+20,y+16,150,27,al(c,a),al(c2,a)); { text(FS,U.card==1?(U.cmain?"G\xD6REV":U.colay?"SOKAK OLAYI":"EK G\xD6REV"):U.card==2?"BA\xDE""ARILDI":U.card==3?"OLMADI":"GE\xC7\xDDLD\xDD",x+95,y+36,0xFF160A24u,a,0,.5f); }
    if(U.card==2) ic(I_TAMAM,x+w-52,y+14,1,al(WHIT,a),al(WHIT,a)); else if(U.card==3) ic(I_OLMADI,x+w-52,y+14,1,al(WHIT,a),al(WHIT,a));
    else if(U.left>=0&&U.card==1){ int s=(int)(U.left+.99f); int low=U.left<10&&(g.now/250&1); sprintf(t,"%d:%02d",s/60,s%60); text(FB,t,x+w-20,y+41,low?0xFFFF5060u:WHIT,a,0,1); ic(I_SAAT,x+w-28-twid(FB,t)-22,y+17,.95f,al(low?0xFFFF5060u:GREY,a),al(low?0xFFFF5060u:GREY,a)); }
    for(i=0;i<n;i++) textn(FA,U.ct+st[i],ln[i],x+20,y+78+i*31,WHIT,a,0); y+=78+n*31-16;
    if(U.cunit!=4){ v=U.cm>0?U.cp/U.cm:0; if(U.cunit==5) pbar(x+20,y+8,w-40,15,v,0xFF46CD6Eu,0xFF46CD6Eu,a); else pbar(x+20,y+8,w-40,15,v,c,c2,a);
        switch(U.cunit){ case 0: sprintf(t,"%d / %d",(int)(U.cp+.01f),(int)U.cm); break; case 1: sprintf(t,"%d,%d / %d sn",(int)U.cp,(int)(U.cp*10)%10,(int)(U.cm+.5f)); if(U.cm!=(int)U.cm) sprintf(t,"%d,%d / %d,%d sn",(int)U.cp,(int)(U.cp*10)%10,(int)U.cm,(int)(U.cm*10)%10); break;
            case 2: sprintf(t,"%d / %d km/s",(int)U.cp,(int)U.cm); break; case 3: sprintf(t,"%d / %d m",(int)U.cp,(int)U.cm); break; case 5: sprintf(t,"%d can pay\xFD",(int)U.cp); break; case 6: sprintf(t,"\xD6ndesin  %d m",(int)(U.cm-U.cp)); break; case 9: sprintf(t,"Hasar %%%d",(int)U.cp); break; case 7: sprintf(t,"Geridesin  %d m",(int)(U.cm-U.cp)); break; case 10: memcpy(t,U.note,63); t[63]=0; break; default: sprintf(t,"%d m kald\xFD",(int)(U.cm-U.cp)); }
        text(FS,t,x+20,y+44,GREY,a,0,0); num(m,U.crew); if(U.crew){ char r[32]; sprintf(r,"+%s puan",m); text(FS,r,x+w-20,y+44,GOLD,a,0,1); } y+=52; } else { num(m,U.crew); sprintf(t,"+%s puan",m); if(U.crew) text(FS,t,x+w-20,y+14,GOLD,a,0,1); y+=10; }
    if(U.card==1){ text(FS,U.cw,x+20,y+18,c,a*.9f,0,0); if(U.ck) text(FS,"K: ge\xE7",x+w-20,y+18,GREY,a*.7f,0,1); } }
static void draw_sub(void){ float L,R_,lim;
    int st[4],ln[4],n,i,nt=U.sw&&*U.sw; float mw,w,h,a,x,y,top; a=(g.now-U.s0)*.006f; if(a>1)a=1; if(U.s1>g.now&&(U.s1-g.now)*.006f<a) a=(U.s1-g.now)*.006f; L=24; R_=SW_/S_-24; if(cm<0?U.sum==1&&U.sum0&&g.now-U.sum0<7600||U.card&&!R.st:U.card) L=482; if(R.st&&(R.ui==UI_DUKKAN||R.ui==UI_PANO||R.ui==UI_GARD)) L=662; if(P.on) R_=SW_/S_-380; if(R_-L<420) R_=SW_/S_-24; lim=SW_*9<SH_*15?R_-L-56:900; n=wrap(FA,U.st,lim<900?lim:900,st,ln,4,&mw); w=mw+56; if(nt&&twid(FS,U.sw)+56>w) w=twid(FS,U.sw)+56; h=n*33+(nt?38:18); x=960-w/2; y=812-h; top=y+(nt?24:0);
    x+=OX_/S_/2; if(SW_*9<SH_*15){ if(x+w>R_) x=R_-w; if(x<L) x=L; } panel(x,y,w,h,a); if(nt){ unsigned c=U.stask?GOLD:CYAN; text(FS,U.sw,x+w/2,y+25,c,a,0,.5f); } for(i=0;i<n;i++){ float q=0; int k; for(k=0;k<ln[i];k++) q+=gly[FA][(unsigned char)U.st[st[i]+k]].adv; textn(FA,U.st+st[i],ln[i],x+w/2-q/2,top+30+i*33,WHIT,a,0); } }
static void draw_bar(void){ float x=700+OX_/S_/2,y=44.f,w=520; if(U.bf<0) return; text(FA,U.bn,x+w/2,y+18,WHIT,1,1,.5f); rbox(I_HAP,10.7f,x-4,y+28,w+8,24,DARK,DARK); pbar(x,y+32,w,16,U.bf,0xFFFF3C5Au,0xFFFF8A3Cu,1); }
static void draw_eff(void){ int i; float x=LX; for(i=0;i<3;i++) if(U.ef[i].t1&&g.now<U.ef[i].t1){ const char* n=effname[U.ef[i].id]; float w=twid(FS,n)+28,k=(float)(U.ef[i].t1-g.now)/(U.ef[i].t1-U.ef[i].t0+1); rbox(I_HAP,10.7f,x,752,w,28,DARK,DARK); rbox(I_HAP,10.7f,x,752,w*k<28?28:w*k,28,al(VIOL,.75f),al(CYAN,.75f)); text(FS,n,x+14,773,WHIT,1,1,0); x+=w+8; } }
static void draw_sum(void){
    float e=(g.now-U.sum0)*.001f,a=e<.4f?e/.4f:e>6.9f?(7.5f-e)/.6f:1,x=LX-(1-ease(e/.4f))*460,w=420,h=208,y=LB-h,yy=y+112; char t[80],m[16]; int s[2],l[2]; float mw; if(!U.sum0||a<=0) return; panel(x,y,w,h,a);
    rbox(I_HAP,10.7f,x+20,y+16,150,27,al(CYAN,a),al(VIOL,a)); text(FS,"G\xD6REV TAMAM",x+95,y+36,0xFF160A24u,a,0,.5f); { int f=twid(FB,U.stitle)>w-40?FA:FB; wrap(f,U.stitle,w-40,s,l,1,&mw); textn(f,U.stitle,l[0],x+20,y+80,WHIT,a,0); }
    sprintf(t,"%d / %d",U.swon,U.sall); text(FS,"Ek g\xF6revler",x+20,yy,GREY,a,0,0); text(FA,t,x+w-20,yy+1,WHIT,a,0,1); yy+=32; num(m,U.scash); sprintf(t,"+%s",m); text(FS,"Kazan\xFDlan puan",x+20,yy,GREY,a,0,0); text(FA,t,x+w-20,yy+1,GOLD,a,0,1); yy+=32; num(m,pts()); text(FS,"Toplam puan",x+20,yy,GREY,a,0,0); text(FA,m,x+w-20,yy+1,WHIT,a,0,1); }
#include "odadraw.c"
#include "sahnedraw.c"
#include "teldraw.c"
#include "figurdraw.c"
#include "sondraw.c"
static void draw_main(void){
    if(cm<0){ if(U.sum==1) draw_sum(); else if(U.card&&!R.st) draw_card(); draw_eff(); if(U.st&&R.ui!=UI_ATARI) draw_sub(); oda_draw(); if(MH.near_&&!T.b&&!P.on&&!U.st) prompt("Kebap ye, can\xFDn dolsun"); draw_toast(); return; } if(!g.playing&&!T.b&&!U.st) return;
    if(U.card) draw_card(); draw_eff(); if(U.bn&&U.bf>=0) draw_bar(); if(U.rn) draw_boss(); if(Z.ui) draw_panel(); if(U.st) draw_sub(); draw_toast(); }
static int tel_seen(void){ return P.on||g.now-P.a0<320||g.now-P.flash<500; }
static void draw_flash(void){ float a; if(!saka_seen()) return; a=(int)(g.now-SKA.wt)/300.f; if(a<0) a=0; a=SKA.wmax*(1-a)*(1-a); usetex(0); box(0,0,SW_/S_,1080,al(0xFF000000u|(unsigned)SKA.w[0]<<16|(unsigned)SKA.w[1]<<8|(unsigned)SKA.w[2],a),al(0xFF000000u|(unsigned)SKA.w[0]<<16|(unsigned)SKA.w[1]<<8|(unsigned)SKA.w[2],a)); }
static void draw_all(void){ S_=SH_/1080.f; OX_=SW_-1920*S_; draw_flash(); if(P.on&&P.shot) return; if(BM.k&&!P.selfie) draw_son(); if(g.scene) return; if(U.on&&!P.selfie) draw_main(); else if(P.gm&&U.st) draw_sub(); if(opt_tel&&tel_seen()) tel_draw(); }
