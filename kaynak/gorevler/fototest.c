#include <windows.h>
#include <stdio.h>
#include <stdlib.h>
#include "foto.c"
int main(void){ int ms; HWND w=CreateWindowA("STATIC","x",WS_POPUP,0,0,1600,900,0,0,0,0); IDirect3D9* d=Direct3DCreate9(D3D_SDK_VERSION); for(ms=0;ms<=4;ms+=4){ D3DPRESENT_PARAMETERS p={0}; IDirect3DDevice9* dv=0; HRESULT r; D3DRECT q={100,50,500,300}; p.BackBufferWidth=1600; p.BackBufferHeight=900; p.BackBufferFormat=D3DFMT_X8R8G8B8; p.Windowed=1; p.SwapEffect=D3DSWAPEFFECT_DISCARD; p.MultiSampleType=ms; p.EnableAutoDepthStencil=1; p.AutoDepthStencilFormat=D3DFMT_D24S8; p.hDeviceWindow=w;
      r=IDirect3D9_CreateDevice(d,0,D3DDEVTYPE_HAL,w,D3DCREATE_HARDWARE_VERTEXPROCESSING,&p,&dv); printf("ms %d device %lx\n",ms,r); if(FAILED(r)) continue; IDirect3DDevice9_BeginScene(dv); IDirect3DDevice9_Clear(dv,0,0,D3DCLEAR_TARGET,0xFF2040C0,1,0); IDirect3DDevice9_Clear(dv,1,&q,D3DCLEAR_TARGET,0xFFFFC020,1,0); { DWORD t=GetTickCount(); int ok=foto_take(dv,"fotodeneme"); printf("taken %d in %lu ms\n",ok,GetTickCount()-t); } IDirect3DDevice9_EndScene(dv); while(foto_st==1) Sleep(5); printf("state %ld\n",foto_st); IDirect3DDevice9_Release(dv); } return 0; }
