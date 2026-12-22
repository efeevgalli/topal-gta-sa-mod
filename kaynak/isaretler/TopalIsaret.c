/* Topal marks for GTA San Andreas 1.0 US: every mission mark in the world and on the map gets its own shape and colour.
   Colour says whose it is, shape says what it is. Nothing of the game is changed on disk; if any place in the program looks different, the game keeps its own marks. */
#include <windows.h>
#include <stdio.h>
#include <math.h>
#include <string.h>
#include "isgen.h"
#ifndef AT
#define AT(T,a) (*(T volatile*)(a))
#endif
#define SW AT(int,0xC17044)
#define SH AT(int,0xC17048)
#define TIME AT(unsigned,0xB7CB84)
#define EKC 0xB04BFFFF                                                        /* colours only my own missions use: an extra, not needed for the story */
#define EKD 0xB04BFFFE
enum{K_GIT,K_DUSMAN,K_DARAC,K_DOST,K_ARAC,K_ESYA,K_EK,K_EKD,K_BASLA,K_NOKTA,K_HEDEF,K_KAPI,K_YER,NK};
static const struct{BYTE pic,wall,tail,through,dist; float r2; DWORD c;}KD[NK]={       /* picture, column of light, tail, seen through walls, distance, half size on the map, colour */
    {P_GIT,1,1,1,1,5.7f,0xFFFFBE18},{P_DUSMAN,0,0,0,0,4.7f,0xFFF22C34},{P_DARAC,0,1,0,0,4.7f,0xFFF22C34},{P_DOST,0,1,0,0,5.1f,0xFF2680FF},{P_ARAC,0,1,1,0,5.0f,0xFF2680FF},{P_ESYA,0,0,1,0,5.1f,0xFF20C45C},
    {P_EK,0,1,0,0,5.0f,0xFFB048FF},{P_EKD,0,0,0,0,4.5f,0xFFB048FF},{P_BASLA,1,1,0,0,5.3f,0xFF26D6E8},{P_NOKTA,0,0,0,0,4.6f,0xFFE2E2EC},{P_GIT,0,1,1,1,5.4f,0xFFFFBE18},{P_KAPI,0,0,0,0,4.f,0xFFFFFFFF},{P_BASLA,1,1,0,0,5.3f,0xFF26D6E8}};     /* the last one: a place to use outside the missions, such as a shop counter */
static FILE* lg; static char dir[MAX_PATH]; static int opt_on=1,opt_dist=1,opt_name=1; static void* tx; static int ready;
#define BL 0xBA86F0
#define NBL 175
/* ---- drawing states: whatever is changed is put back --------------------------------------------------------------------------------------------- */
static void rs(int s,int v){ char* e=(char*)AT(DWORD,0xC97B24); (*(int(__cdecl**)(int,void*))((char*)e+0x20))(s,(void*)v); }
static int rg(int s){ int v=0; char* e=(char*)AT(DWORD,0xC97B24); (*(int(__cdecl**)(int,void*))((char*)e+0x24))(s,&v); return v; }
static const BYTE ST[]={1,2,6,8,9,10,11,12,14,20}; static int keep[sizeof ST];
static void st_in(int flat){ int i; for(i=0;i<sizeof ST;i++) keep[i]=rg(ST[i]); rs(1,0); rs(2,3); rs(6,!flat); rs(8,0); rs(9,6); rs(10,5); rs(11,6); rs(12,1); rs(14,0); rs(20,1); }
static void st_out(void){ int i; for(i=0;i<sizeof ST;i++) rs(ST[i],keep[i]); }
static DWORD al(DWORD c,float a){ if(a<0)a=0; if(a>1)a=1; return (c&0xFFFFFF)|((DWORD)((c>>24)*a+.5f)<<24); }
static DWORD mx(DWORD a,DWORD b,float t){ DWORD o=0; int i; for(i=0;i<32;i+=8) o|=(DWORD)(((a>>i)&255)*(1-t)+((b>>i)&255)*t+.5f)<<i; return o; }
static float ez(float t){ if(t<0)t=0; if(t>1)t=1; return 1-(1-t)*(1-t)*(1-t); }
static void load(void){
    char f[MAX_PATH]; int slot,ok=0; void* st; ready=-1; wsprintfA(f,"%stopalisr.dat",dir); slot=((int(__cdecl*)(const char*))0x731C80)("topalisr"); if(slot<0) goto out;
    st=((void*(__cdecl*)(int,int,const char*))0x7ECEF0)(2,1,f); if(!st) goto out; ok=((char(__cdecl*)(int,void*))0x731DD0)(slot,st); ((int(__cdecl*)(void*,void*))0x7ECE20)(st,0); if(!(ok&255)) goto out;
    ((void(__cdecl*)(int))0x731A00)(slot); ((void(__cdecl*)(void))0x7316A0)(); ((void(__cdecl*)(int))0x7319C0)(slot); ((void(__fastcall*)(void**,int,const char*))0x727270)(&tx,0,"tisr"); ((void(__cdecl*)(void))0x7316B0)(); if(tx) ready=1;
out: if(lg){ fprintf(lg,"pictures: slot %d ok %d tex %p -> %s\n",slot,ok&255,tx,ready==1?"ready":"FAILED, the game's own marks stay"); fflush(lg); } }
static int usable(void){ if(!opt_on) return 0; if(!ready) load(); return ready==1; }
/* ---- what a map dot stands for ------------------------------------------------------------------------------------------------------------------- */
static int kindof(int i){
    DWORD b=BL+0x28*i,c=AT(DWORD,b); int t=AT(BYTE,b+0x26)>>2&15; if(c==EKC) return K_EK; if(c==EKD) return K_EKD; if(t==5||(t==4&&AT(signed char,b+0x24)>0)) return K_BASLA; if(c==7) c=AT(BYTE,b+0x25)&8?2:0; if(c==5) c=0; if(c==6) c=2; if(c==4) c=8;
    if(t==1) return c==0?K_DARAC:c==8?K_HEDEF:K_ARAC; if(t==2) return c==0?K_DUSMAN:c==8?K_HEDEF:K_DOST; if(t==3||t==7) return c==0?K_DUSMAN:c==8?K_HEDEF:c==2?K_DOST:K_ESYA;
    return c==0?K_DUSMAN:c==1?K_ESYA:c==2?K_DOST:c==3?K_NOKTA:K_GIT; }
static int alive(int i){ return AT(BYTE,BL+0x28*i+0x25)&2; }
static int onmission(void){ return ((char(__cdecl*)(void))0x464D50)()!=0; }
/* ---- "this is ..." the first time a mark is met ----------------------------------------------------------------------------------------------------- */
static BYTE told[NK]; static int nmq[NK],nmn; static unsigned nm0;
static void meet(int k){ int i=k==K_EKD?K_EK:k; if(k==K_KAPI||k==K_NOKTA||k==K_YER||told[i]||!opt_name) return; told[i]=1; if(nmn<NK) nmq[nmn++]=i; if(nmn==1) nm0=TIME; }
/* ---- flat pictures ------------------------------------------------------------------------------------------------------------------------------------ */
typedef struct{float x,y,z,rhw;DWORD c;float u,v;}VX;
static void q2(void* ras,const PIC* p,float x0,float y0,float x1,float y1,DWORD c){
    VX v[6]; int i; static const char ix[6]={0,1,2,2,1,3}; for(i=0;i<6;i++){ int k=ix[i]; v[i].x=(k&1?x1:x0)-.5f; v[i].y=(k&2?y1:y0)-.5f; v[i].z=0; v[i].rhw=1; v[i].c=c; if(p){ v[i].u=(p->x+(k&1?p->w:0))/1024.f; v[i].v=(p->y+(k&2?p->h:0))/512.f; } else { v[i].u=(float)(k&1); v[i].v=(float)(k>>1); } }
    rs(1,(int)ras); (*(int(__cdecl**)(int,void*,int))((char*)AT(DWORD,0xC97B24)+0x30))(3,v,6); }
static int curi=-1; static unsigned born[NBL]; static WORD bcnt[NBL];
static void __cdecl dot(float x,float y,unsigned size,BYTE r,BYTE g,BYTE b,BYTE a,BYTE h){
    int i=curi,k; float u=SH/448.f,s,t; if(i<0||i>=NBL||!usable()){ ((void(__cdecl*)(float,float,unsigned,int,int,int,int,int))0x584070)(x,y,size,r,g,b,a,h); return; }
    if(AT(BYTE,0xBA67A1)){ x=x*SW/640; y=y*SH/448; ((void(__cdecl*)(float*,float*))0x583350)(&x,&y); }
    k=kindof(i); if(!AT(BYTE,0xBA67A1)) meet(k); if(bcnt[i]!=AT(WORD,BL+0x28*i+0x14)){ bcnt[i]=AT(WORD,BL+0x28*i+0x14); born[i]=TIME; }
    s=KD[k].r2*u; if(size>=3) s*=1.08f; if(AT(BYTE,0xBA67A1)) s*=1.35f; if(s<8.5f) s=8.5f; t=(TIME-born[i])*.001f; if(t<1.2f&&!AT(BYTE,0xBA67A1)) s*=1+.55f*(1-ez(t/1.2f)); st_in(1); q2(*(void**)tx,pc+KD[k].pic,x-s,y-s,x+s,y+s,al(0xFFFFFFFF,a/255.f));
    if(h<2){ const PIC* p=pc+(h?P_ASAGI:P_YUKARI); float w=s*.62f,hh=w*p->h/p->w,cy=h?y+s*.86f+hh*.7f:y-s*.86f-hh*.7f; q2(*(void**)tx,p,x-w,cy-hh,x+w,cy+hh,al(0xFFFFFFFF,a/255.f)); }
    st_out(); (void)r; (void)g; (void)b; }
static void __cdecl b_coord(int i,int spr){ int o=curi; curi=i; ((void(__cdecl*)(int,int))0x586D60)(i,spr); curi=o; }
static void __cdecl b_ent(int i,int spr){ int o=curi; curi=i; ((void(__cdecl*)(int,int))0x587000)(i,spr); curi=o; }
static void names(void){                                                    /* one at a time, beside the round map */
    float S=SH/1080.f,t,a,x,y,w,h; const PIC* p; int k; if(!nmn||AT(BYTE,0xBA67A1)) return; k=nmq[0]; t=(TIME-nm0)*.001f; if(t>3.6f||t<0){ memmove(nmq,nmq+1,sizeof(int)*(NK-1)); nmn--; nm0=TIME; return; } a=t<.25f?t/.25f:t>3.3f?(3.6f-t)/.3f:1;
    p=pc+(k==K_HEDEF?P_AD10:P_AD0+k); w=p->w*.90f*S; h=p->h*.90f*S; x=300*S-(1-ez(t/.35f))*40*S; y=768*S; st_in(1); q2(*(void**)tx,p,x,y,x+w,y+h,al(0xFFFFFFFF,a)); { float s=h*.55f,cx=x+23*S,cy=y+h*.5f; q2(*(void**)tx,pc+KD[k].pic,cx-s,cy-s,cx+s,cy+s,al(0xFFFFFFFF,a)); } st_out(); }
/* ---- marks in the world: collected while the game runs, drawn with its own lights -------------------------------------------------------------------------- */
typedef struct{float p[3],n[3];DWORD c;float u,v;}V3; static V3 v3[2400]; static WORD i3[7200]; static int nv,ni;
typedef struct{unsigned id; int k,spr,area; float p[3],r;}MK; static MK mk[96]; static int nmk;
typedef struct{unsigned id,t0,seen,tg; float x,y,z,r,h[21]; int full;}ME; static ME me[96];
static ME* mem(unsigned id,int k){ int i,o=0; unsigned key=id*31+k; for(i=0;i<96;i++){ if(me[i].seen&&me[i].id==key){ if(TIME-me[i].seen>700) me[i].t0=TIME; me[i].seen=TIME; return me+i; } if(me[i].seen<me[o].seen) o=i; } memset(me+o,0,sizeof(ME)); me[o].id=key; me[o].t0=me[o].seen=TIME?TIME:1; return me+o; }
static void put(unsigned id,int k,int spr,int area,const float* p,float r){
    int i; for(i=0;i<nmk;i++) if(mk[i].id==id&&mk[i].k==k){ if(r>mk[i].r) mk[i].r=r; return; } if(nmk>=96) return; mk[nmk].id=id; mk[nmk].k=k; mk[nmk].spr=spr; mk[nmk].area=area; memcpy(mk[nmk].p,p,12); mk[nmk].r=r; nmk++; if(k!=K_KAPI) meet(k); }
static void __cdecl set_blip(unsigned id,int type,float* p,float size,int r,int g,int b,int a,int per,float fr,int rot){   /* the start of a mission */
    int i=id&0xFFFF; if(!usable()||i>=NBL||type!=1){ ((void(__cdecl*)(unsigned,int,float*,float,int,int,int,int,int,float,int))0x725BA0)(id,type,p,size,r,g,b,a,per,fr,rot); return; } put(id,kindof(i),AT(signed char,BL+0x28*i+0x24),1,p,1.5f); }
static void __cdecl set_area(unsigned id,int type,float* p,float size,int r,int g,int b,int a,int per,float fr,int rot){   /* a place the mission waits at: its map dot tells what it is */
    int i,k=-1,spr=0; float best=4.5f; if(!usable()||type!=1){ ((void(__cdecl*)(unsigned,int,float*,float,int,int,int,int,int,float,int))0x725BA0)(id,type,p,size,r,g,b,a,per,fr,rot); return; }
    if(size>best) best=size; for(i=0;i<NBL;i++) if(alive(i)){ DWORD q=BL+0x28*i; int t=AT(BYTE,q+0x26)>>2&15; float d; if(t!=4&&t!=5) continue; d=(float)sqrt((AT(float,q+8)-p[0])*(AT(float,q+8)-p[0])+(AT(float,q+12)-p[1])*(AT(float,q+12)-p[1])); if(d<best){ best=d; k=kindof(i); spr=AT(signed char,q+0x24); } }
    if(onmission()){ if(k<0||k==K_NOKTA||k==K_DUSMAN||k==K_BASLA) k=K_GIT; } else if(k<0||k==K_NOKTA) k=K_YER; put(id,k,spr>0?spr:0,1,p,size); }
static void __cdecl cone_blip(unsigned id,float* p,float size,BYTE r,BYTE g,BYTE b,int a,int per,float fr,int type,int col){
    int i=id&0xFFFF; if(!usable()||i>=NBL){ ((void(__cdecl*)(unsigned,float*,float,int,int,int,int,int,float,int,int))0x726D40)(id,p,size,r,g,b,a,per,fr,type,col); return; } put(id,kindof(i),0,0,p,size); }
static void __cdecl cone_door(unsigned id,float* p,float size,BYTE r,BYTE g,BYTE b,int a,int per,float fr,int type,int col){
    if(!usable()){ ((void(__cdecl*)(unsigned,float*,float,int,int,int,int,int,float,int,int))0x726D40)(id,p,size,r,g,b,a,per,fr,type,col); return; } put(id,K_KAPI,0,0,p,size); }
static void* __cdecl gate(unsigned id,int type,void* p,float size,BYTE r,BYTE g,BYTE b,int a,int per,float fr,int rot,float x,float y,float z,int chk){   /* gates of a race: a place to go to, so gold and not red */
    if(opt_on&&r>150&&g<110&&b<110){ r=255; g=190; b=24; } return ((void*(__cdecl*)(unsigned,int,void*,float,int,int,int,int,int,float,int,float,float,float,int))0x725120)(id,type,p,size,r,g,b,a,per,fr,rot,x,y,z,chk); }
static float cam[3],fw[3],rt[3],up[3],vh; static float ppos[3]; static int hasp;
static int eye(void){
    char *c=(char*)AT(DWORD,0xC1703C),*f,*q; float l; if(!c||!(f=*(char**)(c+4))) return 0; memcpy(fw,f+0x50+32,12); memcpy(cam,f+0x50+48,12); vh=*(float*)(c+0x6C); if(vh<.01f) return 0; l=sqrtf(fw[0]*fw[0]+fw[1]*fw[1]+fw[2]*fw[2]); if(l<.5f) return 0; fw[0]/=l; fw[1]/=l; fw[2]/=l;
    l=sqrtf(fw[0]*fw[0]+fw[1]*fw[1]); if(l<.001f) return 0; rt[0]=fw[1]/l; rt[1]=-fw[0]/l; rt[2]=0; up[0]=rt[1]*fw[2]; up[1]=-rt[0]*fw[2]; up[2]=rt[0]*fw[1]-rt[1]*fw[0];
    q=((char*(__cdecl*)(int))0x56E210)(-1); hasp=0; if(q){ char* m=*(char**)(q+0x14); memcpy(ppos,m?m+0x30:q+4,12); hasp=1; } return 1; }
static void flush3(void* ras){ if(ni){ rs(1,(int)ras); if(((void*(__cdecl*)(void*,int,void*,int))0x7EF450)(v3,nv,0,ras?1:0)){ ((int(__cdecl*)(int,void*,int))0x7EF550)(3,i3,ni); ((int(__cdecl*)(void))0x7EF520)(); } } nv=ni=0; }
static int vtx(float x,float y,float z,DWORD c,float u,float v){ V3* o=v3+nv; o->p[0]=x; o->p[1]=y; o->p[2]=z; o->n[0]=o->n[1]=0; o->n[2]=1; o->c=c; o->u=u; o->v=v; return nv++; }
static void quad3(int a,int b,int c,int d){ WORD* i=i3+ni; i[0]=(WORD)a; i[1]=(WORD)b; i[2]=(WORD)c; i[3]=(WORD)c; i[4]=(WORD)b; i[5]=(WORD)d; ni+=6; }
/* a picture facing the camera: middle at p moved by (ox,oy) metres on the screen plane, half size w x h metres */
static void board(void* ras,const PIC* p,const float* at,float ox,float oy,float w,float h,DWORD c){
    int i,k; float u0=0,v0=0,u1=1,v1=1; if(p){ u0=p->x/1024.f; v0=p->y/512.f; u1=(p->x+p->w)/1024.f; v1=(p->y+p->h)/512.f; } nv=ni=0;
    for(k=0;k<4;k++){ float a=ox+(k&1?w:-w),b=oy+(k&2?-h:h),q[3]; for(i=0;i<3;i++) q[i]=at[i]+rt[i]*a+up[i]*b; vtx(q[0],q[1],q[2],c,k&1?u1:u0,k&2?v1:v0); } quad3(0,1,2,3); flush3(ras); }
#define NS 48
static float hat(const ME* m,float a){ float q=a/6.2831853f; int i; q=(q-floorf(q))*20; i=(int)q; if(i>19)i=19; q-=i; return m->h[i]*(1-q)+m->h[(i+1)%20]*q; }
static void ground(ME* m,const float* p,float r){                           /* how high the street is all around: asked rarely, it is slow */
    int i,miss=0; if(m->tg&&fabsf(m->x-p[0])<.05f&&fabsf(m->y-p[1])<.05f&&fabsf(m->z-p[2])<.3f&&fabsf(m->r-r)<.1f&&(m->full||TIME-m->tg<1500)) return; m->tg=TIME?TIME:1; m->x=p[0]; m->y=p[1]; m->z=p[2]; m->r=r;
    for(i=0;i<21;i++){ float a=i*.31415927f,x=p[0]+(i<20?cosf(a)*r*.93f:0),y=p[1]+(i<20?sinf(a)*r*.93f:0),z; char ok=0; void* e=0; z=((float(__cdecl*)(float,float,float,char*,void**))0x5696C0)(x,y,p[2]+1.4f,&ok,&e); if(!ok){ miss++; z=p[2]; } if(fabsf(z-p[2])>1.7f) z=p[2]; m->h[i]=z; } m->full=!miss; }
static void band(const ME* m,const float* p,float r0,float r1,float a0,float a1,float lift,DWORD c0,DWORD c1,int soft){       /* a strip lying on the street between two circles */
    int n=(int)(NS*(a1-a0)/6.2831853f+.99f),i,b; float u=pc[P_SERIT].x+8.f,v=pc[P_SERIT].y+.5f; if(n<2)n=2; if(nv+2*n+2>2400) return; b=nv; for(i=0;i<=n;i++){ float a=a0+(a1-a0)*i/n,c=cosf(a),s=sinf(a),z=hat(m,a)+lift; vtx(p[0]+c*r0,p[1]+s*r0,z,c0,u/1024,v/512); vtx(p[0]+c*r1,p[1]+s*r1,z,c1,u/1024,(v+63)/512); if(i) quad3(b+2*i-2,b+2*i-1,b+2*i,b+2*i+1); } (void)soft; }
static void place(const MK* q,float d,float a){                              /* the ring on the ground */
    ME* m=mem(q->id,q->k); float t=(TIME-m->t0)*.001f,g=ez(t/.45f),r=q->r,w,lift=.05f+d*.0012f,T=TIME*.001f; const float* p=q->p; DWORD c=KD[q->k].c,wh=mx(c,0xFFFFFFFF,.55f); int i,main_=KD[q->k].wall; void* R=*(void**)tx; if(r<.9f) r=.9f; if(r>14) r=14; ground(m,p,r); r*=.35f+.65f*g; a*=g; w=.055f+.022f*r+d*.0011f; nv=ni=0;
    if(main_){ int b; float H=(.55f+.22f*r)*g; const PIC* s=pc+P_DOLU; float u=(s->x+24)/1024.f,v=(s->y+24)/512.f; if(H>1.9f)H=1.9f;                                                                 /* wall of light, fading upwards */
        b=nv; vtx(p[0],p[1],m->h[20]+lift,al(c,.05f*a),u,v); for(i=0;i<=NS;i++){ float q_=i*6.2831853f/NS; vtx(p[0]+cosf(q_)*r,p[1]+sinf(q_)*r,hat(m,q_)+lift,al(c,.22f*a),u,v); if(i){ i3[ni++]=(WORD)b; i3[ni++]=(WORD)(b+i); i3[ni++]=(WORD)(b+i+1); } }
        for(i=0;i<=NS;i++){ float q_=i*6.2831853f/NS,z=hat(m,q_)+lift,cx=cosf(q_),sy=sinf(q_),vx=p[0]+cx*r-cam[0],vy=p[1]+sy*r-cam[1],f=fabsf(cx*vx+sy*vy)/(sqrtf(vx*vx+vy*vy)+.01f),k=a*(.10f+.90f*f*f);        /* thin where it is seen from the side, so it has no hard edges */
            b=nv; vtx(p[0]+cx*r,p[1]+sy*r,z,al(c,.50f*k),u,v); vtx(p[0]+cx*r,p[1]+sy*r,z+H*.40f,al(c,.17f*k),u,v); vtx(p[0]+cx*r,p[1]+sy*r,z+H,al(c,0),u,v); if(i){ quad3(b-3,b,b-2,b+1); quad3(b-2,b+1,b-1,b+2); } }
        band(m,p,r-w*2.1f,r+w*2.1f,0,6.2831853f,lift,al(0xFF140A24,.42f*a),al(0xFF140A24,.42f*a),1); band(m,p,r-w,r+w,0,6.2831853f,lift+.012f,al(wh,a),al(wh,a),1);
        for(i=0;i<5;i++){ float s0=T*.55f+i*1.2566371f; band(m,p,r*.74f-w*1.1f,r*.74f+w*1.1f,s0,s0+.78f,lift+.01f,al(c,.95f*a),al(c,.95f*a),1); }
        { float f=T*.62f; f-=floorf(f); band(m,p,r*(.98f-.80f*f)-w*.8f,r*(.98f-.80f*f)+w*.8f,0,6.2831853f,lift+.006f,al(wh,.75f*a*(1-f)),al(wh,.75f*a*(1-f)),1); }
    } else for(i=0;i<8;i++){ float s0=T*.35f+i*.7853982f; band(m,p,r-w*1.9f,r+w*1.9f,s0-.04f,s0+.50f,lift,al(0xFF140A24,.40f*a),al(0xFF140A24,.40f*a),1); band(m,p,r-w,r+w,s0,s0+.46f,lift+.012f,al(c,a),al(c,a),1); }          /* anything but the way of the story: a broken ring without a wall */
    flush3(R); }
static float textw(const char* s){ float w=0; for(;*s;s++){ int i=*s>='0'&&*s<='9'?P_G_0+*s-'0':*s=='m'?P_G_M:*s==','?P_G_V:*s=='k'?P_G_K:-1; w+=i<0?14:pc[i].adv; } return w; }
static void meters(const float* at,float oy,float u,float d,float a){        /* u: metres for one unit of the letters */
    char t[16]; const char* s=t; float x; if(d<995) wsprintfA(t,"%d m",(int)(d/5+.5f)*5); else wsprintfA(t,"%d,%d km",(int)(d/1000),(int)(d/100)%10); x=-textw(t)*.5f*u; for(;*s;s++){ int i=*s>='0'&&*s<='9'?P_G_0+*s-'0':*s=='m'?P_G_M:*s==','?P_G_V:*s=='k'?P_G_K:-1; const PIC* p; if(i<0){ x+=14*u; continue; } p=pc+i; board(*(void**)tx,p,at,x+p->adv*.5f*u,oy,p->w*.5f*u,p->h*.5f*u,al(0xFFFFFFFF,a)); x+=p->adv*u; } }
static void pin(const MK* q,float dep,float d){                              /* the picture above it */
    static const float WH[3]={.42f,.30f,.62f}; const PIC* p=pc+KD[q->k].pic; ME* m=mem(q->id,q->k); float t=(TIME-m->t0)*.001f,g=ez(t/.35f),px=SH/(2*vh*dep),S=SH/1080.f,h,a=1,at[3],hp,k=1,oy,bob=.07f*sinf(TIME*.0036f+(q->id&7)); void* ras=0; int far_,see,pass; float pd=9999;
    at[0]=q->p[0]; at[1]=q->p[1]; at[2]=q->p[2]+bob+(q->area?(q->r<2.6f?1.95f:2.7f)+(m->tg?m->h[20]-q->p[2]:0):0); if(hasp) pd=sqrtf((ppos[0]-q->p[0])*(ppos[0]-q->p[0])+(ppos[1]-q->p[1])*(ppos[1]-q->p[1])+(ppos[2]-q->p[2])*(ppos[2]-q->p[2]));
    h=q->area?WH[2]*.72f:q->k==K_KAPI?.34f:q->k==K_DARAC||q->k==K_ARAC?WH[0]:WH[1]+.02f*(q->r>1.5f); hp=h*px; { float lo=(q->k==K_KAPI?7:q->k==K_DUSMAN||q->k==K_EKD||q->k==K_DARAC?13:KD[q->k].dist?20:15)*S,hi=(q->area?46:34)*S; if(hp<lo) hp=lo; if(hp>hi) hp=hi; } h=hp/px*g; if(h<=0) return;
    if(d<2.6f) a*=(d-1.4f)/1.2f; if(a<=0) return; if(q->area&&pd<q->r+1.2f) a*=.35f; if(q->k==K_KAPI) a*=d>35?0:d>25?(35-d)/10:.92f; else if(q->k==K_BASLA||q->k==K_YER) a*=d>70?0:d>48?(70-d)/22:1; else if(!KD[q->k].through&&d>170) a*=d>230?0:(230-d)/60; if(a<=0) return;
    if(q->k==K_BASLA&&q->spr>0&&q->spr<64){ void* s=(void*)AT(DWORD,0xBAA250+4*q->spr); if(s){ ras=*(void**)s; p=0; h*=.92f; } }
    see=KD[q->k].through; far_=dep>110; if(far_&&see){ int i; k=110/dep; for(i=0;i<3;i++) at[i]=cam[i]+(at[i]-cam[i])*k; }           /* far places: same spot on the screen, but near enough not to be cut off */
    oy=KD[q->k].tail?h*1.42f:h*(q->k==K_KAPI?.9f:.95f);
    for(pass=see?0:1;pass<2;pass++){ float b=pass?a:far_?a:a*.42f; if(pass&&far_&&see) break; rs(6,pass); if(KD[q->k].tail){ const PIC* w=pc+P_KUYRUK; board(*(void**)tx,w,at,0,h*.36f*k,h*.40f*k,h*.40f*k*w->h/w->w,al(0xFFFFFFFF,b)); }
        if(ras) board(ras,0,at,0,oy*k,h*k,h*k,al(0xFFFFFFFF,b)); else board(*(void**)tx,p,at,0,oy*k,h*k,h*k*p->h/p->w,al(0xFFFFFFFF,b)); }
    if(opt_dist&&KD[q->k].dist&&pd>14&&pd<9000){ float u=20.f*S/48/px*k*1.28f; rs(6,0); meters(at,(oy+h)*k+26*u,u,pd,a*(pd<20?(pd-14)/6:1)); } rs(6,1); }
static void draw3(void){
    int i,j; float dp[96]; BYTE o[96]; if(!nmk) return; if(!usable()||!eye()){ nmk=0; return; }
    for(i=0;i<nmk;i++){ const float* p=mk[i].p; dp[i]=(p[0]-cam[0])*fw[0]+(p[1]-cam[1])*fw[1]+(p[2]-cam[2])*fw[2]; o[i]=(BYTE)i; } for(i=1;i<nmk;i++) for(j=i;j>0&&dp[o[j]]>dp[o[j-1]];j--){ BYTE t=o[j]; o[j]=o[j-1]; o[j-1]=t; }
    st_in(0); for(i=0;i<nmk;i++){ MK* q=mk+o[i]; float d=sqrtf((q->p[0]-cam[0])*(q->p[0]-cam[0])+(q->p[1]-cam[1])*(q->p[1]-cam[1])+(q->p[2]-cam[2])*(q->p[2]-cam[2])); if(q->area&&d<190&&dp[o[i]]>-q->r-2) place(q,d,d>130?(190-d)/60:1); }
    for(i=0;i<nmk;i++){ MK* q=mk+o[i]; float d=sqrtf((q->p[0]-cam[0])*(q->p[0]-cam[0])+(q->p[1]-cam[1])*(q->p[1]-cam[1])+(q->p[2]-cam[2])*(q->p[2]-cam[2])); if(dp[o[i]]>.6f) pin(q,dp[o[i]],d); } st_out(); nmk=0; }
static void __cdecl render3(void){ ((void(__cdecl*)(void))0x725040)(); draw3(); }
static void __cdecl markers3(void){ ((void(__cdecl*)(void))0x585BF0)(); if(usable()) names(); }
/* ---- putting it in place ---------------------------------------------------------------------------------------------------------------------------------- */
static int wr(DWORD a,const void* d,int n){ DWORD p; if(!VirtualProtect((void*)a,n,PAGE_EXECUTE_READWRITE,&p)) return 0; memcpy((void*)a,d,n); VirtualProtect((void*)a,n,p,&p); FlushInstructionCache(GetCurrentProcess(),(void*)a,n); return 1; }
static int readable(DWORD a){ MEMORY_BASIC_INFORMATION m; return VirtualQuery((void*)a,&m,sizeof m)&&m.State==MEM_COMMIT&&!(m.Protect&(PAGE_NOACCESS|PAGE_GUARD)); }
static DWORD target(DWORD a){ return readable(a)&&AT(BYTE,a)==0xE8?a+5+AT(DWORD,a+1):0; }
static const struct{DWORD at,to;void* f;BYTE must;}H[]={{0x588347,0x586D60,b_coord,1},{0x588411,0x586D60,b_coord,1},{0x58837C,0x587000,b_ent,1},{0x586FE0,0x584070,dot,1},{0x58736B,0x584070,dot,1},{0x58766E,0x584070,dot,1},{0x587B7C,0x584070,dot,1},
    {0x585CE4,0x725BA0,set_blip,1},{0x585F9A,0x726D40,cone_blip,1},{0x70CD1F,0x725BA0,set_area,1},{0x70CD6C,0x725BA0,set_area,1},{0x70CDBC,0x725BA0,set_area,1},{0x4845F8,0x725BA0,set_area,1},{0x15647FE,0x725BA0,set_area,0},{0x440F4E,0x726D40,cone_door,1},
    {0x725DEE,0x725120,gate,1},{0x725EF5,0x725120,gate,1},{0x725FCB,0x725120,gate,1},{0x726027,0x725120,gate,1},{0x726AE4,0x725040,render3,1},{0x58FCB8,0x585BF0,markers3,1}};
#define NH (sizeof H/sizeof*H)
static int install(void){ int i,bad=0; for(i=0;i<NH;i++) if(target(H[i].at)!=H[i].to&&H[i].must){ bad++; if(lg) fprintf(lg,"call %X goes to %X\n",H[i].at,target(H[i].at)); }
    if(!bad) for(i=0;i<NH;i++) if(target(H[i].at)==H[i].to){ DWORD r=(DWORD)H[i].f-H[i].at-5; wr(H[i].at+1,&r,4); } if(lg){ fprintf(lg,bad?"%d places differ, the game keeps its own marks\n":"active, places %d\n",bad?bad:(int)NH); fflush(lg); } return bad; }
#ifndef DENEME
BOOL WINAPI DllMain(HINSTANCE h,DWORD r,LPVOID x){
    if(r==DLL_PROCESS_ATTACH){ char f[MAX_PATH]; int n=GetModuleFileNameA(h,dir,MAX_PATH); while(n&&dir[n-1]!='\\') n--; dir[n]=0; wsprintfA(f,"%sTopalIsaret.log",dir); lg=fopen(f,"w"); wsprintfA(f,"%sTopalIsaret.ini",dir);
        opt_on=GetPrivateProfileIntA("Isaret","Acik",1,f); opt_dist=GetPrivateProfileIntA("Isaret","Mesafe",1,f); opt_name=GetPrivateProfileIntA("Isaret","Isimler",1,f); if(opt_on) install(); else if(lg){ fprintf(lg,"switched off in the ini\n"); fflush(lg); } }
    (void)x; return TRUE; }
#endif
