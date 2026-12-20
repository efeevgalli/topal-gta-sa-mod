/* Topal Gorevler for GTA San Andreas 1.0 US: new steps inside the story missions and optional extras on top of them. The
   game's own mission file is not touched: a mission is changed in memory, after the game has loaded it. Every address is checked first; if anything looks different the add-on switches itself off. */
#include <windows.h>
#include <mmsystem.h>
#include <stdlib.h>
#include "logic.c"
#include "draw.c"
#define AT(T,a) (*(volatile T*)(a))
#define PINFO (0xB7CD98+0x190*AT(BYTE,0xB7CD74))
static FILE* lg; static char dir[MAX_PATH]; static DWORD oldScripts,oldHud; static int opt_on=1,opt_log=1,kPas='K',kDans='J',kKul='E',vol=5;
/* ---- one script command from C: a tiny private script whose code is built on the fly ------------------------------------- */
static struct{BYTE b[0x200];}S; static BYTE code[64][160],gcode[96][64]; static int slot;
static int runcmd(BYTE* c){
    *(BYTE**)(S.b+0x10)=c; *(BYTE**)(S.b+0x14)=c; S.b[0xC4]=1; S.b[0xC5]=0; S.b[0xC6]=0; *(WORD*)(S.b+0xD0)=0; S.b[0xD2]=0; S.b[0xDC]=0;
    ((char(__fastcall*)(void*,int))0x469EB0)(S.b,0); return S.b[0xC5]; }
static BYTE* pi(BYTE* p,int v){ *p++=1; memcpy(p,&v,4); return p+4; } static BYTE* pf(BYTE* p,float v){ *p++=6; memcpy(p,&v,4); return p+4; }
static int op(int id,const char* f,...){
    BYTE *c=code[slot++&63],*p=c; va_list a; int n=0,i,r; void* out[8]; char kind[8]; const char* q; memset(c,0,160); *(WORD*)p=(WORD)id; p+=2; va_start(a,f);
    for(q=f;*q;q++) switch(*q){ case 'i': p=pi(p,va_arg(a,int)); break; case 'f': p=pf(p,(float)va_arg(a,double)); break;
        case 's': { const char* s=va_arg(a,const char*); int l=lstrlenA(s); *p++=0xE; *p++=(BYTE)l; memcpy(p,s,l); p+=l; break; }
        default: *p++=3; *(WORD*)p=(WORD)n; p+=2; kind[n]=*q; out[n]=va_arg(a,void*); *(int*)(S.b+0x3C+4*n)=0; n++; }
    va_end(a); r=runcmd(c); for(i=0;i<n;i++) *(int*)out[i]=*(int*)(S.b+0x3C+4*i); (void)kind; return r; }
static void glow(int id,float x,float y,float z,float size,int r,int gr,int b){          /* fixed place per light: the game tells lights apart by it */
    BYTE *c=gcode[id%96],*p=c; *(WORD*)p=0x24F; p+=2; p=pf(p,x); p=pf(p,y); p=pf(p,z); p=pf(p,size); p=pi(p,9); p=pi(p,0); p=pi(p,r); p=pi(p,gr); p=pi(p,b); runcmd(c); }
/* ---- models: a separate "needed" mark, so a model the mission itself needs is never let go ------------------------------------ */
static int tload(int m){ ((void(__cdecl*)(int,int))0x4087E0)(m,2); return AT(BYTE,0x8E4CD0+20*m)==1; }     /* also takes a loaded model off the list of ones that may be thrown out */
static void tfree(int m){ ((void(__cdecl*)(int))0x409C10)(m); }
static int href(DWORD pool,char* p,int size){ DWORD q=AT(DWORD,pool); int i; if(!q||!p) return 0; i=(p-*(char**)q)/size; if(i<0||i>=*(int*)(q+8)) return 0; return i<<8|((BYTE*)*(DWORD*)(q+4))[i]; }
static void pos(char* p,float* o){ char* m=*(char**)(p+0x14); memcpy(o,m?m+0x30:p+4,12); }
static char* myveh;
static int nearveh(NV* o,int max){
    DWORD q=AT(DWORD,0xB74494); char* ob; BYTE* fl; int i,n=0,sz; float p[3]; if(!q) return 0; ob=*(char**)q; fl=*(BYTE**)(q+4); sz=*(int*)(q+8);
    for(i=0;i<sz&&n<max;i++) if(!(fl[i]&0x80)){ char* v=ob+i*0xA18; if(v==myveh) continue; pos(v,p); if(fabsf(p[0]-g.x)>14||fabsf(p[1]-g.y)>14) continue; o[n].h=i<<8|fl[i]; o[n].x=p[0]; o[n].y=p[1]; o[n].z=p[2]; n++; } return n; }
static void shove(float x,float y,float z){ float* v; if(!myveh) return; v=(float*)(myveh+0x44); v[0]+=x/50; v[1]+=y/50; v[2]+=z/50; }
static int svar(int gl,int i){ return gl?AT(int,0xA49960+i):AT(int,0xA48960+4*i); }
/* ---- things of the world that are given back only if nobody else changed them meanwhile ---------------------------------------------- */
static void w_grav(float k){ (void)k; }
static void w_time(float k){ if(k>0) AT(float,0xB7CB64)=k; else if(fabsf(AT(float,0xB7CB64)-.55f)<.001f) AT(float,0xB7CB64)=1; }
static void w_traffic(float k){ static float was=-1; if(k>=0){ was=AT(float,0x8A5B20); AT(float,0x8A5B20)=k; } else if(was>=0){ if(AT(float,0x8A5B20)==0) AT(float,0x8A5B20)=was; was=-1; } }
static void w_clock(int h){ int c=AT(BYTE,0xB70153); if(h<0||c==h||(c+23)%24==h) return; op(0xC0,"ii",h,0); }
static void w_weather(int w){ if(w>=0) op(0x1B6,"i",w); else op(0x1B7,""); }
/* ---- a freshly loaded mission: numbers are replaced, and every new step gets a small waiting loop of its own --------------------------- */
static BYTE stub[8][80]; static int sgate[8],nst; static BYTE* sbase; static int lastpatch=-2; static void note(const char* f,...);
static unsigned crc32_(const BYTE* p,int n){ unsigned c=~0u; int k; while(n--){ c^=*p++; for(k=0;k<8;k++) c=c>>1^(0xEDB88320u&(0u-(c&1))); } return ~c; }
static void gate_open(int g_);
static BYTE* jmp_(BYTE* p,BYTE* to){ int v=-(int)(to-sbase); *p++=2; *p++=0; *p++=1; memcpy(p,&v,4); return p+4; }            /* negative = counted from the start of the mission */
static int patch(BYTE* base){                                       /* 1 patched now, 0 nothing to do, -1 something looks different */
    unsigned c=crc32_(base,64); int m,i,n=0,first=-1; for(m=0;m<NMIS&&sig[m]!=c;m++); if(m==NMIS) return 0;
    for(i=0;i<NEDIT;i++) if(edits[i].mis==m&&(!edits[i].hard||opt_zor)){ if(first<0){ first=1; if(!memcmp(base+edits[i].at,edits[i].now,edits[i].len)) return 0; } if(memcmp(base+edits[i].at,edits[i].was,edits[i].len)) return -1; n++; }
    for(i=0;i<NGATE;i++) if(gates[i].mis==m){ BYTE* p=base+gates[i].at; if(first<0){ first=1; if(p[0]==2&&p[1]==0&&p[2]==1) return 0; } if(memcmp(p,gates[i].was,8)) return -1; n++; }
    if(!n||(char*)stub<(char*)base) return 0; sbase=base; nst=0;
    for(i=0;i<NEDIT;i++) if(edits[i].mis==m&&(!edits[i].hard||opt_zor)) memcpy(base+edits[i].at,edits[i].now,edits[i].len);
    for(i=0;i<NGATE&&nst<8;i++) if(gates[i].mis==m){ const GATE* G=gates+i; BYTE *q=base+G->at,*p=stub[nst],*w; memset(p,0,80); if(G->post){ memcpy(p,q,G->len); p+=G->len; } w=p; *p++=1; *p++=0; *p++=4; *p++=0; p=jmp_(p,w); if(!G->post){ memcpy(p,q,G->len); p+=G->len; } jmp_(p,q+G->len); jmp_(q,stub[nst]); sgate[nst++]=i; }
    lastpatch=m; return 1; }
static int gate_at(BYTE* ip);
static void watch(BYTE* ip){                                        /* last resort: the mission stands at a new step but nobody is working on it */
    static unsigned since; unsigned t=GetTickCount(); int k=gate_at(ip); static int was=-1; if(k<0||g.gate==k||k!=was){ was=k; since=t; return; } if(t-since>6000){ note("step %d let go\n",k); gate_open(k); since=t; } }
static int gate_at(BYTE* ip){ int k; for(k=0;k<nst;k++){ int o=gates[sgate[k]].post?gates[sgate[k]].len:0; if(ip>=stub[k]+o&&ip<stub[k]+o+11) return sgate[k]; } return -1; }
static void gate_open(int g_){ int k; for(k=0;k<nst;k++) if(sgate[k]==g_){ BYTE* w=stub[k]+(gates[g_].post?gates[g_].len:0); jmp_(w+4,w+11); } }
static int rnd(int n){ static unsigned r; if(!r) r=GetTickCount()|1; r=r*1103515245u+12345u; return n>0?(int)((r>>16)%(unsigned)n):0; }
/* ---- the fan house: numbers in the save game (statistics 246-301 are not used by the game), music of its own ------------------------------ */
static void note(const char* f,...);
static int sget(int id){ return AT(int,0xB79000+4*(id-120)); } static void sset(int id,int v){ AT(int,0xB79000+4*(id-120))=v; }
static int onmis(void){ int o=AT(int,0xA476AC); return o&&AT(int,0xA49960+o)==1; }
static int roomok(void){ static int told; int i,n=0; for(i=M_ODA;i<=M_TABELA;i++) n+=AT(DWORD,0xA9B0C8+4*i)!=0; if(!told){ told=1; note("fan house: %d of 8 models known\n",n); } return n==8; }
static int guns(int* t,int max){ char* p=AT(char*,PINFO); int i,n=0; if(!p) return 0; for(i=2;i<10&&n<max;i++){ int w=*(int*)(p+0x5A0+0x1C*i); if(w>0) t[n++]=w; } return n; }
static volatile DWORD beat_; static volatile LONG want_,play_; static BYTE* wav[3];
static DWORD WINAPI player_(LPVOID x){ for(;;){ LONG w=want_; (void)x; if(GetTickCount()-beat_>700) w=0; if(w!=play_){ play_=w; if(w) PlaySoundA((char*)wav[w-1],0,SND_MEMORY|SND_ASYNC|SND_LOOP|SND_NODEFAULT); else PlaySoundA(0,0,0); } Sleep(60); } }
static void music(int k){
    static HANDLE th; if(k<0||k>3) k=0; if(k&&!wav[k-1]){ char f[MAX_PATH]; FILE* q; long n,i; BYTE* b; wsprintfA(f,"%smuzik%d.dat",dir,k); q=fopen(f,"rb"); if(!q) return; fseek(q,0,2); n=ftell(q); rewind(q); b=malloc(n); if(!b||n<100||fread(b,1,n,q)!=(size_t)n||memcmp(b,"RIFF",4)){ fclose(q); free(b); return; } fclose(q); for(i=44;i+1<n;i+=2){ short* s=(short*)(b+i); *s=(short)(*s*vol/10); } wav[k-1]=b; }
    beat_=GetTickCount(); want_=k; if(k&&!th) th=CreateThread(0,0,player_,0,0,0); }
/* ---- reading the game ------------------------------------------------------------------------------------------------------------------------ */
static int key(int vk){ return (GetAsyncKeyState(vk)&0x8000)&&GetForegroundWindow()==*(HWND*)*(DWORD*)0xC17054; }
static const char* txt(const char* k){ return ((const char*(__fastcall*)(void*,int,const char*))0x6A0050)((void*)0xC1B340,0,k); }
static char lastpass[12];
static void target(void){                                                     /* the mission's own yellow target on the radar */
    int i; float best=0; g.tgt=0; for(i=0;i<175;i++){ DWORD t=0xBA86F0+0x28*i; BYTE d=AT(BYTE,t+0x26); if((d>>2&15)!=4||!(d&2)||AT(BYTE,t+0x24)||!(AT(BYTE,t+0x25)&2)||(AT(BYTE,t+0x25)&4)) continue;
        { float x=AT(float,t+8),y=AT(float,t+12),r=d2(x,y); if(T.blip&&fabsf(x-T.ox)+fabsf(y-T.oy)<1) continue; if(r>best){ best=r; g.tx=x; g.ty=y; g.tgt=1; } } } }
static int gather(void){
    static const char* lasttxt; static int seen=-1,ph,pk,pj,still; char *p=AT(char*,PINFO),*s,*v,*m; float o[3]; int i,k,mi=-1; unsigned now=AT(unsigned,0xB7CB84);
    if(!p||!*(char**)(p+0x14)) return 0; if(now<g.now||now-g.now>6000){ if(g.now) hard_reset(); lasttxt=0; seen=-1; } g.dt=(now-g.now)*.001f; if(g.dt>.2f) g.dt=.2f; g.now=now; if(!g.now) g.now=1;
    g.gate=-1; for(s=AT(char*,0xA8B42C),i=0;s&&i<200;s=*(char**)s,i++) if(s[0xDC]) for(k=0;k<NMIS;k++) if(!_strnicmp(s+8,mis[k].name,8)){ mi=k; g.gate=gate_at(*(BYTE**)(s+0x14)); break; }
    if(mi<0&&cm>=0&&mi!=seen){ char n[12]; memcpy(n,(void*)0xA444A0,8); n[8]=0; g.passed=*mis[cm].pass&&!_stricmp(n,mis[cm].pass); } g.mission=mi; seen=mi;
    g.ped=href(0xB74490,p,0x7C4); pos(p,o); g.x=o[0]; g.y=o[1]; g.z=o[2]; g.area=AT(int,0xB72914); g.alive=AT(BYTE,PINFO+0xDC)==0&&*(float*)(p+0x540)>0;
    g.hp=*(float*)(p+0x540); g.ar=*(float*)(p+0x548); g.maxhp=(float)AT(BYTE,PINFO+0x14F); if(g.maxhp<1) g.maxhp=100; g.wep=*(int*)(p+0x5A0+0x1C*(BYTE)p[0x718]);
    v=(*(DWORD*)(p+0x46C)&0x100)?*(char**)(p+0x58C):0; myveh=v; g.veh=0; g.kind=0; g.drv=0; g.air=0; m=*(char**)((v?v:p)+0x14); if(!m) return 0;
    if(v){ static const char KD[12]={1,1,1,6,5,4,7,6,5,2,3,7}; int t=*(int*)(v+0x594),t0=*(int*)(v+0x590); if(t<0||t>11) t=t0; g.veh=href(0xB74494,v,0xA18); g.kind=t>=0&&t<12?KD[t]:7; g.drv=*(char**)(v+0x460)==p; pos(v,o); g.x=o[0]; g.y=o[1]; g.z=o[2]; g.vhp=*(float*)(v+0x4C0); if(g.kind<=3) g.air=op(0x1F3,"i",g.veh); memcpy(o,v+0x44,12); }
    else memcpy(o,p+0x44,12);
    g.vx=o[0]*50; g.vy=o[1]*50; g.vz=o[2]*50; g.spd=sqrtf(g.vx*g.vx+g.vy*g.vy+g.vz*g.vz)*3.6f; g.hx=*(float*)(m+0x10); g.hy=*(float*)(m+0x14); g.fz=*(float*)(m+0x18); g.uz=*(float*)(m+0x28); { float l=sqrtf(g.hx*g.hx+g.hy*g.hy); if(l>.01f){ g.hx/=l; g.hy/=l; } }
    g.jet=!v&&op(0xA0C,"i",0); w_grav(0); g.kills=AT(int,0xB79004); g.heads=AT(int,0xB79028); g.cars=AT(int,0xB79008);
    { char* w=((char*(__cdecl*)(int))0x56E230)(-1); g.wanted=w?*(int*)(w+0x2C):0; }
    k=((char(__fastcall*)(void*))0x53FEE0)((void*)0xB73458)&255; k=k&&v&&g.kind<=3; if(k&&!ph) g.horn++; ph=k; k=key(kPas); g.kK=k&&!pk; pk=k; k=key(kDans); g.kJ=k&&!pj; pj=k;
    { static int a[4]; g.hu=key(kKul)||key(VK_RETURN)||key(VK_SPACE); k=key(kKul)||key(VK_RETURN); g.ku=k&&!a[0]; a[0]=k; k=key('Q')||key(VK_BACK); g.kb=k&&!a[1]; a[1]=k; k=key('W')||key(VK_UP); g.kup=k&&!a[2]; a[2]=k; k=key('S')||key(VK_DOWN); g.kdn=k&&!a[3]; a[3]=k; g.hl=key('A')||key(VK_LEFT); g.hr=key('D')||key(VK_RIGHT); }
    g.scene=AT(BYTE,0xB5F851)||AT(BYTE,0xB5F852)||AT(BYTE,0xB6F065)||op(0x16B,""); k=g.alive&&!g.scene&&!AT(WORD,0xB73458+0x10E)&&!AT(BYTE,0xB7CB49); if(!k) still=0; else if(still<1000) still++; g.playing=still>12;
    target(); if(g.gate>=0&&!g.tgt&&(gates[g.gate].tx||gates[g.gate].ty)){ g.tgt=1; g.tx=gates[g.gate].tx; g.ty=gates[g.gate].ty; }
    { const char* t=AT(const char*,0xC1A7F0); if(t!=lasttxt){ lasttxt=t; if(t&&mi>=0){ int hit=-1; for(k=0;k<mis[mi].nk;k++) if(txt(mis[mi].keys[k])==t){ hit=k; break; } if(hit>=0){ g.msg=hit; g.msgn++; } } } }
    return 1; }
/* ---- harder enemies: people the mission made, of a kind that fights the player, get more health and a better aim once ------------------------- */
static void hurt(float e){ char* p=AT(char*,PINFO); float *a=(float*)(p+0x548),*h=(float*)(p+0x540); if(!p) return; if(*a>0){ float t=*a<e?*a:e; *a-=t; e-=t; } if(e>0&&*h>e+1) *h-=e; }
static void foes_run(void){
    static unsigned next,since[140]; static BYTE seen[140],done_[140]; DWORD q=AT(DWORD,0xB74490); char* ob; BYTE* fl; int i,n; if(!opt_zor||cm<0||!q||g.now<next) return; next=g.now+400; ob=*(char**)q; fl=*(BYTE**)(q+4); n=*(int*)(q+8); if(n>140) n=140;
    for(i=0;i<n;i++){ char* p=ob+i*0x7C4; int t,acc,hp; if((fl[i]&0x80)||fl[i]!=seen[i]){ seen[i]=fl[i]; done_[i]=0; since[i]=g.now; if(fl[i]&0x80) continue; } if(done_[i]||g.now-since[i]<1000||p==AT(char*,PINFO)) continue;
        if(*(BYTE*)(p+0x484)!=2){ done_[i]=1; continue; } t=*(int*)(p+0x598); done_[i]=1; if(t<1||t>31||!(foes[cm]>>t&1)) continue; hp=(int)*(float*)(p+0x540); if(hp<20||hp>600) continue;
        op(0x223,"ii",i<<8|fl[i],hp*4/3); acc=*(BYTE*)(p+0x71A); if(acc<75){ acc=acc*5/4+12; op(0x2E2,"ii",i<<8|fl[i],acc>75?75:acc); } } }
/* ---- the two hooks ---------------------------------------------------------------------------------------------------------------------------- */
static void note(const char* f,...){ va_list a; if(!lg||!opt_log) return; va_start(a,f); vfprintf(lg,f,a); va_end(a); fflush(lg); }
static void __cdecl onScripts(void){
    static int pm=-2,ptask=-1,pc; ((void(__cdecl*)(void))oldScripts)(); if(!opt_on) return; slot=0; beat_=GetTickCount(); if(opt_main){ char* s=AT(char*,0xA8B42C); int i=0; for(;s&&i<200;s=*(char**)s,i++) if(s[0xDC]&&*(BYTE**)(s+0x10)){ int r=patch(*(BYTE**)(s+0x10)); static BYTE* badb; if(r>0) note("%u  mission %s changed: %d steps\n",AT(unsigned,0xB7CB84),mis[lastpatch].name,nst); if(r<0&&badb!=*(BYTE**)(s+0x10)){ badb=*(BYTE**)(s+0x10); note("a mission looks different, left as it is\n"); } watch(*(BYTE**)(s+0x14)); break; } } if(!gather()) return; tick(); foes_run();
    if(cm!=pm){ note("%u  mission %s\n",g.now,cm>=0?mis[cm].name:"-"); pm=cm; } if(U.card!=pc){ note("%u  challenge %d (type %d) state %d\n",g.now,T.b?(ISMAIN(T.b)?1000+(int)(T.b-mb):(int)(T.b-mis[cm<0?0:cm].b)):-1,T.b?T.b->type:-1,U.card); pc=U.card; } { static int rs_=-1,pp=-1; if(R.st!=rs_){ note("%u  house state %d at %.0f %.0f %.0f area %d\n",g.now,R.st,g.x,g.y,g.z,g.area); rs_=R.st; } if(opt_room){ int p=pts(); if(p!=pp){ note("%u  points %d\n",g.now,p); pp=p; } } } (void)ptask; }
typedef struct{float x,y,z,rhw;DWORD c;float u,v;}VX; static VX vb[1536]; static int nv; static void* tex; static int ready;
static void rs(int s,int v){ void* e=AT(void*,0xC97B24); (*(int(__cdecl**)(int,void*))((char*)e+0x20))(s,(void*)v); }
static void flush(void){ if(nv){ void* e=AT(void*,0xC97B24); rs(1,*(int*)tex); (*(int(__cdecl**)(int,void*,int))((char*)e+0x30))(3,vb,nv); nv=0; } }
static void quad(float x0,float y0,float x1,float y1,float u0,float v0,float u1,float v1,unsigned a,unsigned b){
    VX* v; int i; static const char ix[6]={0,1,2,2,1,3}; if(nv>1520) flush(); v=vb+nv; for(i=0;i<6;i++){ int k=ix[i]; v[i].x=(k&1?x1:x0)-.5f; v[i].y=(k&2?y1:y0)-.5f; v[i].z=0; v[i].rhw=1; v[i].c=k&1?b:a; v[i].u=k&1?u1:u0; v[i].v=k&2?v1:v0; } nv+=6; }
static void load(void){
    char f[MAX_PATH]; int sl,ok=0; void* st; ready=-1; wsprintfA(f,"%stopalgor.dat",dir); sl=((int(__cdecl*)(const char*))0x731C80)("topalgor"); if(sl<0) goto out;
    st=((void*(__cdecl*)(int,int,const char*))0x7ECEF0)(2,1,f); if(!st) goto out; ok=((char(__cdecl*)(int,void*))0x731DD0)(sl,st); ((int(__cdecl*)(void*,void*))0x7ECE20)(st,0); if(!(ok&255)) goto out;
    ((void(__cdecl*)(int))0x731A00)(sl); ((void(__cdecl*)(void))0x7316A0)(); ((void(__cdecl*)(int))0x7319C0)(sl); ((void(__fastcall*)(void**,int,const char*))0x727270)(&tex,0,"tgor"); ((void(__cdecl*)(void))0x7316B0)(); if(tex) ready=1;
out: note("pictures: slot %d ok %d -> %s\n",sl,ok&255,ready==1?"ready":"FAILED, nothing is drawn"); if(ready<0) opt_on=0; }
static void __cdecl onHud(void){
    ((void(__cdecl*)(void))oldHud)(); if(!opt_on) return; if(!ready) load(); if(ready!=1||!U.on||AT(BYTE,0xBA67A4)||AT(BYTE,0xB7CB49)) return; SW_=AT(int,0xC17044); SH_=AT(int,0xC17048); nv=0;
    rs(6,0); rs(8,0); rs(7,2); rs(9,2); rs(2,3); rs(10,5); rs(11,6); rs(12,1); rs(14,0); rs(20,1); draw_all(); flush(); rs(1,0); rs(7,1); }
/* ---- start ------------------------------------------------------------------------------------------------------------------------------------------ */
static int wr(DWORD a,const void* d,int n){ DWORD p; if(!VirtualProtect((void*)a,n,PAGE_EXECUTE_READWRITE,&p)) return 0; memcpy((void*)a,d,n); VirtualProtect((void*)a,n,p,&p); FlushInstructionCache(GetCurrentProcess(),(void*)a,n); return 1; }
static DWORD target_of(DWORD a){ return AT(BYTE,a)==0xE8?a+5+AT(DWORD,a+1):0; }
static const struct{DWORD a;BYTE n;BYTE b[8];} CK[]={{0x469EB0,7,{0x66,0xFF,0x05,0xF4,0x47,0xA4,0x00}},{0x469EB7,3,{0x8B,0x51,0x14}},{0x409C10,5,{0x56,0x8B,0x74,0x24,0x08}},{0x6A0050,3,{0x83,0xEC,0x20}},{0x53FEE0,8,{0x66,0x83,0xB9,0x0E,0x01,0x00,0x00,0x00}},{0x558E59,3,{0xDB,0x04,0x8D}},{0x583820,5,{0xA0,0x15,0x87,0xBA,0x00}}};
/* Mod Loader and CLEO put a jump of their own at the start of some functions (6A0050 for texts). These are only called here, so that is fine as long as the jump leads to real code. */
static int hooked(DWORD a){ MEMORY_BASIC_INFORMATION mi; DWORD t; if(AT(BYTE,a)!=0xE9||(a!=0x6A0050&&a!=0x409C10&&a!=0x53FEE0)) return 0; t=a+5+AT(DWORD,a+1); if(!VirtualQuery((void*)t,&mi,sizeof mi)||mi.State!=MEM_COMMIT||!(mi.Protect&0xF0)) return 0; note("%X is hooked by another mod, fine\n",a); return 1; }
static int num_of(const char* k,int d){ char f[MAX_PATH]; wsprintfA(f,"%sTopalGorev.ini",dir); return GetPrivateProfileIntA("Ayar",k,d,f); }
static int char_of(const char* k,int d){ char f[MAX_PATH],o[8]; wsprintfA(f,"%sTopalGorev.ini",dir); GetPrivateProfileStringA("Ayar",k,"",o,8,f); return *o?(*o>='a'&&*o<='z'?*o-32:(BYTE)*o):d; }
BOOL WINAPI DllMain(HINSTANCE h,DWORD r,LPVOID x){
    if(r==DLL_PROCESS_ATTACH){ char f[MAX_PATH]; int n=GetModuleFileNameA(h,dir,MAX_PATH),i,bad=0; DWORD d; (void)x; while(n&&dir[n-1]!='\\') n--; dir[n]=0; wsprintfA(f,"%sTopalGorev.log",dir); lg=fopen(f,"w"); if(!lg) lg=fopen("NUL","w");
        opt_on=num_of("Acik",1); opt_help=num_of("Yardim",1); opt_main=num_of("Icerik",1); i=num_of("Zorluk",2); opt_zor=i>=2; opt_hard=i<=0?1.35f:i==1?1:.8f; kPas=char_of("GecTusu",'K'); kDans=char_of("DansTusu",'J'); kKul=char_of("KullanTusu",'E'); keyname[0]=(char)kKul; opt_room=num_of("Oda",1); vol=num_of("MuzikSes",5); if(vol<0)vol=0; if(vol>10)vol=10;
        memcpy(S.b+8,"topalg",7);
        for(i=0;i<(int)(sizeof CK/sizeof*CK);i++) if(memcmp((void*)CK[i].a,CK[i].b,CK[i].n)&&!hooked(CK[i].a)){ bad++; note("bytes at %X differ\n",CK[i].a); }
        oldScripts=target_of(0x53BFC7); oldHud=target_of(0x53E4FF); if(!oldScripts||!oldHud){ bad++; note("call sites differ: %X %X\n",oldScripts,oldHud); }
        if(bad||!opt_on) note("not active (%d differences, switch %d)\n",bad,opt_on); else { d=(DWORD)onScripts-0x53BFC7-5; wr(0x53BFC8,&d,4); d=(DWORD)onHud-0x53E4FF-5; wr(0x53E500,&d,4); note("active: scripts %X hud %X, %d missions\n",oldScripts,oldHud,NMIS); } }
    return TRUE; }

#ifdef SELFTEST
__declspec(dllexport) void __cdecl st_foes(int mi,int t){ cm=mi; g.now+=t; foes_run(); cm=-1; }
__declspec(dllexport) void __cdecl st_hurt(float e){ hurt(e); }
__declspec(dllexport) unsigned __cdecl st_mask(int mi){ return foes[mi]; }
__declspec(dllexport) int __cdecl st_pts(int add){ if(add) pts_add(add); return pts(); }
__declspec(dllexport) int __cdecl st_buy(int i){ g.ped=AT(int,0xA49960+12)?AT(int,0xA49960+12):g.ped; g.maxhp=(float)AT(BYTE,PINFO+0x14F); wait_gun=0; R.msg=0; buy(i); return R.msgok; }
__declspec(dllexport) int __cdecl st_f(int id,const char* f,float a,float b,float c,int i){ int o=0; if(!strcmp(f,"fffiI")) op(id,f,a,b,c,i,&o); else if(!strcmp(f,"fff")) op(id,f,a,b,c); else if(!strcmp(f,"ff")) op(id,f,a,b); return o; }
__declspec(dllexport) int __cdecl st_onmis(void){ return onmis(); }
__declspec(dllexport) int __cdecl st_room(void){ return roomok(); }
__declspec(dllexport) int __cdecl st_patch(BYTE* b,int* o){ int r=patch(b); o[0]=nst; o[1]=lastpatch; o[2]=nst?(int)stub[0]:0; o[3]=nst?sgate[0]:-1; return r; }
__declspec(dllexport) int __cdecl st_gate(BYTE* ip,int open){ int k=gate_at(ip); if(open&&k>=0) gate_open(k); return k; }
__declspec(dllexport) void __cdecl st_watch(BYTE* ip){ g.gate=-1; watch(ip); }
__declspec(dllexport) void __cdecl st_amb(int h,int w){ if(h>=0) w_clock(h); w_weather(w); }
__declspec(dllexport) int __cdecl st_op1(int id,int kind,float a,float b,float c,int i1,int i2){ int o=0; switch(kind){ case 0: op(id,"i",i1); break; case 1: op(id,"f",a); break; case 2: op(id,"ii",i1,i2); break; case 3: op(id,"fffI",a,b,c,&o); break; case 4: glow(i1,a,b,c,1.5f,200,100,50); break; case 5: return op(id,""); case 6: return op(id,"i",i1); } return o; }
__declspec(dllexport) int __cdecl st_hooks(DWORD* a){ a[0]=(DWORD)onScripts; a[1]=(DWORD)onHud; return NMIS; }
__declspec(dllexport) void __cdecl st_w(int k,float v){ if(k==0) w_time(v); if(k==2) w_traffic(v); }
__declspec(dllexport) int __cdecl st_gather(int* o){ int r=gather(); o[0]=g.mission; o[1]=g.msg; o[2]=g.msgn; o[3]=g.tgt; o[4]=(int)g.tx; o[5]=(int)g.ty; o[6]=g.kind; o[7]=(int)g.x; o[8]=g.ped; o[9]=g.playing; o[10]=g.passed; return r; }
#endif
