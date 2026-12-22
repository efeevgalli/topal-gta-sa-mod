/* Topal Silahlar for GTA San Andreas 1.0 US: how the new weapons sound, kick and hit, and how people answer a hit.
   The game's files stay as they are; every address is checked first and a part whose bytes look different switches itself off. */
#include <windows.h>
#include <stdio.h>
#include <stdlib.h>
#include "yay.c"
#include "silah.h"
#include "ciz.c"
#define AT(T,a) (*(volatile T*)(a))
#define PINFO (0xB7CD98+0x190*AT(BYTE,0xB7CD74))
#define PLAYER AT(char*,PINFO)
#define PF(p,o) (*(float*)((p)+(o)))
#define PD(p,o) (*(DWORD*)((p)+(o)))
#define PB(p,o) (*(BYTE*)((p)+(o)))
#define ISPED(e) ((e)&&(PB(e,0x36)&7)==3)
static FILE* lg; static char dir[MAX_PATH]; static int opt_on=1,o_ses=1,o_kam=100,o_isr=1,o_yon=1,o_yaz=1,o_ad=1,o_dur=1,o_kem=100,o_tok=1,o_kac=1,o_iz=1,o_isik=1,o_vses=100,o_denge=1,o_guc=100,o_menz=100,o_dbn=1;
static DWORD oldScripts,oldHud,oldBones,oldTraces; static unsigned now; static float fdt;
static void note(const char* f,...){ va_list a; if(!lg) return; va_start(a,f); vfprintf(lg,f,a); va_end(a); fflush(lg); }
static int wr(DWORD a,const void* d,int n){ DWORD p; if(!VirtualProtect((void*)a,n,PAGE_EXECUTE_READWRITE,&p)) return 0; memcpy((void*)a,d,n); VirtualProtect((void*)a,n,p,&p); FlushInstructionCache(GetCurrentProcess(),(void*)a,n); return 1; }
static DWORD target_of(DWORD a){ return AT(BYTE,a)==0xE8?a+5+AT(DWORD,a+1):0; }
static void recall(DWORD a,void* f){ DWORD d=(DWORD)f-a-5; wr(a+1,&d,4); }                      /* an existing call goes to us instead */
static void* detour(DWORD a,const BYTE* first,int n,void* f){                                  /* first n bytes are moved aside; they do not depend on where they stand */
    static BYTE* mem; static int used; BYTE j[16],*t; int i; if(memcmp((void*)a,first,n)) return 0; if(!mem){ mem=VirtualAlloc(0,4096,MEM_COMMIT|MEM_RESERVE,PAGE_EXECUTE_READWRITE); if(!mem) return 0; }
    t=mem+used; used+=32; memcpy(t,first,n); t[n]=0xE9; *(DWORD*)(t+n+1)=a+n-(DWORD)(t+n)-5; j[0]=0xE9; *(DWORD*)(j+1)=(DWORD)f-a-5; for(i=5;i<n;i++) j[i]=0x90; return wr(a,j,n)?t:0; }
/* ---- one script command from C ---------------------------------------------------------------------------------------------- */
static struct{BYTE b[0x200];}S; static BYTE code[8][96]; static int slot;
static void op(int id,const char* f,...){
    BYTE *c=code[slot++&7],*p=c; va_list a; const char* q; memset(c,0,96); *(WORD*)p=(WORD)id; p+=2; va_start(a,f); for(q=f;*q;q++) if(*q=='i'){ *p++=1; *(int*)p=va_arg(a,int); p+=4; } else { *p++=6; *(float*)p=(float)va_arg(a,double); p+=4; } va_end(a);
    *(BYTE**)(S.b+0x10)=c; *(BYTE**)(S.b+0x14)=c; S.b[0xC4]=1; S.b[0xC5]=0; S.b[0xC6]=0; *(WORD*)(S.b+0xD0)=0; S.b[0xD2]=0; S.b[0xDC]=0; S.b[0xC9]=0xFF; ((char(__fastcall*)(void*,int))0x469EB0)(S.b,0); }
static int href(char* p){ DWORD q=AT(DWORD,0xB74490); int i; if(!q||!p||p<*(char**)q) return 0; i=(p-*(char**)q)/0x7C4; if(i>=*(int*)(q+8)||(p-*(char**)q)%0x7C4) return 0; if(((BYTE*)*(DWORD*)(q+4))[i]&0x80) return 0; return i<<8|((BYTE*)*(DWORD*)(q+4))[i]; }
static void pos(char* p,float* o){ char* m=*(char**)(p+0x14); memcpy(o,m?m+0x30:p+4,12); }
static void fwd(char* p,float* f,float* l){ char* m=*(char**)(p+0x14); if(m) memcpy(f,m+0x10,12); else { float h=PF(p,0x10); f[0]=-sinf(h); f[1]=cosf(h); } f[2]=0; if(norm3(f)==0) f[1]=1; l[0]=-f[1]; l[1]=f[0]; l[2]=0; }
static int wtype(char* p){ return *(int*)(p+0x5A0+0x1C**(char*)(p+0x718)); }
/* ---- bones ------------------------------------------------------------------------------------------------------------------- */
#define NRP 32
static RP rps[NRP]; typedef struct{char* mt; int ix[NJ],cx[NJ],hip,sp1; BYTE* fr; int st,qo;}SK;
static int skel(char* e,SK* s){
    char *h,*an; DWORD fn; int j; if(!*(char**)(e+0x18)) return 0; h=((char*(__cdecl*)(void*))0x734A40)(*(char**)(e+0x18)); if(!h) return 0; an=*(char**)(h+0x20); s->mt=*(char**)(h+8); if(!an||!s->mt) return 0; fn=*(DWORD*)(an+0x3C); s->st=*(int*)(an+0x24); if(fn==0x4D5FA0) s->qo=0; else if(fn==0x7C5B80) s->qo=8; else return 0; s->fr=(BYTE*)an+0x4C;
    #define IDX(b) ((int(__cdecl*)(void*,int))0x7C51A0)(h,b)
    for(j=0;j<NJ;j++){ s->ix[j]=IDX(JB[j]); s->cx[j]=JC[j]>=0?IDX(JC[j]):-1; if(s->ix[j]<0||s->ix[j]>63) return 0; } s->hip=IDX(1); return s->hip>=0; }
static void getbn(const SK* s,BN* b,BN* c){ int j,r; for(j=0;j<NJ;j++){ const float* m=(float*)(s->mt+64*s->ix[j]); for(r=0;r<3;r++) memcpy(b[j].r[r],m+4*r,12); memcpy(b[j].p,m+12,12); if(s->cx[j]>=0&&s->cx[j]<64) memcpy(c[j].p,s->mt+64*s->cx[j]+48,12); else memset(c[j].p,0,12); } }
static void rp_clear(RP* r){ if(r->p&&r->tacc&&href(r->p)&&PB(r->p,0x71A)==r->acc1) PB(r->p,0x71A)=r->acc0; memset(r,0,sizeof*r); }
static RP* rp_get(char* p,int make){ int i,o=-1; unsigned ot=0xFFFFFFFF; for(i=0;i<NRP;i++) if(rps[i].p==p){ if(now-rps[i].used>900){ rp_clear(&rps[i]); rps[i].p=make?p:0; rps[i].used=now; return make?&rps[i]:0; } return &rps[i]; }
    if(!make) return 0; for(i=0;i<NRP;i++){ if(!rps[i].p){ o=i; break; } if(rps[i].used<ot){ ot=rps[i].used; o=i; } } rp_clear(&rps[o]); rps[o].p=p; rps[o].used=now; return &rps[o]; }
static void bones_run(char* e,RP* r,DWORD old){
    SK s; BN b[NJ],c[NJ]; float q[NJ][4],f[3],l[3],dt,T[3],*tp=0; int j; if(!skel(e,&s)){ ((void(__fastcall*)(void*,int))old)(e,0); return; }
    #define FQ(j) ((float*)(s.fr+s.st*s.ix[j]+s.qo))
    for(j=0;j<NJ;j++){ if(r->wrote&&!memcmp(FQ(j),r->out[j],16)) memcpy(FQ(j),r->base[j],16); else memcpy(r->base[j],FQ(j),16); }      /* the game does not move far people every frame: then take our own turn off first */
    ((void(__fastcall*)(void*,int))old)(e,0); getbn(&s,b,c); fwd(e,f,l); dt=r->t?(now-r->t)*.001f:0; if(dt>.05f) dt=.05f; r->t=now; r->used=now;
    if(PF(e,0x540)<=0&&!r->dead){ r->dead=1; r->td=now; } if(r->dead&&PF(e,0x540)>0) r->dead=0;
    if(dt>0){ if(r->dead&&now-r->td<4000) yay_fall(r,b,c,(float*)(s.mt+64*s.hip+48),dt); yay_step(r,dt); }
    if(r->w1){ float w=0; if(now<r->w1){ w=(int)(now-r->w0)/280.f; if(w>1)w=1; if(w<0)w=0; if((r->w1-now)/350.f<w) w=(r->w1-now)/350.f; } r->ww=w*w*(3-2*w); if(now<r->w1&&r->ww>0){ int k,id=((int(__cdecl*)(void*,int))0x7C51A0)(((char*(__cdecl*)(void*))0x734A40)(*(char**)(e+0x18)),r->wb); if(id>=0&&id<64){ float* m=(float*)(s.mt+64*id); for(k=0;k<3;k++) T[k]=m[12+k]+m[k]*r->wl[0]+m[4+k]*r->wl[1]+m[8+k]*r->wl[2]; tp=T; } } }
    { float sp=sqrtf(PF(e,0x44)*PF(e,0x44)+PF(e,0x48)*PF(e,0x48)); yay_pose(r,b,c,f,l,sp,tp,q); } for(j=0;j<NJ;j++){ yay_local(&b[j],q[j],r->base[j],r->out[j]); memcpy(FQ(j),r->out[j],16); } r->wrote=1;
    ((void(__fastcall*)(void*,int))old)(e,0); }
static void __fastcall onBones(char* e,int dx){
    RP* r; (void)dx; if(!opt_on||!o_kem||!(r=rp_get(e,0))){ ((void(__fastcall*)(void*,int))oldBones)(e,0); return; }
    if((PD(e,0x46C)&0x100)||(yay_quiet(r)&&(!r->dead||now-r->td>4000)&&now>r->w1&&now-r->tfall>4000&&!r->tacc)){ SK s; int j; if(r->wrote&&skel(e,&s)) for(j=0;j<NJ;j++) if(!memcmp(FQ(j),r->out[j],16)) memcpy(FQ(j),r->base[j],16); rp_clear(r); ((void(__fastcall*)(void*,int))oldBones)(e,0); return; }
    bones_run(e,r,oldBones); }
/* ---- sound -------------------------------------------------------------------------------------------------------------------- */
static void* fire_ent; static unsigned ltick;
static int bank_ok(void){ DWORD l=AT(DWORD,0xB5F8B8+0xD98); return l&&AT(BYTE,l+0x14)&&AT(DWORD,l)&&AT(short,AT(DWORD,l)+5*0x12D4+0x10)==143; }
static void hitsnd(int id,float db,float sp){
    static BYTE snd[0x80]; DWORD h; float k; if(!o_ses||o_vses<=0||!fire_ent||!bank_ok()) return; h=AT(DWORD,AT(DWORD,0xB5F8B8+0xD98))+5*0x12D4+0x14+12*id; AT(int,h+4)=-1;       /* played once: the old sound in this place was a loop */
    k=o_vses/100.f; db+=20*log10f(k>2?2:k); *(DWORD*)(snd+8)=0;
    ((void(__fastcall*)(void*,int,int,int,void*,float,float,float,float,float,float,float,int,int,int,int))0x4EFE50)(snd,0,5,id,fire_ent,0,1.f,0,db,1.f,sp,1.f,0,0,0,0); *(WORD*)(snd+0x56)=0x150B; ((void*(__fastcall*)(void*,int,void*))0x4EFB10)((void*)0xB62CB0,0,snd); }
/* ---- the jet pack: three loops of its own. The game asks for sounds by number; the numbers 120-122 of the weapon bank do not exist there, for them we hand over our own.
   Nothing else in the game uses them, so planes, flames and menus keep what they had. */
static short* jpcm[3]; static int jlen[3],jhz[3],o_jet=1; static DWORD oldBuf;
static void* __fastcall onBuf(char* l,int e,int id,int sl,DWORD* size,WORD* hz){
    int k=(id&0xFFFF)-120; (void)e; if((short)sl==5&&k>=0&&k<3&&jpcm[k]&&l&&l[0x14]&&*(DWORD*)l){ char* h=*(char**)l+5*0x12D4+0x14+12*(k+120); *(int*)(h+4)=0; *(WORD*)(h+8)=(WORD)jhz[k]; *(short*)(h+10)=0; *size=jlen[k]; *hz=(WORD)jhz[k]; return jpcm[k]; }
    return ((void*(__fastcall*)(char*,int,int,int,DWORD*,WORD*))oldBuf)(l,0,id,sl,size,hz); }
static int jet_on(void){
    static const struct{DWORD a;BYTE o,n;}J[]={{0x4E295D,0x1A,120},{0x4E2965,0x13,5},{0x4E29D0,0x0A,121},{0x4E29D5,5,5},{0x4E2A40,0,122},{0x4E2A45,0,5}}; static const float V0[12]={-100,-17,.56f,.56f,-100,-15,1,.93f,2,11,.4f,.71f},V[12]={-60,-19,.95f,.95f,-60,-11,1,.93f,-19.5f,-15,.78f,1.22f};
    char f[MAX_PATH]; FILE* q; DWORD h[8]; int i,ok=0; for(i=0;i<6;i++) if(AT(BYTE,J[i].a)!=0x6A||AT(BYTE,J[i].a+1)!=J[i].o) return -1; if(memcmp((void*)0x8AE5F0,V0,48)||target_of(0x4D86F8)<0x401000) return -2;
    wsprintfA(f,"%stopaljet.dat",dir); q=fopen(f,"rb"); if(!q) return 0; if(fread(h,4,8,q)==8&&h[0]==0x54454A54&&h[1]==3) for(ok=1,i=0;i<3;i++){ jhz[i]=h[2+2*i]; jlen[i]=h[3+2*i]; if(jhz[i]<8000||jhz[i]>48000||jlen[i]<24000||jlen[i]>2000000||(jlen[i]&1)||!(jpcm[i]=malloc(jlen[i]))||fread(jpcm[i],1,jlen[i],q)!=(size_t)jlen[i]){ ok=0; break; } }
    fclose(q); if(!ok) return -3; oldBuf=target_of(0x4D86F8); recall(0x4D86F8,onBuf); for(i=0;i<6;i++) wr(J[i].a+1,&J[i].n,1); wr(0x8AE5F0,V,48); return 1; }
/* the glow of the nozzles on the wearer and on what is near: cyan while idling, violet and gold under thrust */
static void light(const float* p,unsigned c,float rad,float k);
static void jet_light(char* p){
    char *in=*(char**)(p+0x47C),*t,*m=*(char**)(p+0x14); float v[3],k; static float th; int i; if(!in||*(char**)in!=p||!m||PF(p,0x540)<=0||!(t=((char*(__fastcall*)(void*))0x601110)(in))||t[8]){ th=0; return; }
    th+=((t[0xE]?1.f:0.f)-th)*(1-expf(-fdt*9)); for(i=0;i<3;i++) v[i]=PF(m,0x30+4*i)-.32f*PF(m,0x10+4*i)-.55f*PF(m,0x20+4*i); k=.86f+.14f*sinf(now*.071f)*sinf(now*.043f+1); light(v,th>.5f?0xFFB070FF:0xFF60D8FF,2.6f+3.4f*th,(.30f+.55f*th)*k); }
/* ---- camera -------------------------------------------------------------------------------------------------------------------- */
static struct{float a,va,b,vb,oa,ob;}KC; static float shk;
static char* cam(void){ return (char*)0xB6F028+0x174+0x238*AT(BYTE,0xB6F081); }
static int aiming(void){ int m=*(WORD*)(cam()+0xC); return m==53||m==55||m==65||m==7||m==34||m==51; }
static void kick(float up,float side){ float k=o_kam/100.f*.0174533f*46; KC.va+=up*k; KC.vb+=side*k; }
static void kick_run(float dt){
    char* c=cam(); int i,n=(int)(dt/.004f)+1; float h=dt/n,da,db; if(dt<=0) return; for(i=0;i<n;i++){ KC.va+=(-21*21*KC.a-2*.85f*21*KC.va)*h; KC.a+=KC.va*h; KC.vb+=(-21*21*KC.b-2*.85f*21*KC.vb)*h; KC.b+=KC.vb*h; }
    if(KC.a>.10f){ KC.a=.10f; if(KC.va>0) KC.va=0; } if(aiming()){ da=KC.a-KC.oa; db=KC.b-KC.ob; if(fabsf(da)+fabsf(db)>1e-7f){ PF(c,0xAC)+=da; PF(c,0xBC)+=db; } } KC.oa=KC.a; KC.ob=KC.b; if(shk>0){ if(o_kam) ((void(__cdecl*)(void*,float))0x50A970)((void*)0xB6F028,shk*(o_kam>150?1.5f:o_kam/100.f)); shk=0; } }
/* ---- light of the muzzle, tracers ---------------------------------------------------------------------------------------------------------- */
typedef struct{float p[3];unsigned c,t1;float rad;}FL; static FL fl[6]; static int nfl;
static void light(const float* p,unsigned c,float rad,float k){ ((void(__cdecl*)(int,float,float,float,float,float,float,float,float,float,float,int,int,void*))0x7000E0)(0,p[0],p[1],p[2],0,0,0,rad,(c>>16&255)/255.f*k,(c>>8&255)/255.f*k,(c&255)/255.f*k,0,0,0); }
static int muzzle(char* p,int t,float* o){ DWORD i; int sk; if(!ISPED(p)||t<22||t>38||!*(char**)(p+0x18)) return 0; sk=((int(__fastcall*)(void*,int))0x5E6580)(p,0); i=((DWORD(__cdecl*)(int,int))0x743C60)(t,sk); memcpy(o,(void*)(i+0x24),12); ((void(__fastcall*)(void*,int,float*,int,int))0x5E4280)(p,0,o,24,0); return 1; }
typedef struct{float a[3],b[3],len; unsigned t0,c; float w,sp; int beam;}IZ; static IZ iz[64]; static int niz;
static struct{char *by,*v; int wep; float d[3],h[3]; int has;}CB;                                                /* the bullet that is on its way right now */
static void add_iz(const float* s,const float* e,int wep,char* own){
    IZ* z=&iz[niz++&63]; const WD* w=&wd[wep>=22&&wep<=38?wep:22]; float m[3],d[3]; int i; if(wep==37||wep==41||wep==42) return; memcpy(z->a,s,12); if(muzzle(own,wep,m)){ for(i=0;i<3;i++) d[i]=m[i]-s[i]; if(dot3(d,d)<9) memcpy(z->a,m,12); } memcpy(z->b,e,12); for(i=0;i<3;i++) d[i]=e[i]-z->a[i]; z->len=sqrtf(dot3(d,d)); if(!(z->len>.8f&&z->len<700)){ z->len=0; return; }
    z->t0=now; z->c=w->col?w->col:0xFFFFD23C; if(own&&own!=PLAYER&&ISPED(own)&&*(char**)(own+0x71C)==PLAYER) z->c=0xFFFF5038; z->w=(w->tw>0?w->tw:1.8f)*.01f; z->sp=w->ts>0?w->ts:260; z->beam=wep==34||wep==33||wep==24; if(wep==23) z->w*=.6f; }
static void __cdecl onTrace(float* s,float* e,int wep,char* own){ add_iz(s,e,wep,own); }
static void __cdecl onCarTrace(float* s,float* e,float r,int life,int tr){ (void)r; (void)life; (void)tr; add_iz(s,e,31,0); }
typedef struct{float p[3],n[3];DWORD c;float u,v;}V3; static V3 v3[64*12]; static WORD i3[64*24];
static int ribbon(int n,const float* a,const float* b,const float* cp,float w,unsigned ca,unsigned cb){
    float d[3],e[3],s[3]; int i,k; V3* v=v3+n*6; static const BYTE I[12]={0,1,3,1,4,3,1,2,4,2,5,4}; for(i=0;i<3;i++){ d[i]=b[i]-a[i]; e[i]=a[i]-cp[i]; } cross3(d,e,s); if(norm3(s)==0) return n;
    for(k=0;k<6;k++){ const float* q=k<3?a:b; float o=(k%3-1)*w; for(i=0;i<3;i++){ v[k].p[i]=q[i]+s[i]*o; v[k].n[i]=0; } v[k].c=k%3==1?(k<3?ca:cb):((k<3?ca:cb)&0xFFFFFF); v[k].u=v[k].v=0; } for(k=0;k<12;k++) i3[n*12+k]=(WORD)(n*6+I[k]); return n+1; }
static int iz_build(const float* cp){
    int i,k,n=0; for(i=0;i<64&&n<126;i++){ IZ* z=&iz[i]; float t,h,q,a[3],b[3],tail,al_; if(z->len<=0) continue; t=(now-z->t0)*.001f; if(t>4||now<z->t0){ z->len=0; continue; } h=t*z->sp+3; tail=z->beam?14:7; if(tail>z->len*.6f) tail=z->len*.6f; q=h-tail; if(q<0)q=0;
        if(q>=z->len&&(!z->beam||t-z->len/z->sp>.45f)){ z->len=0; continue; } if(h>z->len) h=z->len;
        if(z->beam){ float al2=1-(t-(z->len/z->sp))/.45f,e=h/z->len; if(al2>1)al2=1; if(al2<0)al2=0; for(k=0;k<3;k++) b[k]=z->a[k]+(z->b[k]-z->a[k])*e; n=ribbon(n,z->a,b,cp,z->w*1.6f+t*.05f,al(z->c,.10f*al2),al(z->c,.30f*al2)); }
        if(q<h){ for(k=0;k<3;k++){ a[k]=z->a[k]+(z->b[k]-z->a[k])*q/z->len; b[k]=z->a[k]+(z->b[k]-z->a[k])*h/z->len; } { float dx[3]; for(k=0;k<3;k++) dx[k]=b[k]-cp[k]; al_=sqrtf(dot3(dx,dx)); al_=1+al_*.022f; if(al_>3.2f) al_=3.2f; } n=ribbon(n,a,b,cp,z->w*2.4f*al_,al(z->c,0),al(z->c,.85f)); if(n<127) n=ribbon(n,a,b,cp,z->w*.8f*al_,al(0xFFFFFFFF,0),al(mx(z->c,0xFFFFFFFF,.75f),.95f)); } } return n; }
static void rs(int s,int v){ void* e=AT(void*,0xC97B24); (*(int(__cdecl**)(int,void*))((char*)e+0x20))(s,(void*)v); }
static void gore_draw(void);
static void __cdecl onTraces(void){
    float* m; int n; ((void(__cdecl*)(void))oldTraces)(); if(!opt_on) return; gore_draw(); if(!o_iz) return; m=AT(float*,0xB6F03C); if(!m) return; n=iz_build(m+12); if(!n) return; rs(8,0); rs(10,5); rs(11,2); rs(20,1); rs(12,1); rs(1,0);
    if(((void*(__cdecl*)(void*,int,void*,int))0x7EF450)(v3,n*6,0,0x10)){ ((int(__cdecl*)(int,void*,int))0x7EF550)(3,i3,n*12); ((int(__cdecl*)(void))0x7EF520)(); } rs(8,1); rs(10,5); rs(11,6); rs(20,2); }
/* ---- a shot -------------------------------------------------------------------------------------------------------------------- */
static void shot(char* p,int t){
    const WD* w; float m[3],f[3],l[3]; RP* r; SK s; BN b[NJ],c[NJ]; if(!opt_on||!ISPED(p)||t<22||t>38) return; w=&wd[t]; if(w->rec<=0) return;
    if(o_isik&&t!=23&&t!=37&&muzzle(p,t,m)){ FL* x=&fl[nfl++%6]; memcpy(x->p,m,12); x->c=mx(w->col,0xFFFFE0B0,.35f); x->t1=now+55; x->rad=4.5f+2.5f*w->pw; light(x->p,x->c,x->rad,.75f); }
    if(o_kem&&!(PD(p,0x46C)&0x100)&&(r=rp_get(p,1))&&skel(p,&s)){ getbn(&s,b,c); fwd(p,f,l); { float g=(int)(now-r->ls)/220.f; if(!r->ls||g>1) g=1; if(g<.13f) g=.13f; r->ls=now; yay_recoil(r,b,c,f,w->rec*o_kem/100.f*(p==PLAYER?.85f:1),w->two,g); } }
    if(p==PLAYER){ kick(w->kick,w->kick*(rnd01()-.5f)*.75f); if(w->shake>shk) shk=w->shake; } }
static void __fastcall onFire(BYTE* self,int dx,int t,char* p,int ev){
    int i; (void)dx; if(p&&p==PLAYER) fire_ent=self; shot(p,t); if(o_ses&&p) for(i=0;i<(int)(sizeof FS/sizeof*FS);i++) if(FS[i].t==t){ const short* s=FS[i].s; ((void(__fastcall*)(void*,int,char*,int,int,int,int,int,int,float,float,float))0x503CE0)(self,0,p,s[0],s[1],s[2],s[3],s[4],ev,FS[i].db,1.f,1.f); return; }
    ((void(__fastcall*)(void*,int,int,char*,int))0x504F80)(self,0,t,p,ev); }
/* ---- a hit ---------------------------------------------------------------------------------------------------------------------- */
#include "kan.c"
static void* oldImpact; static void* oldDamage; static DWORD oldAlive;
static MARK mark; static YAZ yaz[3]; static YON yon[6]; static int nyon; static float mpos[3]; static DWORD stop_t; static float stop_k; static int kills; static unsigned lkill;
static struct{int h; unsigned t;}flee[4];
static float strength(int wep);
static void __fastcall onImpact(int* w,int dx,char* own,char* vic,float* s,float* e,float* col,int ah){
    char keep[sizeof CB]; int i; short *dm=0,d0=0; (void)dx; memcpy(keep,&CB,sizeof CB); CB.by=own; CB.v=vic; CB.wep=*w; for(i=0;i<3;i++) CB.d[i]=e[i]-s[i]; CB.has=norm3(CB.d)>0; memcpy(CB.h,col?col:e,12); if(own&&own==PLAYER&&vic&&(PB(vic,0x36)&7)==2&&*w>=22&&*w<=38){ float k=strength(*w); if(k!=1){ dm=(short*)(((DWORD(__cdecl*)(int,int))0x743C60)(*w,((int(__fastcall*)(void*,int))0x5E6580)(own,0))+0x22); d0=*dm; *dm=(short)(d0*k+.5f); if(d0>0&&*dm<1) *dm=1; } }
    ((void(__fastcall*)(int*,int,char*,char*,float*,float*,float*,int))oldImpact)(w,0,own,vic,s,e,col,ah); if(dm) *dm=d0; memcpy(&CB,keep,sizeof CB); }
static int can_fall(char* p){ return ISPED(p)&&PD(p,0x598)>1&&PF(p,0x540)>0&&!(PD(p,0x478)&4)&&!(PD(p,0x46C)&0x4000100)&&(PD(p,0x46C)&3)&&!PD(p,0xFC); }
/* the game has just chosen how a living person answers (a short jerk). A hit in the leg or a heavy round takes them off their feet, with the game's own fall */
static void __fastcall onAlive(char* ev,int dx,char* p,int fl_){
    int a,t=*(int*)(ev+0x1C),pc=*(int*)(ev+0x20); float ch=0,sp; RP* r; (void)dx; ((void(__fastcall*)(char*,int,char*,int))oldAlive)(ev,0,p,fl_); if(!opt_on||!o_tok||t<22||t>38||t==37||!can_fall(p)) return;
    a=*(int*)(ev+0x2C); if((ev[0x25]&2)||a==0xBF||a==0xC0||(a>=0x18&&a<=0x1F)||a==0x24||a==0x27) return; r=rp_get(p,1); if(!r||(r->tfall&&now-r->tfall<4200)) return;
    sp=sqrtf(PF(p,0x44)*PF(p,0x44)+PF(p,0x48)*PF(p,0x48)); if(pc==7||pc==8){ ch=.09f+.20f*wd[t].pw; if(sp>.05f) ch+=.18f; } else if(wd[t].pw>=1.5f) ch=pc==9?.6f:.28f; if(PB(p,0x484)==2) ch*=.6f; if(rnd01()>=ch) return;
    r->tfall=now; ev[0x25]|=2; *(int*)(ev+0x28)=0; *(int*)(ev+0x2C)=0x18+((pc==7||pc==8)&&sp>.05f?2:(BYTE)ev[0x24]&3); }
static void push(char* p,const float* d,float k,float up){ PD(p,0x46C)&=~3u; ((void(__fastcall*)(char*,int,float,float,float))0x5429F0)(p,0,d[0]*k,d[1]*k,up); }
static void say(int row,const char* s,unsigned c){ lstrcpynA(yaz[row].s,s,40); yaz[row].c=c; yaz[row].t0=now; }
static void hold(char* e,RP* r,const float* hp,int piece,int kill){                     /* the left hand goes to the wound */
    int t=wtype(e),i,id; float v[3],n; char* h; float* m; if(piece==5||piece==7||piece==8||!hp) return; if(!kill&&!(t<=15||t==22||t==23||t==24||t==28||t==32)) return; if(rnd01()>(kill?.75f:.40f+.55f*r->hun)) return;
    h=((char*(__cdecl*)(void*))0x734A40)(*(char**)(e+0x18)); if(!h) return; r->wb=piece==6?22:piece==9?4:3; id=((int(__cdecl*)(void*,int))0x7C51A0)(h,r->wb); if(id<0||id>63) return; m=(float*)(*(char**)(h+8)+64*id); for(i=0;i<3;i++) v[i]=hp[i]-m[12+i]; n=sqrtf(dot3(v,v)); if(n>(piece==3||piece==4?.24f:.15f)) for(i=0;i<3;i++) v[i]*=(piece==3||piece==4?.24f:.15f)/n;
    for(i=0;i<3;i++) r->wl[i]=dot3(v,m+4*i); if(now>=r->w1||!r->w1) r->w0=now+60; r->w1=now+(kill?2600:1500+(int)(900*rnd01())); }
static void react(char* v,char* by,int wep,int piece,float h0,float a0){
    float h1=PF(v,0x540),a1=PF(v,0x548),d[3]={0,0,0},hp[3],P,*ph=0; int me=by&&by==PLAYER,pl=v==PLAYER,kill=h0>0&&h1<=0,gun=wep>=22&&wep<=38&&wep!=37,melee=wep>=0&&wep<=15,i,hurt_=h1<h0||a1<a0; const WD* w; RP* r; SK s;
    if(wep<0||wep>=TIP) return; w=&wd[wep]; P=w->pw; if(CB.has&&CB.v==v&&CB.wep==wep){ memcpy(d,CB.d,12); memcpy(hp,CB.h,12); ph=hp; } else { float a[3],b[3]; if(by){ pos(v,a); pos(by,b); for(i=0;i<3;i++) d[i]=a[i]-b[i]; d[2]*=.3f; if(wep==51){ d[0]=PF(v,0x44); d[1]=PF(v,0x48); d[2]=PF(v,0x4C); } } if(norm3(d)==0) P*=.4f; }
    if(!pl&&(h1<h0||kill)) gore_hit(v,wep,piece,d,ph,w->pw,kill); if(!hurt_&&!kill) P*=.5f;
    if(o_kem&&P>0&&h0>0&&!(PD(v,0x46C)&0x100)&&skel(v,&s)&&(r=rp_get(v,1))){ BN b[NJ],c[NJ]; float hh[3]; getbn(&s,b,c); if(!ph&&melee&&by){ for(i=0;i<3;i++) hh[i]=b[piece==9?J_HD:J_SP1].p[i]-d[i]*.15f+(i<2?(rnd01()-.5f)*.25f:0); }
        if(a1<a0&&h1>=h0) P*=.7f; yay_hit(r,b,c,piece,d,ph?ph:(melee&&by)?hh:0,P*(kill?1.45f:1)*(pl?.55f:1)*o_kem/100.f); if(!pl&&(hurt_||kill)&&(gun||wep==4||wep==8)) hold(v,r,ph,piece,kill);
        if(!pl&&!kill&&gun&&PB(v,0x484)!=0&&(piece==5||piece==6||w->pw>1.4f)){ BYTE* ac=&PB(v,0x71A); if(!r->tacc&&*ac>8){ r->acc0=*ac; r->acc1=(BYTE)(*ac*.35f); *ac=r->acc1; } if(r->tacc||*ac==r->acc1) r->tacc=now+(piece==6?2600:1700); }
        if(o_kac&&me&&!pl&&!kill&&gun&&!r->fled&&PB(v,0x484)==1&&h1>0&&h1<32&&PD(v,0x598)!=8){ r->fled=1; if(rnd01()<.38f){ static int k; flee[k&3].h=href(v); flee[k++&3].t=now+500; } } }
    if(kill&&gun&&!pl&&!(PD(v,0x46C)&0x100)&&o_tok&&!PD(v,0xFC)){ float K=wep==25||wep==26||wep==27?5.5f:w->pw>=1.5f?4.2f:wep==38?2.6f:0; if(K>0&&by){ float a[3],b[3],q; pos(v,a); pos(by,b); for(i=0;i<3;i++) a[i]-=b[i]; q=sqrtf(dot3(a,a)); if(wep>=25&&wep<=27&&q>14) K*=14/q; push(v,d,K,K*.45f); } }
    if(pl&&hurt_&&h1>0){ if(by&&by!=v&&o_yon){ YON* y=&yon[nyon++%6]; float a[3],b[3],c[3],k; pos(v,a); pos(by,b); { float* m=(float*)AT(DWORD,0xB6F03C); float f[3]={0,1,0}; if(m) memcpy(f,m+4,12); c[0]=b[0]-a[0]; c[1]=b[1]-a[1]; y->ang=atan2f(f[1],f[0])-atan2f(c[1],c[0]); } y->t0=now; k=((h0-h1)+(a0-a1))/22; y->str=k>1?1:k<.25f?.25f:k; }
        { float k=((h0-h1)+(a0-a1))/20; if(k>1.2f)k=1.2f; kick(-.35f*k*rnd01(),(rnd01()-.5f)*1.6f*k); if(.05f*k>shk) shk=.05f*k; } }
    if(!me||pl||(!hurt_&&!kill)) return;
    if(kill&&now-lkill>5000) kills=0; if(o_isr){ int nk=mark.kind==2&&now-mark.t0<260&&!kill; if(!nk){ float keep=now-mark.t0<200&&mark.kind==1?mark.str*.6f:0; mark.kind=kill?2:1; mark.head=piece==9&&gun; mark.arm=a1<a0&&h1>=h0; mark.str=keep+P*.6f; if(mark.str>1.6f) mark.str=1.6f; mark.t0=now; if(ph) memcpy(mpos,ph,12); else { pos(v,mpos); mpos[2]+=piece==9?.7f:.35f; } } }
    if(kill) hitsnd(0x14,piece==9&&gun?0.f:-5.f,piece==9&&gun?1.f:.84f); else if(now-ltick>55){ ltick=now; hitsnd(0x13,piece==9?-1.f:-5.f,piece==9?1.25f:a1<a0?.80f:.96f+.10f*rnd01()); }
    if(melee&&hurt_&&w->shake>shk) shk=w->shake; if(o_dur&&(kill&&(piece==9||w->pw>=1.3f||melee||(wep>=25&&wep<=27))||(melee&&w->pw>=1))){ stop_t=kill?70:45; stop_k=.12f; }
    if(kill){ float a[3],b[3],q; kills++; lkill=now; pos(v,a); pos(by,b); for(i=0;i<3;i++) a[i]-=b[i]; q=sqrtf(dot3(a,a)); if(o_yaz){ static const char* const MK[]={0,0,"\xC7\xDD""FTE KAVRULMU\xDE","\xDC\xC7\xDC B\xDDR ARADA","KARI\xDEIK IZGARA","ADANA USUL\xDC"}; if(gun&&q>65) say(1,"UZUN HAVA",CYAN); else if(piece==9&&gun) say(1,"KAFADAN!",GOLD); else if(melee) say(1,"EL EME\xD0\xDD",WHIT); if(kills>=2) say(0,MK[kills>5?5:kills],kills>=4?GOLD:kills==3?0xFFFF8A3C:VIOL); } } }
static float strength(int wep){ int i; if(o_denge) for(i=0;i<(int)(sizeof BAL/sizeof*BAL);i++) if(BAL[i].t==wep) return BAL[i].g*o_guc/100.f; return o_guc/100.f; }
static char __cdecl onDamage(char* v,char* by,int wep,int dmg,int piece,int dr){
    float h0,a0; char r; if(!opt_on||!ISPED(v)) return ((char(__cdecl*)(char*,char*,int,int,int,int))oldDamage)(v,by,wep,dmg,piece,dr);
    if(by&&by==PLAYER&&v!=by&&wep>=22&&wep<=38&&piece!=9&&dmg>0){ float k=strength(wep); if(k!=1){ dmg=(int)(dmg*k+rnd01()); if(dmg<1) dmg=1; } } h0=PF(v,0x540); a0=PF(v,0x548); r=((char(__cdecl*)(char*,char*,int,int,int,int))oldDamage)(v,by,wep,dmg,piece,dr); if(h0>0) react(v,by,wep,piece,h0,a0); return r; }
/* ---- a working scope for the hunting rifle (33): right button opens it, it zooms like the sniper rifle's, with its own picture ------------- */
static void __fastcall onScope(void* cam,int dx,int mode,int a,int b){ (void)dx; if((short)mode==0x22&&PLAYER&&wtype(PLAYER)==33) mode=7; ((void(__fastcall*)(void*,int,int,int,int))0x50BFB0)(cam,0,mode,a,b); }
static __declspec(naked) void scopeFire(void){ __asm{ mov ax,word ptr ds:[0B6F858h]
 cmp ax,7
 jne e
 cmp dword ptr [esi],21h
 jne e
 mov dword ptr [esp],7424C2h
 e: ret } }
static __declspec(naked) void scopeDraw(void){ __asm{ cmp edx,22h
 je g
 cmp edx,21h
 je g
 push 58E70Ch
 ret
 g: push 58E7A0h
 ret } }
static __declspec(naked) void scopeEdge(void){ __asm{ cmp esi,22h
 je g
 cmp esi,21h
 je g
 push 53E320h
 ret
 g: push 53E329h
 ret } }
static int scope(void){
    static const BYTE C[5]={0x83,0xFE,0x22,0x74,0x09};
    static const BYTE A[6]={0x66,0xA1,0x58,0xF8,0xB6,0},B[9]={0x83,0xFA,0x22,0x0F,0x84,0x94,0,0,0}; BYTE k[9]; DWORD d;
    if(memcmp((void*)0x74250A,A,6)||memcmp((void*)0x58E703,B,9)||target_of(0x685B97)!=0x50BFB0||memcmp((void*)0x53E31B,C,5)||AT(BYTE,0x6098DE)!=5) return 0;
    recall(0x685B97,onScope); k[0]=0xE8; d=(DWORD)scopeFire-0x74250F; memcpy(k+1,&d,4); k[5]=0x90; wr(0x74250A,k,6);
    k[0]=0xE9; d=(DWORD)scopeDraw-0x58E708; memcpy(k+1,&d,4); memset(k+5,0x90,4); wr(0x58E703,k,9); d=(DWORD)scopeEdge-0x53E320; memcpy(k+1,&d,4); wr(0x53E31B,k,5); k[0]=1; wr(0x6098DE,k,1); return 1; }
/* ---- once per frame -------------------------------------------------------------------------------------------------------------------- */
/* ---- crosshair: the game asks for its own picture, we take note and draw ours in the same place afterwards --------------------------------- */
static int ready; static HAIR hr; static int hr_k; static float hr_x,hr_y,hr_r; static unsigned hr_rl,hr_tot; static float hr_spd; static int o_nis=1,o_nisb=100;
static int __cdecl hairWant(int kind){ char* p=PLAYER; if(!o_nis||ready!=1||!p) return 0; hr_k=kind; if(kind==1){ hr_x=AT(int,0xC17044)*AT(float,0xB6EC14); hr_y=AT(int,0xC17048)*AT(float,0xB6EC10); hr_r=((float(__fastcall*)(void*,int))0x609CD0)(p,0); } else { hr_x=AT(int,0xC17044)*.5f; hr_y=AT(int,0xC17048)*.5f; hr_r=.25f; } return 1; }
#define HAIRHOOK(nm,kind,back,skip) static __declspec(naked) void nm(void){ __asm{ __asm pushad __asm push kind __asm call hairWant __asm add esp,4 __asm test eax,eax __asm popad __asm jz own __asm push skip __asm ret __asm own: __asm fild dword ptr ds:[0C17044h] __asm push back __asm ret } }
HAIRHOOK(hairAim,1,058E250h,058EABEh)
HAIRHOOK(hairFirst,2,058E4E5h,058EABEh)
HAIRHOOK(hairRocket,3,058E755h,058EABDh)
static int hair_on(void){ static const DWORD A_[3]={0x58E24A,0x58E4DF,0x58E74F}; static const BYTE B_[6]={0xDB,0x05,0x44,0x70,0xC1,0x00}; void* f[3]; int i; BYTE b[6]; f[0]=hairAim; f[1]=hairFirst; f[2]=hairRocket; for(i=0;i<3;i++) if(memcmp((void*)A_[i],B_,6)){ note("crosshair: %X differs, the game's own stays\n",A_[i]); return 0; } for(i=0;i<3;i++){ b[0]=0xE9; *(DWORD*)(b+1)=(DWORD)f[i]-A_[i]-5; b[5]=0x90; wr(A_[i],b,6); } return 1; }
static void hair_run(void){                                                  /* once a picture, just before drawing */
    char *p=PLAYER,*w,*v; int t; float want,dt; static unsigned last; static int lk; RP* r; if(!hr_k){ hr.on=0; return; } w=p+0x5A0+0x1C**(char*)(p+0x718); t=*(int*)w; dt=(now-last)*.001f; if(dt<0||dt>.25f) dt=.25f; last=now;
    hr.cls=hr_k==3?H_ROKET:t>=22&&t<=24?H_TAB:t>=25&&t<=27?H_POMPA:t==28||t==29||t==32?H_SMG:t==38?H_MINI:t==37||t==41||t==42?H_ALEV:H_TUFEK; hr.x=hr_x; hr.y=hr_y; hr.r=hr_r; hr.k=o_nisb/100.f;
    want=hr_r*(hr.cls==H_POMPA?64:46); if(!hr.on||lk!=hr.cls||dt>=.25f) hr.mov=want; else hr.mov+=(want-hr.mov)*(1-expf(-dt*18)); lk=hr.cls; hr.on=1;
    r=rp_get(p,0); { float s=r&&r->ls&&now-r->ls<400?(now-r->ls)/(hr.cls==H_POMPA||hr.cls==H_TAB?210.f:130.f):9; hr.boom=s<1?(1-s)*(1-s)*(hr.cls==H_TAB||hr.cls==H_POMPA?1.25f:.75f):0; if(hr.cls==H_MINI){ hr_spd+=((r&&r->ls&&now-r->ls<160?11.f:.6f)-hr_spd)*(1-expf(-dt*6)); hr.spin+=hr_spd*dt; if(hr.spin>6.2832f) hr.spin-=6.2832f; hr.boom*=.5f; } }
    v=hr_k==1?*(char**)(p+0x79C):0; hr.who=0; if(v&&href(v)&&ISPED(v)&&v!=p&&PF(v,0x540)>0) hr.who=PD(v,0x598)==8||(*(char**)(v+0x47C)&&((char(__fastcall*)(void*,int,void*))0x601C90)(*(void**)(v+0x47C),0,p))?2:1;
    { int st=*(int*)(w+4),cl=*(int*)(w+8),al_=*(int*)(w+0xC); unsigned e=*(unsigned*)(w+0x10); char* in=((char*(__cdecl*)(int,int))0x743C60)(t,1); int full=*(short*)(in+0x20); hr.reload=-1; if(st==2&&e>now&&e-now<9000){ unsigned q=e-now; if(!hr_rl||q>hr_tot) { hr_tot=q; } hr_rl=1; hr.reload=1-(float)q/hr_tot; } else { hr_rl=0; hr_tot=0; } hr.dry=al_<=0&&cl<=0; hr.low=full>4&&cl*4<=full&&t!=37&&t!=38; }
    hr_k=0; }
static int done_off; static void offsets(void){
    int i,k,n=0,o=0; for(i=0;i<(int)(sizeof NM/sizeof*NM);i++){ int t=NM[i].t,s; for(s=0;s<4;s++){ int id=t<=32?t+(s==0?0x19:s==1?0:s==2?0x24:0x2F):t; float* f=(float*)(0xC8AAB8+0x70*id+0x24); if(t>32&&s) break; for(k=0;k<(int)(sizeof EM/sizeof*EM);k++) if(EM[k].t==t&&fabsf(f[0]-EM[k].o[0])<.002f&&fabsf(f[1]-EM[k].o[1])<.002f&&fabsf(f[2]-EM[k].o[2])<.002f) break; if(k<(int)(sizeof EM/sizeof*EM)){ memcpy(f,NM[i].o,12); n++; } else o++; } }
    if(o_dbn) *(DWORD*)(0xC8AAB8+0x70*33+0x18)|=4; note("muzzle points: %d set, %d left alone\n",n,o); if(o_menz!=100){ n=0; for(i=0;i<(int)(sizeof BAL/sizeof*BAL);i++){ int t=BAL[i].t,s; for(s=0;s<4;s++){ int id=t<=32?t+(s==0?0x19:s==1?0:s==2?0x24:0x2F):t; float* f=(float*)(0xC8AAB8+0x70*id); if(t>32&&s) break; if(f[2]==BAL[i].r[0]||f[2]==BAL[i].r[1]){ f[1]*=o_menz/100.f; f[2]*=o_menz/100.f; n++; } } } note("ranges: %d set to %d percent\n",n,o_menz); } }
/* ---- the spray weapons (37 flames, 41 paint, 42 ayran): they fire 30 times a second, and the game takes the spray away two pictures after a shot. Above some 45 pictures
   a second it is gone before a single drop was made. The spray stays while the shots keep coming, and is taken away for sure when the weapon is put away meanwhile */
static struct{ char *w,*fx,*bp; unsigned t; }spy_[16]; static DWORD spr_back=0x73DB87;
static char* __cdecl spray_keep(char* w){
    char* fx=*(char**)(w+0x18); int t=*(int*)w,i,k=-1; unsigned n=AT(unsigned,0xB7CB84); if(!fx||(t!=37&&t!=41&&t!=42)||n-*(unsigned*)(w+0x10)>120) return fx;
    for(i=0;i<16;i++) if(spy_[i].fx==fx) break; if(i==16){ for(i=0;i<16&&spy_[i].fx;i++); if(i==16) return fx; } spy_[i].w=w; spy_[i].fx=fx; spy_[i].bp=*(char**)(fx+8); spy_[i].t=n; return 0; }
static __declspec(naked) void spray_stub(void){ __asm{ push esi
 call spray_keep
 add esp,4
 mov ecx,eax
 cmp ecx,ebx
 jmp dword ptr [spr_back] } }
static void spray_who(char* p){ if(p&&(BYTE)p[0x718]<13) spray_keep(p+0x5A0+0x1C*(BYTE)p[0x718]); }                     /* also when every picture has a shot */
static void spray_tick(unsigned n){ int i; for(i=0;i<16;i++) if(spy_[i].fx&&n-spy_[i].t>150){ char *f=spy_[i].fx,*s=AT(char*,0xA9AE80+0xC); int q=0; for(;s&&s!=f&&q<5000;s=*(char**)(s+4)) q++;
        if(s==f&&*(char**)(f+8)==spy_[i].bp){ if(*(char**)(spy_[i].w+0x18)==f) *(char**)(spy_[i].w+0x18)=0; ((void(__fastcall*)(void*))0x4AA3F0)(f); } spy_[i].fx=0; } }
static void spray_on(void){ static const BYTE B[5]={0x8B,0x4E,0x18,0x3B,0xCB}; BYTE j[5]={0xE9}; DWORD d=(DWORD)spray_stub-0x73DB87; if(memcmp((void*)0x73DB82,B,5)){ note("sprays are left alone\n"); return; } memcpy(j+1,&d,4); wr(0x73DB82,j,5); note("sprays stay at any frame rate\n"); }
static int lwep=-1; static unsigned tname; static int pname=-1; static DWORD rt0,rstop;
static void frame(void){
    char* p=PLAYER; int i; unsigned n=AT(unsigned,0xB7CB84); fdt=(n-now)*.001f; if(n<now){ gore_clear(); memset(spy_,0,sizeof spy_); } spray_who(PLAYER); spray_tick(n); if(n<now||fdt>.1f) fdt=n<now?0:.1f; now=now_=n; gore_step(fdt); slot=0; if(!done_off){ done_off=1; offsets(); }
    /* the short stop on a heavy hit: only from normal speed, and given back only if nobody else changed it */
    if(rstop){ if((int)(GetTickCount()-rstop)>=0){ if(AT(float,0xB7CB64)==stop_k) AT(float,0xB7CB64)=1.f; rstop=0; } } else if(stop_t){ if(AT(float,0xB7CB64)==1.f&&GetTickCount()-rt0>350){ AT(float,0xB7CB64)=stop_k; rt0=GetTickCount(); rstop=rt0+stop_t; if(!rstop) rstop=1; } } stop_t=0;
    if(!p) return; if(o_jet>0&&o_isik) jet_light(p); kick_run(fdt); for(i=0;i<6;i++) if(fl[i].t1>now&&o_isik) light(fl[i].p,fl[i].c,fl[i].rad,.75f*(fl[i].t1-now)/55.f);
    for(i=0;i<NRP;i++){ RP* r=&rps[i]; if(r->p&&r->tacc&&now>r->tacc){ if(href(r->p)&&PB(r->p,0x71A)==r->acc1) PB(r->p,0x71A)=r->acc0; r->tacc=0; } }
    for(i=0;i<4;i++) if(flee[i].h&&now>flee[i].t){ int h=flee[i].h; DWORD q=AT(DWORD,0xB74490); char* e=q&&(h>>8)<*(int*)(q+8)&&((BYTE*)*(DWORD*)(q+4))[h>>8]==(h&255)?*(char**)q+(h>>8)*0x7C4:0; flee[i].h=0; if(e&&PF(e,0x540)>0&&!(PD(e,0x46C)&0x100)&&href(p)) op(0x5DD,"iifi",h,href(p),70.0,9000); }
    { int t=wtype(p); if(t!=lwep){ if(lwep>=0&&t>0&&t<TIP&&wd[t].ad){ pname=t; tname=now; } lwep=t; } } }
static void __cdecl onScripts(void){ ((void(__cdecl*)(void))oldScripts)(); if(opt_on) frame(); }
/* ---- drawing ------------------------------------------------------------------------------------------------------------------------------ */
typedef struct{float x,y,z,rhw;DWORD c;float u,v;}VX; static VX vb[1200]; static int nv; static void* tex;
static void flush(void){ if(nv){ void* e=AT(void*,0xC97B24); rs(1,*(int*)tex); (*(int(__cdecl**)(int,void*,int))((char*)e+0x30))(3,vb,nv); nv=0; } }
static void quad4(const float* p,float u0,float v0,float u1,float v1,unsigned a,unsigned b){ static const char ix[6]={0,1,2,2,1,3}; VX* v; int i; if(nv>1190) flush(); v=vb+nv; for(i=0;i<6;i++){ int k=ix[i]; v[i].x=p[2*k]-.5f; v[i].y=p[2*k+1]-.5f; v[i].z=0; v[i].rhw=1; v[i].c=k&1?b:a; v[i].u=k&1?u1:u0; v[i].v=k&2?v1:v0; } nv+=6; }
static void load(void){
    char f[MAX_PATH]; int sl,ok=0; void* st; ready=-1; wsprintfA(f,"%stopalsil.dat",dir); sl=((int(__cdecl*)(const char*))0x731C80)("topalsil"); if(sl<0) goto out; st=((void*(__cdecl*)(int,int,const char*))0x7ECEF0)(2,1,f); if(!st) goto out; ok=((char(__cdecl*)(int,void*))0x731DD0)(sl,st); ((int(__cdecl*)(void*,void*))0x7ECE20)(st,0); if(!(ok&255)) goto out;
    ((void(__cdecl*)(int))0x731A00)(sl); ((void(__cdecl*)(void))0x7316A0)(); ((void(__cdecl*)(int))0x7319C0)(sl); ((void(__fastcall*)(void**,int,const char*))0x727270)(&tex,0,"tsil"); ((void(__fastcall*)(void**,int,const char*))0x727270)(&gtex,0,"tkan"); ((void(__cdecl*)(void))0x7316B0)(); if(tex) ready=1;
out: note("pictures: slot %d ok %d -> %s\n",sl,ok&255,ready==1?"ready":"not found, no marks are drawn"); }
static void draw_all(void){
    int i; if(o_nis){ hair_run(); if(hr.on) draw_hair(&hr); } if(o_isr&&mark.kind){ float o[3],w,h; if(((char(__cdecl*)(float*,float*,float*,float*,int,int))0x70CE30)(mpos,o,&w,&h,1,1)){ mark.x=o[0]; mark.y=o[1]; draw_mark(&mark); } }
    if(o_yon) for(i=0;i<6;i++) draw_dir(&yon[i]); if(o_yaz) for(i=0;i<3;i++) draw_text(&yaz[i],i); if(o_ad&&pname>=0) draw_name(wd[pname].ad,wd[pname].col,tname); }
static void __cdecl onHud(void){
    ((void(__cdecl*)(void))oldHud)(); if(!opt_on) return; if(!ready) load(); if(ready!=1||!PLAYER||AT(BYTE,0xBA67A4)||AT(BYTE,0xB7CB49)||AT(BYTE,0xB5F851)||AT(BYTE,0xB6F065)) return; SW_=AT(int,0xC17044); SH_=AT(int,0xC17048); S_=SH_/1080.f; nv=0;
    rs(6,0); rs(8,0); rs(7,2); rs(9,2); rs(2,3); rs(10,5); rs(11,6); rs(12,1); rs(14,0); rs(20,1); draw_all(); flush(); rs(1,0); rs(7,1); }
/* ---- start -------------------------------------------------------------------------------------------------------------------------------------- */
static const struct{DWORD a;BYTE n;BYTE b[8];const char* w;} CK[]={{0x469EB0,7,{0x66,0xFF,0x05,0xF4,0x47,0xA4,0x00},"commands"},{0x504F80,8,{0x8B,0x44,0x24,0x08,0x85,0xC0,0x56,0x8B},"shot sound"},{0x503CE0,3,{0x83,0xEC,0x28},"gun sounds"},{0x4EFE50,5,{0x66,0x8B,0x44,0x24,0x04},"sound"},{0x4EFB10,4,{0x56,0x57,0x33,0xF6},"sound request"},{0x50A970,4,{0x8B,0x4C,0x24,0x04},"shake"},
 {0x7000E0,6,{0x8B,0x0D,0x3C,0xF0,0xB6,0x00},"light"},{0x743C60,4,{0x8A,0x4C,0x24,0x08},"weapon data"},{0x5E4280,4,{0x8A,0x44,0x24,0x0C},"bone place"},{0x5E6580,7,{0x0F,0xBE,0x81,0x18,0x07,0x00,0x00},"skill"},{0x5429F0,5,{0x8B,0x41,0x40,0xA8,0x60},"push"},{0x70CE30,3,{0x83,0xEC,0x14},"screen place"},{0x734A40,1,{0},""}};
static int num_of(const char* k,int d){ char f[MAX_PATH]; wsprintfA(f,"%sTopalSilah.ini",dir); return GetPrivateProfileIntA("Ayar",k,d,f); }
static void start(void){
    static const BYTE BD[7]={0x6A,0xFF,0x68,0x10,0x8E,0x84,0},BI[7]={0x6A,0xFF,0x68,0x50,0x8E,0x84,0},BT[5]={0x83,0xEC,0x1C,0x33,0xC9}; int i,bad=0; DWORD t;
    for(i=0;i<(int)(sizeof CK/sizeof*CK)-1;i++) if(memcmp((void*)CK[i].a,CK[i].b,CK[i].n)){ if(AT(BYTE,CK[i].a)==0xE9){ note("%X (%s) is hooked by another mod, fine\n",CK[i].a,CK[i].w); continue; } bad++; note("bytes at %X (%s) differ\n",CK[i].a,CK[i].w); }
    oldScripts=target_of(0x53BFC7); oldHud=target_of(0x53E4FF); if(!oldScripts||!oldHud) bad++; if(bad||!opt_on){ opt_on=0; note("not active: %d differences\n",bad); return; }
    recall(0x53BFC7,onScripts); recall(0x53E4FF,onHud); spray_on(); if(o_kem&&(oldBones=target_of(0x5E6664))) recall(0x5E6664,onBones); else o_kem=0;
    if(target_of(0x4DFAC6)==0x504F80&&target_of(0x4E6A3D)==0x504F80){ recall(0x4DFAC6,onFire); recall(0x4E6A3D,onFire); } else { o_ses=0; note("shots are left alone\n"); }
    if(!(oldDamage=detour(0x73A530,BD,7,onDamage))) note("hits are left alone\n"); else { if(!(oldImpact=detour(0x73B550,BI,7,onImpact))) note("bullet direction unknown\n"); t=0x4B3FC0; if(target_of(0x73A751)==t&&target_of(0x4C03E7)==t){ oldAlive=t; recall(0x73A751,onAlive); recall(0x4C03E7,onAlive); } else o_tok=0; }
    oldTraces=target_of(0x726AD5); if(!oldTraces) o_iz=o_kan=o_uzuv=0; if(o_iz&&target_of(0x73B6B3)==0x726AF0&&target_of(0x73C11B)==0x726AF0){ recall(0x73B6B3,onTrace); recall(0x73C11B,onTrace); detour(0x723750,BT,5,onCarTrace); } else o_iz=0; if(o_iz||o_kan||o_uzuv){ recall(0x726AD5,onTraces); i=gore_on(); note("blood %d limbs %d (%d)\n",o_kan,o_uzuv,i); }
    if(o_jet){ o_jet=jet_on(); note("jet pack: %s (%d)\n",o_jet==1?"its own three sounds":"the game's own sounds stay",o_jet); } if(o_dbn) o_dbn=scope(); if(o_nis) o_nis=hair_on(); note("active: sound %d body %d falls %d tracers %d scope %d crosshair %d\n",o_ses,o_kem,o_tok,o_iz,o_dbn,o_nis); }
BOOL WINAPI DllMain(HINSTANCE h,DWORD r,LPVOID x){
    if(r==DLL_PROCESS_ATTACH){ char f[MAX_PATH]; int n=GetModuleFileNameA(h,dir,MAX_PATH); (void)x; while(n&&dir[n-1]!='\\') n--; dir[n]=0; wsprintfA(f,"%sTopalSilah.log",dir); lg=fopen(f,"w"); memcpy(S.b+8,"topals",7);
        opt_on=num_of("Acik",1); o_ses=num_of("YeniSesler",1); o_vses=num_of("VurusSesi",100); o_kam=num_of("KameraTepmesi",100); if(o_kam<0)o_kam=0; if(o_kam>200)o_kam=200; o_isr=num_of("VurusIsareti",1); o_yon=num_of("YonOku",1); o_yaz=num_of("Yazilar",1); o_ad=num_of("SilahAdi",1); o_dur=num_of("KisaDuraklama",1); o_kem=num_of("VucutTepkisi",100); if(o_kem<0)o_kem=0; if(o_kem>200)o_kem=200; o_tok=num_of("Tokezleme",1); o_kac=num_of("Kacma",1); o_iz=num_of("MermiIzi",1); o_isik=num_of("NamluIsigi",1); o_jet=num_of("JetpackSesi",1); o_dbn=num_of("KilimDurbunu",1); o_kan=num_of("KanSeviyesi",100); if(o_kan<0)o_kan=0; if(o_kan>200)o_kan=200; o_uzuv=num_of("UzuvKopmasi",100); if(o_uzuv<0)o_uzuv=0; if(o_uzuv>300)o_uzuv=300; o_nis=num_of("Nisangah",1); o_nisb=num_of("NisangahBoyu",100); if(o_nisb<50)o_nisb=50; if(o_nisb>250)o_nisb=250; o_denge=num_of("SilahDengesi",1); o_guc=num_of("SilahGucu",100); if(o_guc<10)o_guc=10; if(o_guc>300)o_guc=300; o_menz=num_of("SilahMenzili",100); if(o_menz<30)o_menz=30; if(o_menz>200)o_menz=200; start(); }
    return TRUE; }
#ifdef SELFTEST
#include "test.c"
#endif
