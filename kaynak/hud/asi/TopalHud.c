/* Topal HUD for GTA San Andreas 1.0 US: draws its own player info, wanted stars, zone / vehicle names and a round radar.
   Everything is checked before it is patched; if anything looks different, the game keeps its own HUD. */
#include <windows.h>
#include <stdio.h>
#include <math.h>
#include "hudgen.h"
#define AT(T,a) (*(volatile T*)(a))
#define SW AT(int,0xC17044)
#define SH AT(int,0xC17048)
#define TIME AT(unsigned,0xB7CB84)
#define FRAME AT(unsigned,0xB7CB4C)
#define PINFO (0xB7CD98+0x190*AT(BYTE,0xB7CD74))
typedef struct{float x,y,z,rhw;DWORD c;float u,v;}VX;
static FILE* lg; static char dir[MAX_PATH];
static void* tx[2]; static int ready;              /* 0 not loaded, 1 ok, -1 failed */
static VX vb[1536]; static int nv; static void* cur;
static float S,OX;                                 /* pixels per unit, shift that keeps the right side on the right edge */
#define CYAN 0xFF48D6F0
#define VIOL 0xFFB042E8
#define WHITE 0xFFFFFFFF
static void rs(int s,int v){ void* e=AT(void*,0xC97B24); (*(int(__cdecl**)(int,void*))((char*)e+0x20))(s,(void*)v); }
static void flush(void){
    if(nv){ void* e=AT(void*,0xC97B24); rs(1,(int)cur); (*(int(__cdecl**)(int,void*,int))((char*)e+0x30))(3,vb,nv); nv=0; } }
static void begin(void){ S=SH/1080.f; OX=SW-1920.f*S; nv=0; cur=0; rs(6,0); rs(8,0); rs(7,2); rs(9,2); rs(2,3); rs(10,5); rs(11,6); rs(12,1); rs(14,0); rs(20,1); }
static void end(void){ flush(); rs(1,0); rs(7,1); }
static void use(void* raster){ if(raster!=cur||nv>1500){ flush(); cur=raster; } }
static void quad(float x0,float y0,float x1,float y1,float u0,float v0,float u1,float v1,DWORD a,DWORD b){
    VX* v=vb+nv; int i; static const char ix[6]={0,1,2,2,1,3};
    for(i=0;i<6;i++){ int k=ix[i]; v[i].x=k&1?x1:x0; v[i].y=k&2?y1:y0; v[i].z=0; v[i].rhw=1; v[i].c=k&1?b:a; v[i].u=k&1?u1:u0; v[i].v=k&2?v1:v0; } nv+=6; }
static DWORD mix(DWORD a,DWORD b,float t){ DWORD o=0; int i; if(t<0)t=0; if(t>1)t=1; for(i=0;i<32;i+=8) o|=(DWORD)(((a>>i)&255)*(1-t)+((b>>i)&255)*t+.5f)<<i; return o; }
static DWORD fade(DWORD c,float a){ return (c&0xFFFFFF)|((DWORD)((c>>24)*a+.5f)<<24); }
/* sheet piece at pixel position, k = extra scale */
static void piece(int i,float px,float py,float k,DWORD a,DWORD b){
    const SP* s=sp+i; float f=S*.75f*k,x=floorf(px+s->ox*S*k+.5f)-.5f,y=floorf(py+s->oy*S*k+.5f)-.5f; use(*(void**)tx[0]);
    quad(x,y,x+s->w*f,y+s->h*f,s->x/1024.f,s->y/2048.f,(s->x+s->w)/1024.f,(s->y+s->h)/2048.f,a,b); }
#define PX(x) (OX+(x)*S)
#define PY(y) ((y)*S)
static float width(int set,const unsigned char* t){ float w=0; for(;*t;t++) w+=*t==' '?11.f:gl[set][*t&127].adv; return w; }
/* right aligned text with a left to right colour blend; returns its width in units */
static float text(int set,const char* str,float xr,float y,float k,DWORD a,DWORD b,float al){
    const unsigned char* t; float w=width(set,(const unsigned char*)str)*k,x; int p;
    for(p=0;p<2;p++) for(t=(const unsigned char*)str,x=0;*t;t++){ const GL* g; if(*t==' '){ x+=11.f*k; continue; } g=&gl[set][*t&127]; if(g->adv<=0) continue;
        if(!p) piece(g->e,PX(xr-w+x),PY(y),k,fade(WHITE,al),fade(WHITE,al)); else piece(g->f,PX(xr-w+x),PY(y),k,fade(mix(a,b,x/w),al),fade(mix(a,b,(x+g->adv*k)/w),al)); x+=g->adv*k; }
    return w; }
/* slanted strip between heights f0..f1 of a bar */
static void strip(float x0,float w,float y,float h,float f0,float f1,float v0,float v1,DWORD a,DWORD b){
    float s=h*.55f,q[4][2]; DWORD c[4]; int i; static const char ix[6]={0,1,2,2,1,3}; VX* v;
    q[0][0]=x0+w*v0+s*(1-f0); q[1][0]=x0+w*v1+s*(1-f0); q[2][0]=x0+w*v0+s*(1-f1); q[3][0]=x0+w*v1+s*(1-f1); q[0][1]=q[1][1]=y+h*f0; q[2][1]=q[3][1]=y+h*f1; c[0]=c[2]=mix(a,b,v0); c[1]=c[3]=mix(a,b,v1);
    use(0); v=vb+nv; for(i=0;i<6;i++){ int k=ix[i]; v[i].x=PX(q[k][0])-.5f; v[i].y=PY(q[k][1])-.5f; v[i].z=0; v[i].rhw=1; v[i].c=c[k]; v[i].u=v[i].v=0; } nv+=6; }
static void bar(int frame,float y,float h,float v,float trail,DWORD a,DWORD b){
    piece(frame,PX(1448),PY(y),1,WHITE,WHITE); if(v>1)v=1; if(trail>1)trail=1;
    if(trail>v&&v>=0) strip(1448,294,y,h,0,1,v,trail,0xB0FFFFFF,0xB0FFFFFF);
    if(v<=0) return; strip(1448,294,y,h,.38f,.74f,0,v,a,b); strip(1448,294,y,h,0,.38f,0,v,mix(a,WHITE,.30f),mix(b,WHITE,.30f)); strip(1448,294,y,h,.74f,1,0,v,mix(a,0xFF000000,.20f),mix(b,0xFF000000,.20f)); }
static void load(void){
    char f[MAX_PATH]; int slot,ok=0; void* st; ready=-1; wsprintfA(f,"%stopalhud.dat",dir);
    slot=((int(__cdecl*)(const char*))0x731C80)("topalhud"); if(slot<0) goto out;
    st=((void*(__cdecl*)(int,int,const char*))0x7ECEF0)(2,1,f); if(!st) goto out;
    ok=((char(__cdecl*)(int,void*))0x731DD0)(slot,st); ((int(__cdecl*)(void*,void*))0x7ECE20)(st,0); if(!(ok&255)) goto out;
    ((void(__cdecl*)(int))0x731A00)(slot);
    ((void(__cdecl*)(void))0x7316A0)(); ((void(__cdecl*)(int))0x7319C0)(slot); ((void(__fastcall*)(void**,int,const char*))0x727270)(&tx[0],0,"thud"); ((void(__fastcall*)(void**,int,const char*))0x727270)(&tx[1],0,"tweap"); ((void(__cdecl*)(void))0x7316B0)();
    if(tx[0]&&tx[1]) ready=1;
out: if(lg){ fprintf(lg,"pictures: slot %d ok %d tex %p %p -> %s\n",slot,ok&255,tx[0],tx[1],ready==1?"ready":"FAILED, game HUD stays"); fflush(lg); } }
static int usable(void){ if(!ready) load(); return ready==1&&!AT(DWORD,0xB7CF28); }   /* second player: the game's own HUD */
static int lowhp;
static void money(char* o,int v){ char t[16]; int n,i; unsigned u=v<0?0u-(unsigned)v:(unsigned)v; if(v<0)*o++='-'; *o++='$'; wsprintfA(t,"%u",u); n=lstrlenA(t); for(i=0;i<n;i++){ *o++=t[i]; if(i<n-1&&(n-1-i)%3==0)*o++='.'; } *o=0; }
/* ---- living portrait. faces: 0 normal 1 half shut 2 shut 3 look left 4 look right 5 pain 6 tense 7 tense shut 8 defeated 9 caught; +10 = the low health version of 0..7 */
static unsigned rnd=0x1234567; static unsigned rn(unsigned n){ rnd=rnd*1103515245u+12345u; return (rnd>>16)%n; }
static DWORD lamp(int r,int g,int b,float k){ int c[3],i; DWORD o=0xFF000000; c[0]=b; c[1]=g; c[2]=r; for(i=0;i<3;i++){ float v=1-k+k*c[i]/255.f*1.25f; if(v>1)v=1; o|=(DWORD)(v*255+.5f)<<(8*i); } return o; }
static void portrait(char* ped,float life,float full){
    static char* who; static float last,acc; static unsigned now0,hit,blink,look,side; unsigned now=TIME,t; float x=1812,y=102,w=0; DWORD a=WHITE,b=WHITE; char* wl; int f=0,fr=S_FRNORM,st=AT(BYTE,PINFO+0xDC),pol;
    if(ped!=who||now<now0||now-now0>1000){ who=ped; last=life; acc=0; hit=0; blink=now+1500+rn(2500); look=now+5000+rn(6000); }
    acc*=now>now0?expf((float)(now-now0)*-.004f):1; now0=now; if(life<last) acc+=last-life; last=life; if(acc>=full*.02f&&st==0){ hit=now?now:1; acc=0; }
    wl=((char*(__cdecl*)(int))0x56E230)(-1); pol=wl&&*(int*)(wl+0x2C)>0; t=now-hit;
    if(st==1||*(float*)(ped+0x540)<=0){ f=8; fr=S_FRDEAD; hit=0; }
    else if(st==2){ f=9; fr=S_FRBUST; hit=0; }
    else{
        if(pol) f=6; else if(now>=look){ if(now-look<700) f=3+side; else{ look=now+5000+rn(8000); side=rn(2); } }
        if(now>=blink){ unsigned d=now-blink; if(d<45||(d>=135&&d<180)) f=pol?f:1; else if(d<135) f=pol?7:2; else blink=now+(rn(6)?2200+rn(3800):120); }
        if(pol){ /* red and blue lamps swap sides */ float p=(now%520)/520.f; w=p<.5f?0:1; a=lamp(w?40:255,w?120:45,w?255:60,.42f); b=lamp(w?255:40,w?45:120,w?60:255,.42f); fr=w?S_FRPOLB:S_FRPOLA; }
        else if(lowhp) fr=S_FRRED;
        if(hit&&t<750){ f=5; if(t<230){ a=b=lamp(255,70,70,.7f*(1-t/300.f)); fr=S_FRRED; } if(t<320){ float k=4.5f*(1-t/320.f); x+=k*sinf(t*.085f); y+=k*.6f*cosf(t*.11f); } }
        if(lowhp) f+=10; }
    piece(fr,PX(x),PY(y),1,WHITE,WHITE); piece(S_FC0+f,PX(x),PY(y),1,a,b); }
static void __cdecl info(void){
    char t[40]; char *p,*w,*wi; float hp,mx,ar; int type,total,clip,size,fl=AT(WORD,0xBAB1DC); static float tr; static unsigned lt; float dt;
    if(!usable()){ ((void(__cdecl*)(void))0x58EAF0)(); return; }
    p=AT(char*,PINFO); if(!p) return; begin();
    mx=(float)AT(BYTE,PINFO+0x14F); if(mx<1)mx=100; hp=*(float*)(p+0x540)/mx; mx=(float)AT(BYTE,PINFO+0x150); if(mx<1)mx=100; ar=*(float*)(p+0x548)/mx;
    lowhp=hp<.25f; dt=(TIME-lt)*.001f; lt=TIME; if(dt<0||dt>1||hp>tr) tr=hp; else if((tr-=dt*.35f)<hp) tr=hp;
    money(t,AT(int,PINFO+0xBC)); if(AT(int,PINFO+0xBC)<0) text(0,t,1744,40,1,0xFFFF3C3C,0xFFFF56AA,1); else text(0,t,1744,40,1,CYAN,VIOL,1);
    if(fl!=4||FRAME&8){ float g=lowhp&&hp>0?.5f+.5f*sinf(TIME*.009f):0; bar(lowhp?S_BARLOW:S_BARHP,82,19,hp,tr,lowhp?mix(0xFFFF3C3C,WHITE,g*.45f):CYAN,lowhp?0xFFFF56AA:VIOL); }
    if(fl!=3||FRAME&8) bar(S_BARAR,111,10,ar,0,WHITE,0xFFC4B2F0);
    {   /* breath, only under water or while it refills */
        char* pd=*(char**)(p+0x480); float full=((float(__cdecl*)(int))0x559AF0)(8),br=pd?*(float*)(pd+0x44):full; char* vh=*(char**)(p+0x58C); int in=(*(DWORD*)(p+0x46C)>>8)&1;
        if(full>1&&(br<full-1||(fl==10))&&(fl!=10||FRAME&8)) bar(S_BARBR,127.5f,6,br/full,0,0xFF9AF0FF,0xFF48A0F0); (void)vh;(void)in; }
    if(AT(int,0xBAA400)==1){ wsprintfA(t,"%02d:%02d",AT(BYTE,0xB70153),AT(BYTE,0xB70152)); text(1,t,1744,144,1,WHITE,WHITE,1); }
    portrait(p,*(float*)(p+0x540)+*(float*)(p+0x548),(float)(AT(BYTE,PINFO+0x14F)?AT(BYTE,PINFO+0x14F):100));
    w=p+0x5A0+0x1C*p[0x718]; type=*(int*)w;
    if(type>=0&&type<47&&wpn[type].cell){
        int c=wpn[type].cell-1; float u=(c&7)/8.f,v=(c>>3)/8.f,x=floorf(PX(1880)-254*S*.75f+.5f)-.5f,y=floorf(PY(184)+.5f)-.5f,f=S*.75f,iw=wpn[type].w*.75f; use(*(void**)tx[1]);
        quad(x,y,x+256*f,y+128*f,u,v,u+.125f,v+.125f,WHITE,WHITE);
        wi=((char*(__cdecl*)(int,int))0x743C60)(type,1); total=*(int*)(w+0xC); clip=*(int*)(w+8);
        if(type&&type!=40&&type!=46&&!(type>=10&&type<16)&&total-clip<9999&&*(int*)wi!=5&&*(int*)(wi+0x14)>1&&!(((char(__cdecl*)(void))0x43D1F0)())){
            size=*(short*)(((char*(__cdecl*)(int,int))0x743C60)(type,((char(__fastcall*)(void*))0x5E6580)(p))+0x20); x=1880-iw-16;
            if(size<=1||size>=1000){ wsprintfA(t,"%d",total); text(2,t,x,216,1,WHITE,WHITE,1); }
            else{ int a=total-clip,b=clip; if(type==37){ a/=10; b/=10; } if(a>9999)a=9999; wsprintfA(t,"%d",a); x-=text(3,t,x,229,1,0xFFCEBEF6,0xFFCEBEF6,1)+12; wsprintfA(t,"%d",b); text(2,t,x,216,1,WHITE,WHITE,1); } } }
    end(); }
static void __cdecl wanted(void){
    char* w; int lv,bp,i; if(!usable()){ ((void(__cdecl*)(void))0x58D9A0)(); return; }
    w=((char*(__cdecl*)(int))0x56E230)(-1); if(!w) return; lv=*(int*)(w+0x2C); bp=*(int*)(w+0x30); if(lv<=0&&bp<=0) return; begin();
    for(i=0;i<6;i++){ int on=lv>i?(TIME>*(unsigned*)(w+0xC)+2000||FRAME&4):bp>i&&FRAME&4; piece(on?S_STARON:S_STAROFF,PX(1463+i*36),PY(154),1,WHITE,WHITE); }
    end(); }
/* zone and vehicle names; letters that the sheet lacks go through the game's own font */
static int named(const unsigned char* s,float y,float k){
    const unsigned char* t; int n=0; float al=AT(BYTE,0xC71A63)/255.f,w; if(!s||!usable()) return 0; for(t=s;*t;t++,n++) if(n>60||*t>127||(*t!=' '&&gl[4][*t].adv<=0)) return 0; if(!n) return 0;
    w=width(4,s)*k; if(w>900) k*=900/w; begin(); text(4,(const char*)s,1880,y,k,CYAN,VIOL,al); end(); return 1; }
static void __cdecl zone(float x,float y,const unsigned char* s){ if(!named(s,990,1)) ((void(__cdecl*)(float,float,const unsigned char*))0x71A820)(x,y,s); }
static void __cdecl veh(float x,float y,const unsigned char* s){ if(!named(s,930,.8f)) ((void(__cdecl*)(float,float,const unsigned char*))0x71A700)(x,y,s); }
/* radar */
static float sx=.0015625f,f94=89.6f,f76=89.6f,f40=24.8889f,f104=119.4667f;
static void __fastcall ring0(void* t,int e,void* r,void* c){ if(ready!=1){ ((void(__fastcall*)(void*,int,void*,void*))0x728350)(t,e,r,c); return; } begin(); piece(S_RING,168*S,900*S,1,WHITE,WHITE); end(); rs(7,2); }
static void __fastcall ring1(void* t,int e,void* r,void* c){ if(ready!=1) ((void(__fastcall*)(void*,int,void*,void*))0x728350)(t,e,r,c); }
/* Widescreen Fix gives the same numbers its own values later on: the radar is drawn with ours, then its own come back for the map of the menu */
static struct{DWORD a; float* v;} RP[128]; static int nRP;
static void __cdecl radar(void){
    static int open_; static DWORD old[128]; float k[4]; DWORD p; int i; if(!ready) load();
    if(!open_) open_=VirtualProtect((void*)0x583000,0x8000,PAGE_EXECUTE_READWRITE,&p)?1:-1;
    k[0]=f94; k[1]=f76; k[2]=f40; k[3]=f104; f94=89.6f; f76=89.6f; f40=24.8889f; f104=119.4667f; sx=(SH/448.f)/SW;
    if(open_>0) for(i=0;i<nRP;i++){ old[i]=AT(DWORD,RP[i].a); if(old[i]!=(DWORD)RP[i].v) AT(DWORD,RP[i].a)=(DWORD)RP[i].v; }
    ((void(__cdecl*)(void))0x58A330)(); rs(9,2);
    if(open_>0) for(i=0;i<nRP;i++) if(old[i]!=(DWORD)RP[i].v) AT(DWORD,RP[i].a)=old[i];
    f94=k[0]; f76=k[1]; f40=k[2]; f104=k[3]; }
static int wr(DWORD a,const void* d,int n){ DWORD p; if(!VirtualProtect((void*)a,n,PAGE_EXECUTE_READWRITE,&p)) return 0; memcpy((void*)a,d,n); VirtualProtect((void*)a,n,p,&p); FlushInstructionCache(GetCurrentProcess(),(void*)a,n); return 1; }
static DWORD target(DWORD a){ return AT(BYTE,a)==0xE8?a+5+AT(DWORD,a+1):0; }
static void hook(DWORD a,void* f){ DWORD r=(DWORD)f-a-5; wr(a+1,&r,4); }
static int refs(DWORD a,DWORD b,DWORD old,float* nw,int go){ int n=0; for(;a<b;a++) if(AT(DWORD,a)==old&&(AT(BYTE,a-2)==0xD8||AT(BYTE,a-2)==0xD9)){ n++; if(go){ wr(a,&nw,4); if(nRP<128&&a>=0x583000&&a<0x58B000){ RP[nRP].a=a; RP[nRP++].v=nw; } } } return n; }
/* ---- the big map of the pause menu: one sharp picture for every zoom level ---- */
static int atlas; static float one=1.f;
static void* sheet(void){ char* t=*(char**)0xBA6890; char* r; if(!t) return 0; r=*(char**)t; return r&&*(int*)(r+0xC)>=1024?r:0; }
static void __cdecl mtile(int x,int y,float a,float b,float c,float d){
    void* r=atlas?sheet():0; float x0=a<c?a:c,x1=a<c?c:a,y0=b<d?b:d,y1=b<d?d:b;
    if(!r){ ((void(__cdecl*)(int,int,float,float,float,float))0x586520)(x,y,a,b,c,d); return; }
    if(x<0||x>11||y<0||y>11) return; nv=0; cur=0; rs(9,6); rs(2,3); use(r); quad(x0-.5f,y0-.5f,x1-.5f,y1-.5f,x/12.f,y/12.f,(x+1)/12.f,(y+1)/12.f,WHITE,WHITE); flush(); }
static void __cdecl mload(int x,int y){ if(!(atlas=sheet()!=0)) ((void(__cdecl*)(int,int))0x584B50)(x,y); }
/* Widescreen Fix widens only the far view by 15/14, so the map jumped sideways on the first zoom step: both views get the same width */
static void level(void){
    static int done; static const struct{DWORD o;BYTE a,b;float v;} W[]={{0x4B999,0x10,0x0D,1.0714286f},{0x49E4D,0x59,0x05,1.0714286f},{0x49ECF,0x59,0x0D,.9333333f},{0x49F5F,0x59,0x0D,1.0714286f}};
    char* m; int i,ok=0; if(done) return; done=1; m=(char*)GetModuleHandleA("GTASA.WidescreenFix.asi"); if(!m){ fprintf(lg,"map: no widescreen fix\n"); fflush(lg); return; }
    if(((IMAGE_NT_HEADERS*)(m+((IMAGE_DOS_HEADER*)m)->e_lfanew))->OptionalHeader.SizeOfImage>0x100000)
        for(i=0;i<4;i++){ BYTE* p=(BYTE*)m+W[i].o; float* f=*(float**)(p+4); if(p[0]==0xF3&&p[1]==0x0F&&p[2]==W[i].a&&p[3]==W[i].b&&(char*)f>m&&(char*)f<m+0x170000&&fabsf(*f-W[i].v)<.0005f) ok++; }
    if(ok==4) for(i=0;i<4;i++){ float* f=&one; wr((DWORD)m+W[i].o+4,&f,4); }
    fprintf(lg,"map: widescreen fix values %d of 4 -> %s\n",ok,ok==4?"same width in both views":"left alone"); fflush(lg); }
static void __fastcall bigmap(void* t){ level(); atlas=sheet()!=0; rs(9,6); ((void(__fastcall*)(void*))0x575130)(t); rs(9,2); }
static void mappatch(void){
    static const struct{DWORD at,to;void* f;} M[]={{0x5756E0,0x586520,mtile},{0x573E04,0x584B50,mload},{0x57BA28,0x575130,bigmap}}; int i,bad=0; BYTE n2[2]={0x90,0x90},six=6;
    for(i=0;i<3;i++) if(target(M[i].at)!=M[i].to) bad++; if(AT(WORD,0x5753F1)!=0x1C76||AT(WORD,0x5753F3)!=0x05C6) bad++; if(AT(DWORD,0x586918)!=0x096A026Au) bad++; if(AT(float,0x585992)!=2990.f) bad++;
    if(!bad){ for(i=0;i<3;i++) hook(M[i].at,M[i].f); wr(0x5753F1,n2,2); wr(0x586919,&six,1); { float full=3000.f; wr(0x585992,&full,4); } }   /* 2990: the marks sat up to ten metres off near the edges */
    fprintf(lg,"map: %s\n",bad?"things differ, left alone":"patched"); }
static const struct{DWORD at,to;void* f;} H[]={{0x58FBD6,0x58EAF0,info},{0x58FBDB,0x58D9A0,wanted},{0x58FC53,0x58A330,radar},{0x58AE5D,0x71A820,zone},{0x58B156,0x71A700,veh},{0x58A823,0x728350,ring0},{0x58A8CD,0x728350,ring1},{0x58A977,0x728350,ring1},{0x58AA25,0x728350,ring1}};
static const struct{DWORD a;BYTE o,g,r;} SEA[]={{0x575486,6,11,0},{0x5758F0,10,15,0},{0x575AB5,6,15,0},{0x586437,6,11,0}};
static int patch(int go){
    int i,bad=0,n[5]; for(i=0;i<9;i++) if(target(H[i].at)!=H[i].to){ bad++; fprintf(lg,"call %X goes to %X\n",H[i].at,target(H[i].at)); } else if(go) hook(H[i].at,H[i].f);
    n[0]=refs(0x583480,0x588B00,0x859520,&sx,go)+refs(0x58A330,0x58AA50,0x859520,&sx,go);
    n[1]=refs(0x583480,0x583530,0x866B78,&f94,go)+refs(0x5877E0,0x587830,0x866B78,&f94,go)+refs(0x58A330,0x58AA50,0x866B78,&f94,go);
    n[2]=refs(0x583480,0x583530,0x866B74,&f76,go)+refs(0x58A330,0x58AA50,0x866B74,&f76,go);
    n[3]=refs(0x583480,0x583530,0x858A10,&f40,go)+refs(0x58A330,0x58AA50,0x858A10,&f40,go);
    n[4]=refs(0x583480,0x583530,0x866B70,&f104,go)+refs(0x58A330,0x58AA50,0x866B70,&f104,go);
    fprintf(lg,"%s: radar values %d %d %d %d %d\n",go?"patched":"check",n[0],n[1],n[2],n[3],n[4]);
    for(i=0;i<5;i++) if(n[i]<2) bad++;
    for(i=0;i<4;i++){ DWORD a=SEA[i].a; BYTE r=22,g=44,b=96; if(AT(DWORD,a+1)!=0xAA||AT(DWORD,a+SEA[i].o)!=0x89||AT(BYTE,a+SEA[i].g)!=0x6F) fprintf(lg,"sea colour %X differs, left alone\n",a); else if(go){ DWORD v=b; wr(a+1,&v,4); v=g; wr(a+SEA[i].o,&v,4); wr(a+SEA[i].g,&r,1); } }
    return bad; }
BOOL WINAPI DllMain(HINSTANCE h,DWORD r,LPVOID x){
    if(r==DLL_PROCESS_ATTACH){ char f[MAX_PATH]; int n=GetModuleFileNameA(h,dir,MAX_PATH),bad; while(n&&dir[n-1]!='\\') n--; dir[n]=0; wsprintfA(f,"%sTopalHud.log",dir); lg=fopen(f,"w"); if(!lg) lg=fopen("NUL","w");
        bad=patch(0); if(bad) fprintf(lg,"%d things differ, nothing changed: the game keeps its own HUD\n",bad); else{ patch(1); mappatch(); } fflush(lg); }
    return TRUE; }
