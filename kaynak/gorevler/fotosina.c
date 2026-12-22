/* the photo saver on the real graphics card with everything the game may have: smoothing, other formats, another surface being drawn on, almost no memory left */
#include <windows.h>
#include <stdio.h>
#include <stdlib.h>
#ifdef ESKI
#include "foto_eski.c"
static char foto_neden[8];
#else
#include "foto.c"
#endif
static size_t big(void){ MEMORY_BASIC_INFORMATION m; char* p=0; size_t b=0; while(VirtualQuery(p,&m,sizeof m)){ if(m.State==MEM_FREE&&m.RegionSize>b) b=m.RegionSize; p=(char*)m.BaseAddress+m.RegionSize; if(p<(char*)m.BaseAddress||(DWORD)p>=0x7FFE0000u) break; } return b; }
static void* R_[60000]; static int nr;
static void fill(size_t mb){ size_t s; for(s=256<<20;s>=(1<<20);s/=2) while(nr<60000&&big()>(mb<<20)){ size_t w=big()-(mb<<20); w&=~0xFFFFu; if(w>s) w=s; if(w<65536) break; { void* q=VirtualAlloc(0,w,MEM_RESERVE,PAGE_NOACCESS); if(!q) break; R_[nr++]=q; } } }
static void unfill(void){ while(nr) VirtualFree(R_[--nr],0,MEM_RELEASE); }
int main(int c,char** v){
    static const struct{int ms,bf,rt;size_t mb;const char* n;}T[]={{0,22,0,0,"plain"},{2,22,0,0,"smoothing 2x"},{4,22,0,0,"smoothing 4x"},{8,22,0,0,"smoothing 8x"},{0,23,0,0,"16 bit"},{0,35,0,0,"10 bit"},{0,22,21,0,"other surface"},{0,22,113,0,"other surface, half float"},{0,22,0,13,"13 MB in one piece"},{4,22,0,13,"smoothing 4x, 13 MB"},{0,22,0,6,"6 MB in one piece"},{4,22,0,6,"smoothing 4x, 6 MB"},{0,22,0,2,"2 MB in one piece"}};
    int W=c>1?atoi(v[1]):2560,H=c>2?atoi(v[2]):1440,i,bad=0; HWND w=CreateWindowA("STATIC","x",WS_POPUP,0,0,W,H,0,0,0,0); IDirect3D9* d=Direct3DCreate9(D3D_SDK_VERSION); CreateDirectoryA("fotodeneme",0); LoadLibraryA("gdiplus.dll");
    for(i=0;i<(int)(sizeof T/sizeof*T);i++){ D3DPRESENT_PARAMETERS p={0}; IDirect3DDevice9* dv=0; IDirect3DTexture9* tx=0; IDirect3DSurface9* s=0; HRESULT r; D3DRECT q={W/10,H/10,W/2,H/2},q2={W*7/10,H*7/10,W*9/10,H*9/10}; int ok; DWORD t; size_t b; char f[64],g_[64];
        p.BackBufferWidth=W; p.BackBufferHeight=H; p.BackBufferFormat=T[i].bf; p.Windowed=1; p.SwapEffect=D3DSWAPEFFECT_DISCARD; p.MultiSampleType=T[i].ms; p.EnableAutoDepthStencil=1; p.AutoDepthStencilFormat=D3DFMT_D24S8; p.hDeviceWindow=w;
        r=IDirect3D9_CreateDevice(d,0,D3DDEVTYPE_HAL,w,D3DCREATE_HARDWARE_VERTEXPROCESSING,&p,&dv); if(FAILED(r)){ printf("%-28s the card does not offer it (%lx)\n",T[i].n,r); continue; }
        if(T[i].rt&&SUCCEEDED(IDirect3DDevice9_CreateTexture(dv,W,H,1,D3DUSAGE_RENDERTARGET,T[i].rt,D3DPOOL_DEFAULT,&tx,0))) IDirect3DTexture9_GetSurfaceLevel(tx,0,&s);
        IDirect3DDevice9_BeginScene(dv); IDirect3DDevice9_Clear(dv,0,0,D3DCLEAR_TARGET,0xFF2040C0,1,0); IDirect3DDevice9_Clear(dv,1,&q,D3DCLEAR_TARGET,0xFFFFC020,1,0); IDirect3DDevice9_Clear(dv,1,&q2,D3DCLEAR_TARGET,0xFF10E060,1,0);
        if(s){ IDirect3DDevice9_SetRenderTarget(dv,0,s); if(1){ IDirect3DDevice9_Clear(dv,0,0,D3DCLEAR_TARGET,0xFF2040C0,1,0); IDirect3DDevice9_Clear(dv,1,&q,D3DCLEAR_TARGET,0xFFFFC020,1,0); IDirect3DDevice9_Clear(dv,1,&q2,D3DCLEAR_TARGET,0xFF10E060,1,0); } }
        sprintf(f,"fotodeneme\\%02d",i); CreateDirectoryA(f,0); sprintf(g_,"%s\\topal_0001.jpg",f); DeleteFileA(g_); if(T[i].mb) fill(T[i].mb); b=big(); t=GetTickCount(); foto_st=0; ok=foto_take(dv,f); t=GetTickCount()-t; while(foto_st==1) Sleep(2); unfill();
        printf("%-28s largest free piece %4u MB: taken %d, state %ld, game stops for %lu ms  %s\n",T[i].n,(unsigned)(b>>20),ok,foto_st,t,foto_neden); if(foto_st!=2) bad++;
        IDirect3DDevice9_EndScene(dv); if(s){ IDirect3DSurface9_Release(s); IDirect3DTexture9_Release(tx); } r=IDirect3DDevice9_Release(dv); if(r) printf("   !! device still in use: %ld\n",r); }
    printf("failed: %d\n",bad); return 0; }
