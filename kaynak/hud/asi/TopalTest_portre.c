/* temporary: records the game's own frames, walks the menu pages, starts a new game, quits */
#define COBJMACROS
#include <windows.h>
#include <d3d9.h>
#include <stdio.h>
#define AT(T,a) (*(volatile T*)(a))
#define STATE AT(int,0xC8D4C0)
#define OUT "CALISMA\\hud\\shots6\\"
static FILE* lg; static DWORD t7,t9,tq; static int pg=-1; static DWORD lastTex;
static const int pages[]={34,33,3,27,36,9}; static const char* pn[]={"main","options","audio","display","controller","load"};
static void shot(const char* n){
    IDirect3DDevice9* d=AT(IDirect3DDevice9*,0xC97C28); IDirect3DSurface9 *b=0,*r=0,*s=0; D3DSURFACE_DESC q; D3DLOCKED_RECT l; char f[MAX_PATH]; HRESULT h;
    if(!d||FAILED(IDirect3DDevice9_GetBackBuffer(d,0,0,D3DBACKBUFFER_TYPE_MONO,&b))) return; IDirect3DSurface9_GetDesc(b,&q);
    h=IDirect3DDevice9_CreateRenderTarget(d,2560,1440,q.Format,D3DMULTISAMPLE_NONE,0,FALSE,&r,NULL);
    if(SUCCEEDED(h)) h=IDirect3DDevice9_StretchRect(d,b,NULL,r,NULL,D3DTEXF_LINEAR);
    if(SUCCEEDED(h)) h=IDirect3DDevice9_CreateOffscreenPlainSurface(d,2560,1440,q.Format,D3DPOOL_SYSTEMMEM,&s,NULL);
    if(SUCCEEDED(h)) h=IDirect3DDevice9_GetRenderTargetData(d,r,s);
    if(SUCCEEDED(h)&&SUCCEEDED(IDirect3DSurface9_LockRect(s,&l,NULL,D3DLOCK_READONLY))){
        FILE* o; int y; wsprintfA(f,OUT "%s.raw",n); o=fopen(f,"wb"); if(o){ for(y=0;y<1440;y++) fwrite((char*)l.pBits+y*l.Pitch,4,2560,o); fclose(o);} IDirect3DSurface9_UnlockRect(s); }
    fprintf(lg,"%lu shot %s %ux%u fmt %d hr %08lX\n",GetTickCount(),n,q.Width,q.Height,q.Format,h); fflush(lg);
    if(s)IDirect3DSurface9_Release(s); if(r)IDirect3DSurface9_Release(r); IDirect3DSurface9_Release(b);
}

#define PED AT(char*,0xB7CD98)
#define CW 280
#define CH 280
static int nc,ls=-1; static DWORD tc; static FILE* cf;
static void clip_(void){ /* the portrait corner, one picture after another */
    static IDirect3DSurface9 *r,*s; IDirect3DDevice9* d=AT(IDirect3DDevice9*,0xC97C28); IDirect3DSurface9* b=0; D3DSURFACE_DESC q; D3DLOCKED_RECT l; RECT c={2270,10,2270+CW,10+CH}; int y;
    if(!d||FAILED(IDirect3DDevice9_GetBackBuffer(d,0,0,D3DBACKBUFFER_TYPE_MONO,&b))) return; IDirect3DSurface9_GetDesc(b,&q);
    if(!r){ IDirect3DDevice9_CreateRenderTarget(d,q.Width,q.Height,q.Format,D3DMULTISAMPLE_NONE,0,FALSE,&r,NULL); IDirect3DDevice9_CreateOffscreenPlainSurface(d,q.Width,q.Height,q.Format,D3DPOOL_SYSTEMMEM,&s,NULL); cf=fopen(OUT "clip.raw","wb"); }
    if(r&&s&&cf&&SUCCEEDED(IDirect3DDevice9_StretchRect(d,b,NULL,r,NULL,D3DTEXF_NONE))&&SUCCEEDED(IDirect3DDevice9_GetRenderTargetData(d,r,s))&&SUCCEEDED(IDirect3DSurface9_LockRect(s,&l,&c,D3DLOCK_READONLY))){
        DWORD t=GetTickCount(); fwrite(&t,4,1,cf); for(y=0;y<CH;y++) fwrite((char*)l.pBits+y*l.Pitch,4,CW,cf); IDirect3DSurface9_UnlockRect(s); nc++; }
    IDirect3DSurface9_Release(b); if(nc%40==0&&cf) fflush(cf); }
static void give(int t,int ammo){ int m=*(int*)(((char*(__cdecl*)(int,int))0x743C60)(t,1)+0xC); if(m>0){ ((void(__cdecl*)(int,int))0x4087E0)(m,2); ((void(__cdecl*)(char))0x40EA10)(0); } if(t) ((int(__fastcall*)(void*,int,int,int,int))0x5E6080)(PED,0,t,ammo,1); ((void(__fastcall*)(void*,int,int))0x5E6280)(PED,0,t); }
static void loadslot(void){ int ok=((char(__cdecl*)(int))0x5D1380)(0); fprintf(lg,"load ok %d\n",ok&1); fflush(lg); if(!AT(BYTE,0xBA6831)) ((void(__fastcall*)(void*))0x573330)((void*)0xBA6748); AT(BYTE,0xBA68A7)=0; AT(BYTE,0xBA677A)=1; AT(BYTE,0xB72910)=0; AT(BYTE,0xBA67A8)=1; }
static void stars(int n){ ((void(__fastcall*)(void*,int,int))0x562470)(AT(void*,0xB7CD9C),0,n); }
static int st,round_; static char* veh; static DWORD tn;
#define STEP(k,ms) if(st==(k)&&now-tn>(ms)&&(st=(k)+1,tn=now,1))
static int __cdecl show(void* cam){
    DWORD now=GetTickCount(); static unsigned lastF;
    if(STATE==7){ if(!t7) t7=now; if(now-t7>1500&&pg!=13){ pg=13; loadslot(); } }
    else if(STATE==9&&PED){
        if(!t9){ t9=tn=now; AT(BYTE,0xBA67A4)=0; AT(BYTE,0xBA67A5)=0; AT(BYTE,0xBA677A)=0; fprintf(lg,"in game, round %d\n",round_); fflush(lg); if(round_) st=40; }
        STEP(0,3000){ float p[3]={2487.f,-1668.f,13.8f}; shot("t0_inside"); AT(BYTE,0xB70153)=13; AT(int,0xB72914)=0; PED[0x2F]=0; ((void(__cdecl*)(int))0x55FEC0)(0); ((void(__cdecl*)(float*))0x40EB70)(p); ((void(__fastcall*)(void*,int,float,float,float,int))0x5E4110)(PED,0,p[0],p[1],p[2],0); AT(WORD,0xC81318)=1; give(30,180); *(float*)(PED+0x548)=65.f; *(float*)(PED+0x540)=80.f; AT(int,0xB7CE50)=AT(int,0xB7CE54)=1453268; }
        if(st>=1&&st<9&&now-tc>=(DWORD)(st==1?45:80)&&nc<600){ tc=now; clip_(); }
        STEP(1,9000){ fprintf(lg,"idle done %d\n",nc); *(float*)(PED+0x548)-=25.f; }
        STEP(2,1200) stars(3);
        STEP(3,2500){ stars(0); *(float*)(PED+0x548)=0; *(float*)(PED+0x540)=20.f; }
        STEP(4,3000){ fprintf(lg,"arrest %d\n",nc); ((void(__fastcall*)(void*))0x56E5D0)((void*)0xB7CD98); }
        if(st>=5&&st<9&&AT(BYTE,0xB7CE74)!=ls){ ls=AT(BYTE,0xB7CE74); fprintf(lg,"%u player state %d clip %d\n",now,ls,nc); fflush(lg); }
        { static int k; static DWORD ts; int s=AT(BYTE,0xB7CE74); static int p; if(s!=p){ p=s; ts=now; k=0; } if(s&&k<4&&now-ts>(DWORD)(500+k*1300)){ char n[16]; wsprintfA(n,"s%d_%d",s,k++); shot(n); } }
        STEP(5,12000){ fprintf(lg,"kill %d\n",nc); *(float*)(PED+0x540)=0; ((void(__fastcall*)(void*))0x56E580)((void*)0xB7CD98); }
        STEP(6,12000) shot("after");
        STEP(7,200){ fprintf(lg,"quit\n"); fflush(lg); AT(int,0xC17050)=1; st=99; }
    }
    return ((int(__cdecl*)(void*))0x745240)(cam);
}
static DWORD WINAPI run(LPVOID x){
    int last=-1; DWORD t=GetTickCount(),t0=t;
    for(;;Sleep(50)){ int s=STATE; if(GetTickCount()-t0>130000){ fprintf(lg,"watchdog quit\n"); fflush(lg); AT(int,0xC17050)=1; t0+=600000; } if(s!=last){ last=s; t=GetTickCount(); fprintf(lg,"%lu state %d\n",t,s); fflush(lg); }
        if((s==2||s==4)&&GetTickCount()-t>2500) STATE=s+1; }
}
BOOL WINAPI DllMain(HINSTANCE h,DWORD r,LPVOID x){ if(r==DLL_PROCESS_ATTACH){ DWORD p; lg=fopen(OUT "test.log","w"); VirtualProtect((void*)0x619440,5,PAGE_EXECUTE_READWRITE,&p); *(DWORD*)0x619441=(DWORD)show-0x619445; CreateThread(0,0,run,0,0,0);} return TRUE; }
