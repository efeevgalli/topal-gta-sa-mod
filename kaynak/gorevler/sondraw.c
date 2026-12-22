/* MISSION PASSED / MISSION FAILED; included by draw.c. Turned and falling pieces need quadp(): four corners in pixels */
#include "sonfont.h"
static void quadp(const float* p,float u0,float v0,float u1,float v1,unsigned a,unsigned b);      /* corners: left top, right top, left bottom, right bottom */
static void spr(const ICO* s,float TW,float TH,float cx,float cy,float w,float h,float rot,unsigned a,unsigned b){ float p[8],c=cosf(rot),z=sinf(rot); int i; for(i=0;i<4;i++){ float x=(i&1?.5f:-.5f)*w,y=(i&2?.5f:-.5f)*h; p[i*2]=(cx+x*c-y*z)*S_; p[i*2+1]=(cy+x*z+y*c)*S_; } quadp(p,(s->x+.5f)/TW,(s->y+.5f)/TH,(s->x+s->w-.5f)/TW,(s->y+s->h-.5f)/TH,a,b); }
static void sson(int i,float x,float y,float h,float k,float rot,unsigned c){ const ICO* s=sico+i; float w=h*s->w/s->h; spr(s,1024,1024,x+w/2,y+h/2,w*k,h*k,rot,c,c); }      /* k: larger or smaller about the middle */
static float pop(float t){ if(t<=0) return 0; if(t>=1) return 1; { float q=t-1; return 1+q*q*(2.7f*q+1.7f); } }                    /* goes a little too far and comes back */
static float rn(int i,int k){ unsigned v=(unsigned)(i*7919+k*104729+13); v^=v<<13; v^=v>>17; v^=v<<5; return (v%1000)*.001f; }
static void band(float cx,float y,float h,float w,unsigned c,float a){ box(cx-w,y,w,h,al(c,0),al(c,a)); box(cx,y,w,h,al(c,a),al(c,0)); }
static float etik(float x,float y,const char* n,const char* v,unsigned c,float t,int draw){ float w=twid(FS,n)+twid(FA,v)+42,k=pop(t); if(!draw) return w; if(k<=0) return w; panel(x,y+(1-k)*22,w,44,k>1?1:k); text(FS,n,x+16,y+29+(1-k)*22,GREY,k,0,0); text(FA,v,x+w-14,y+31+(1-k)*22,c,k,0,1); return w; }
static void draw_son(void){
    float cx=960+OX_/S_/2,e=(g.now-BM.t0)*.001f,l=son_left(),A=l<.45f?l/.45f:1,W=SW_/S_,Y=300,x0=cx-446,sh=0,sy=0,f; int bad=BM.k==2,i; char t[64],m[24]; if(!BM.k||l<=0||g.now<BM.t0) return; if(A<0) A=0;
    f=ease(e/.30f); { float w=W*.62f*f; band(cx,Y+22,232,w,bad?0xFF1A0508u:0xFF160830u,.80f*A); band(cx,Y+22,3,w,bad?0xFFE14650u:CYAN,.95f*A); band(cx,Y+251,3,w,bad?0xFF7A1420u:VIOL,.95f*A); }
    if(e>.40f&&e<.85f){ float q=(e-.40f)/.45f; q=(1-q)*(1-q); sh=sinf(e*95)*13*q; sy=cosf(e*83)*9*q; }                         /* the blow */
    if(e>.36f&&e<.62f){ float q=1-(e-.36f)/.26f; usetex(0); band(cx,Y+22,232,W*.6f,bad?0xFFFF7060u:0xFFFFF4D0u,.75f*q*A); }
    usetex(2);
    if(!bad){ float r=pop((e-.28f)/.40f)*(330+14*sinf(e*2.1f)); if(r>0){ spr(sico+S_ISIN,1024,1024,x0+106,Y+140,r*1.5f,r*1.5f,e*.55f,al(GOLD,.62f*A),al(GOLD,.62f*A)); spr(sico+S_ISIN,1024,1024,x0+106,Y+140,r*1.15f,r*1.15f,-e*.8f,al(VIOL,.55f*A),al(CYAN,.55f*A)); } }
    { float q=ease((e-.06f)/.30f),x=x0+214; if(e>.06f) sson(bad?S_GOREVF:S_GOREVP,x-(1-q)*640+sh*.5f,Y+4+sy*.5f,104,1,0,al(WHIT,q*A)); }
    if(!bad){ float q=(e-.22f)/.18f,k; if(q>0){ if(q>1) q=1; k=2.1f-1.1f*q*q; if(e>.40f) k=1+.05f*sinf((e-.40f)*20)*(e<.75f?(.75f-e)/.35f:0); sson(S_GECTI,x0+196+sh,Y+76+sy,198,k,0,al(WHIT,q*A)); }
        for(i=0;i<2;i++){ float w=(e-1.0f-i*2.6f)/.75f; if(w>0&&w<1){ const ICO* s=sico+S_PARLA; float H=198,Wd=H*sico[S_GECTI].w/sico[S_GECTI].h,c=-.12f+w*1.24f; int j; for(j=0;j<2;j++){ float a=c+(j?0:-.10f),b=a+.10f,a_=a<0?0:a,b_=b>1?1:b; if(b_<=a_) continue; { float ua=j?1-(a_-a)/.10f:(a_-a)/.10f,ub=j?1-(b_-a)/.10f:(b_-a)/.10f; quad((x0+196+a_*Wd)*S_,(Y+76)*S_,(x0+196+b_*Wd)*S_,(Y+76+H)*S_,(s->x+a_*s->w)/1024.f,s->y/1024.f,(s->x+b_*s->w)/1024.f,(s->y+s->h)/1024.f,al(WHIT,.62f*ua*A),al(WHIT,.62f*ub*A)); } } } } }
    else { float q=(e-.22f)/.18f,k,H=198,z=H/257.f,c=(e-1.02f)/.16f,fall; if(q>0){ if(q>1) q=1; k=2.1f-1.1f*q*q; if(c<0) c=0; if(c>1) c=1; fall=c+(e>1.18f?.10f*sinf((e-1.18f)*16)*(e<1.8f?(1.8f-e)/.62f:0):0); if(e>1.0f&&e<1.35f){ sh+=sinf(e*120)*9*(1.35f-e)/.35f; }
            { float LW=sico[S_KIRIKL].w*z,RW=sico[S_KIRIKR].w*z,mx_=x0+214+(KIRIKX*z+RW)/2,my=Y+76+H/2,dl=(x0+214+LW/2-mx_)*(k-1),dr=(x0+214+KIRIKX*z+RW/2-mx_)*(k-1); (void)my; sson(S_KIRIKR,x0+214+KIRIKX*z+dr+sh+fall*15,Y+76+sy+fall*19,H,k,.075f*fall,al(WHIT,q*A)); sson(S_KIRIKL,x0+214+dl+sh-fall*7,Y+76+sy+fall*3,H,k,-.022f*fall,al(WHIT,q*A)); }
            if(e>1.02f&&e<2.3f){ float u=e-1.02f; const ICO* s=sico+S_KIRIKL; for(i=0;i<16;i++){ ICO p; float vx=(rn(i,1)-.5f)*620,vy=-140-rn(i,2)*330,b=9+rn(i,3)*17; p.x=(short)(s->x+30+rn(i,4)*110); p.y=(short)(s->y+60+rn(i,5)*150); p.w=26; p.h=24; spr(&p,1024,1024,x0+214+KIRIKX*z+20+vx*u,Y+175+vy*u+760*u*u,b,b*.8f,u*(6+rn(i,6)*9),al(WHIT,(1.28f-u)/.6f*A),al(WHIT,(1.28f-u)/.6f*A)); } } } }
    { float k=pop((e-.28f)/.34f); if(k>0) sson(bad?S_MADF:S_MADP,x0-12+sh*.4f,Y+20+sy*.4f,240,k,bad?(e>1.02f?-.10f*ease((e-1.02f)/.3f):0):0,al(WHIT,(k>1?1:k)*A)); }
    usetex(0);
    if(!bad&&e>.42f&&e<4.6f){ static const unsigned C[5]={0xFFFFC24Bu,0xFFB042E8u,0xFF48D6F0u,0xFFFF5A8Cu,0xFFFFFFFFu}; const ICO* d=ico+I_DOLU; float u=e-.42f; for(i=0;i<46;i++){ ICO p; float an=rn(i,7)*6.283f,v=(.35f+rn(i,8)*.75f),dr=1-expf(-u*2.1f),x=cx+cosf(an)*620*v*dr+sinf(u*3+i)*16,y=Y+140+sinf(an)*250*v*dr+u*u*20+u*36*rn(i,9),a=u>2.9f?(4.18f-u)/1.28f:u<.1f?u*10:1,b=9+rn(i,10)*9; p.x=d->x+4; p.y=d->y+4; p.w=2; p.h=2; spr(&p,1024,512,x,y,b*fabsf(cosf(u*(3+rn(i,11)*5)+i)),b*.6f+2,u*(2+rn(i,12)*4)+i,al(C[i%5],a*A),al(C[i%5],a*A)); } }
    /* what it was and what it brings */
    f=ease((e-.75f)/.35f); if(f>0&&*BM.name){ int F_=twid(FB,BM.name)>860?FA:FB; text(F_,BM.name,cx,Y+300+(1-f)*16,WHIT,f*A,1,.5f); }
    if(bad){ f=ease((e-1.3f)/.4f); if(f>0) text(FA,"Pes etme, i\xfe""arete d\xf6n ve yeniden dene.",cx,Y+(*BM.name?336:300),0xFFFFB0A8u,f*A,1,.5f); return; }
    if(A<1) return;
    { float x=0; int pass; for(pass=0;pass<2;pass++){ float q=pass?cx-x/2+5:0,y=Y+(*BM.name?322:286); int n=0; x=0;
        #define CHIP(a,b,c) { x+=etik(q+x,y,a,b,c,(e-.95f-n*.13f)/.3f,pass)+10; n++; }
        if(BM.cash>0){ num(m,BM.cash); sprintf(t,"$%s",m); CHIP("\xd6""d\xfcl",t,0xFF6FE58Eu) } if(BM.resp) CHIP("Sayg\xfd","+",CYAN)
        if(BM.sum){ if(BM.s0>BM.t0+950){ e=(g.now-BM.s0)*.001f+.95f; n=0; } sprintf(t,"%d / %d",BM.won,BM.all); CHIP("Ek g\xf6rev",t,WHIT) if(BM.pts>0){ num(m,BM.pts); sprintf(t,"+%s",m); CHIP("Puan",t,GOLD) } e=(g.now-BM.t0)*.001f; } } } }
