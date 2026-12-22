#include <windows.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <setjmp.h>
static jmp_buf JB;
static DWORD keep; static void __declspec(naked) back(void){ __asm{ mov esp,keep
 popad
 ret } }
static void __declspec(naked) kick(DWORD a){ __asm{ mov eax,[esp+4]
 pushad
 mov keep,esp
 sub esp,400h
 jmp eax } }
static void put_jmp(DWORD a){ *(BYTE*)a=0xE9; *(int*)(a+1)=(int)back-(int)a-5; }
static LONG WINAPI vf(EXCEPTION_POINTERS* e){ if(e->ExceptionRecord->ExceptionCode==0xC0000005){ FILE* f=fopen("crash.txt","w"); fprintf(f,"at %p\n",e->ExceptionRecord->ExceptionAddress); fclose(f); ExitProcess(5);} return 0; }

static BYTE* AA; static HMODULE MM; static FILE* L; static int cur_,ntile; static float vec_[3]={1000,-1000,10};
static void ret_(DWORD a,int n){ DWORD o; VirtualProtect((void*)a,8,PAGE_EXECUTE_READWRITE,&o); if(n){ *(BYTE*)a=0xC2; *(WORD*)(a+1)=(WORD)n; } else *(BYTE*)a=0xC3; }
static void jmp_(DWORD a,void* f){ DWORD o; VirtualProtect((void*)a,8,PAGE_EXECUTE_READWRITE,&o); *(BYTE*)a=0xE9; *(int*)(a+1)=(int)f-(int)a-5; }
static float* __cdecl coors(int p){ (void)p; return vec_; }
static int __cdecl rset(int s,void* v){ if(s==1) cur_=(int)v; return 1; }
static int __cdecl rtri(int t,float* v,int n){ int i; float x0=1e9,y0=1e9,x1=-1e9,y1=-1e9,u0=9,u1=-9,v0=9,v1=-9; for(i=0;i<n;i++){ float* p=(float*)((char*)v+28*i); if(p[0]<x0)x0=p[0]; if(p[0]>x1)x1=p[0]; if(p[1]<y0)y0=p[1]; if(p[1]>y1)y1=p[1]; if(p[5]<u0)u0=p[5]; if(p[5]>u1)u1=p[5]; if(p[6]<v0)v0=p[6]; if(p[6]>v1)v1=p[6]; }
  if(cur_>1144||cur_<0){ fprintf(L,"atlas %.2f %.2f %.2f %.2f uv %.5f %.5f %.5f %.5f\n",x0,y0,x1,y1,u0,v0,u1,v1); return 1; } fprintf(L,"%s %d  %.2f %.2f %.2f %.2f  uv %.4f %.4f %.4f %.4f col %08X\n",cur_>=1000&&cur_<1144?"tile":"quad",cur_>=1000?cur_-1000:cur_,x0,y0,x1,y1,u0,v0,u1,v1,*(int*)((char*)v+16)); return 1; }
static int __cdecl rprim(int t,float* v,int n){ return rtri(t,v,n); }
static void* tex_[144]; static void* __cdecl first(void* d){ return d; }
static void __cdecl blips(int a){ int i; static const float W[4][2]={{0,0},{2500,-2500},{-2000,2000},{-3000,3000}}; for(i=0;i<4;i++){ float r[2],s[2]; ((void(__cdecl*)(float*,const float*))0x583530)(r,W[i]); ((void(__cdecl*)(float*,const float*))0x583480)(s,r); fprintf(L,"point %.0f %.0f -> %.2f %.2f\n",W[i][0],W[i][1],s[0],s[1]); } longjmp(JB,1); }
static void rect_(const char* n,float* r){ fprintf(L,"%s %.2f %.2f %.2f %.2f\n",n,r[0],r[1],r[2],r[3]); }
static void __cdecl drect(float* r,void* c){ rect_("rect",r); }
static void __fastcall sdraw(void* t,int e,float* r,void* c){ rect_("sprite",r); }
static void* keepcall; static BYTE* M_=(BYTE*)0xBA6748;
static LONG WINAPI vf2(EXCEPTION_POINTERS* e){ if(e->ExceptionRecord->ExceptionCode==0xC0000005){ DWORD* s=(DWORD*)e->ContextRecord->Esp; fprintf(L,"CRASH at %p addr %lX stack %lX %lX %lX %lX\n",e->ExceptionRecord->ExceptionAddress,(DWORD)e->ExceptionRecord->ExceptionInformation[1],s[0],s[1],s[2],s[3]); fclose(L); ExitProcess(5);} return 0; }
static void maps(void){ static void* eng[64]; static BYTE fl[200]; static DWORD objs[144*3]; static void* pool[8]; int i,z; L=fopen("m.txt","w"); AddVectoredExceptionHandler(1,vf2); { DWORD o; VirtualProtect((void*)0x401000,0x456000,PAGE_EXECUTE_READWRITE,&o); }
  *(int*)0xC17044=getenv("W")?atoi(getenv("W")):2560; *(int*)0xC17048=getenv("H")?atoi(getenv("H")):1440;
  for(i=0;i<64;i++) eng[i]=(void*)rset; eng[8]=(void*)rset; eng[0x30/4]=(void*)rtri; eng[0x2C/4]=(void*)rtri; eng[0x28/4]=(void*)rtri; *(void**)0xC97B24=eng;
  for(i=0;i<144;i++){ static void* tx[144]; tx[i]=(void*)(1000+i); objs[i*3]=(DWORD)&tx[i]; ((int*)0xBA8478)[i]=i; } pool[0]=objs; pool[1]=fl; *(void**)0xC8800C=pool;
  { FILE* q=fopen("yama.txt","w"); DWORD k; for(k=0x401000;k<0x857000;k++) if(AA&&*(BYTE*)k!=AA[k-0x401000]){ DWORD s=k,e=k+1; int j; while(e<0x857000&&(*(BYTE*)e!=AA[e-0x401000]||*(BYTE*)(e+1)!=AA[e+1-0x401000])) e++; if(1){ fprintf(q,"%06lX:",s); for(j=0;s+j<e&&j<24;j++) fprintf(q," %02X",*(BYTE*)(s+j)); { int d; for(j=-1;j<1;j++){ BYTE* c=(BYTE*)(s+j); if((*c==0xE8||*c==0xE9)){ d=(int)c+5+*(int*)(c+1); fprintf(q,"  ->%X(%X)",d,d-(int)MM+0x10000000); } } } fprintf(q,"\n"); } k=e; } fclose(q); }
 jmp_(0x734940,first); { static int ras[16]; static void* tex[4]; ras[3]=ras[4]=getenv("OLDMAP")?512:4096; tex[0]=ras; *(void**)0xBA6890=tex; } jmp_(0x734E90,rprim); jmp_(0x56E320,coors); jmp_(0x586650,blips); jmp_(0x727B60,drect); jmp_(0x728350,sdraw);
  ret_(0x53FB70,0); ret_(0x580750,0); ret_(0x585960,0); ret_(0x574010,0); ret_(0x588050,0); ret_(0x571D90,0); ret_(0x4087E0,0); ret_(0x4089A0,0); ret_(0x71A700,0); ret_(0x71A820,0);
  if(getenv("MPIC")){ static const char* NM[]={"back2","back8","title_pc_US","loadsc4","loadsc0","nvidia"}; static char tex[0x60]; void* sp[2]; DWORD col=0xFFFFFFFF; float r[4]={0,0,1,1}; DWORD fn=0x58FFFB+5+*(int*)0x58FFFC; int q; sp[0]=tex; for(q=0;q<6;q++){ *(int*)tex=500+q; strcpy(tex+0x10,NM[q]); fprintf(L,"%s\n",NM[q]); ((void(__fastcall*)(void*,int,float*,void*))fn)(sp,0,r,&col); } fclose(L); return; }
  M_[0x15D]=5; *(float*)(M_+0x64)=140; *(float*)(M_+0x68)=320; *(float*)(M_+0x6C)=206; M_[0x5C]=1; M_[0x78]=0; M_[0x30]=0;
  for(z=0;z<4;z++){ static const float Z[4][3]={{140,320,206},{300,200,300},{777,-100,500},{1000,-300,900}}; if(z){ M_[0x78]=1; *(float*)(M_+0x64)=Z[z][0]; *(float*)(M_+0x68)=Z[z][1]; *(float*)(M_+0x6C)=Z[z][2]; } fprintf(L,"== zoom %d\n",z); fflush(L); *(float*)0xBAA248=*(float*)0xBAA24C=0; *(float*)0xBA8314=*(float*)0x585992; *(float*)0xBA830C=0; *(float*)0xBA8308=1; *(BYTE*)0xBA8270=1; *(DWORD*)0xBA8274=1000; *(DWORD*)0xB7CB7C=90000; *(DWORD*)0xB7CB84=90000; M_[0x5B]=1; if(MM) *((BYTE*)MM+0x138688)=0; if(!setjmp(JB)) ((void(__fastcall*)(void*))(0x57BA2D+*(int*)0x57BA29))(M_); fprintf(L,"base %.3f %.3f zoom %.3f\n",*(float*)(M_+0x68),*(float*)(M_+0x6C),*(float*)(M_+0x64)); fflush(L); }
  fclose(L); }
static FILE* L0;
static void vals(const char* w){ static const DWORD A[]={0x575270,0x57533E,0x5752EE,0x575305,0x575313,0x575355,0x575363,0x57639A,0x580E13,0x580F18}; int i; fprintf(L0,"%s:",w); for(i=0;i<10;i++) fprintf(L0," %g",*(float*)*(DWORD*)A[i]); fprintf(L0,"\n"); fflush(L0); }
__declspec(dllexport) void go(void){
    FILE* lg=fopen("w.txt","w"); BYTE* a=malloc(0x456000); DWORD i,n=0; HMODULE m; FARPROC f; HWND w; WNDCLASSA wc={0}; memcpy(a,(void*)0x401000,0x456000); AA=a;
    wc.lpfnWndProc=DefWindowProcA; wc.hInstance=GetModuleHandleA(0); wc.lpszClassName="probe"; RegisterClassA(&wc); if(getenv("HUD")) fprintf(lg,"hud %p\n",LoadLibraryA("TopalHud.asi")); if(getenv("MENU")) fprintf(lg,"menu %p\n",LoadLibraryA("TopalMenu.asi")); *(int*)0xC17044=getenv("W")?atoi(getenv("W")):2560; *(int*)0xC17048=getenv("H")?atoi(getenv("H")):1440; w=CreateWindowA("probe","probe",WS_POPUP,0,0,*(int*)0xC17044,*(int*)0xC17048,0,0,wc.hInstance,0);
    if(!getenv("NOWSF")){ m=LoadLibraryA("scripts\\GTASA.WidescreenFix.asi"); fprintf(lg,"wsf %p err %lu\n",m,GetLastError()); MM=m; f=GetProcAddress(m,"InitializeASI"); fprintf(lg,"init %p\n",f); fflush(lg); if(f) f(); } if(!getenv("NOWSF")) { DWORD o; BYTE* t; int k; VirtualProtect((void*)0x748000,0x2000,PAGE_EXECUTE_READWRITE,&o); VirtualProtect((void*)0x7F7000,0x3000,PAGE_EXECUTE_READWRITE,&o); { static const DWORD H[]={0x74877C,0x748A52,0x7F7FBA,0x7F99B9}; for(k=0;k<4;k++){ int z; t=(BYTE*)H[k]+5+*(int*)(H[k]+1); fprintf(lg,"%lX -> %p:",H[k],t); for(z=0;z<48;z++) fprintf(lg," %02X",t[z]); fprintf(lg,"\n"); } } fflush(lg); AddVectoredExceptionHandler(1,vf); L0=lg; *(float*)0xC3EFA4=getenv("ASP")?(float)atof(getenv("ASP")):16.f/9; vals("before"); put_jmp(0x748781); kick(0x74877C); vals("k1"); put_jmp(0x748A57); put_jmp(0x7F7FC0); put_jmp(0x7F99BE); fprintf(lg,"one\n"); fflush(lg); kick(0x748A52); vals("k2"); fprintf(lg,"g %g %g\n",*(float*)0x859520,*(float*)0x859524); { BYTE* ob=((BYTE*(__cdecl*)(void))((BYTE*)m+0x2CF90))(); BYTE *q=*(BYTE**)(ob+0x28),*e=*(BYTE**)(ob+0x2C); int sw=*(int*)0xC17044,sh=*(int*)0xC17048,k9=0; int* pa[2]; pa[0]=&sw; pa[1]=&sh; for(;q<e;q+=0x28){ void* im=*(void**)(q+0x24); k9++; if(im) ((void(__fastcall*)(void*,int,int*,int*))(*(void***)im)[2])(im,0,pa[0],pa[1]); } fprintf(lg,"subscribers %d\n",k9); vals("k3"); } fprintf(lg,"g %g %g\n",*(float*)0x859520,*(float*)0x859524);  fprintf(lg,"two\n"); fflush(lg); fprintf(lg,"started\n"); fflush(lg); }  fprintf(lg,"go\n"); fflush(lg); maps(); fprintf(lg,"places fine\n"); fclose(lg); TerminateProcess(GetCurrentProcess(),0); }
