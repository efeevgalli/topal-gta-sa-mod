#include <windows.h>
#include <stdio.h>
#include <string.h>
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
__declspec(dllexport) void go(void){
    FILE* lg=fopen("w.txt","w"); BYTE* a=malloc(0x456000); DWORD i,n=0; HMODULE m; FARPROC f; HWND w; WNDCLASSA wc={0}; memcpy(a,(void*)0x401000,0x456000);
    wc.lpfnWndProc=DefWindowProcA; wc.hInstance=GetModuleHandleA(0); wc.lpszClassName="probe"; RegisterClassA(&wc); w=CreateWindowA("probe","probe",WS_POPUP,0,0,320,240,0,0,wc.hInstance,0);
    m=LoadLibraryA("scripts\\GTASA.WidescreenFix.asi"); fprintf(lg,"wsf %p err %lu\n",m,GetLastError()); f=GetProcAddress(m,"InitializeASI"); fprintf(lg,"init %p\n",f); fflush(lg); if(f) f(); { DWORD o; BYTE* t; int k; VirtualProtect((void*)0x748000,0x2000,PAGE_EXECUTE_READWRITE,&o); VirtualProtect((void*)0x7F7000,0x3000,PAGE_EXECUTE_READWRITE,&o); { static const DWORD H[]={0x74877C,0x748A52,0x7F7FBA,0x7F99B9}; for(k=0;k<4;k++){ int z; t=(BYTE*)H[k]+5+*(int*)(H[k]+1); fprintf(lg,"%lX -> %p:",H[k],t); for(z=0;z<48;z++) fprintf(lg," %02X",t[z]); fprintf(lg,"\n"); } } fflush(lg); AddVectoredExceptionHandler(1,vf); put_jmp(0x748781); kick(0x74877C); put_jmp(0x748A57); put_jmp(0x7F7FBF); put_jmp(0x7F99BE); fprintf(lg,"one\n"); fflush(lg); kick(0x748A52); fprintf(lg,"two\n"); fflush(lg); fprintf(lg,"started\n"); fflush(lg); } for(i=0;i<60;i++){ MSG q; while(PeekMessageA(&q,0,0,0,1)) DispatchMessageA(&q); Sleep(50); }
    for(i=0;i<0x456000;i++) if(a[i]!=((BYTE*)0x401000)[i]){ DWORD j=i; BYTE* p=(BYTE*)0x401000+i; int k; while(j<0x456000&&memcmp(a+j,(BYTE*)0x401000+j,8)) j++; if(getenv("ALL")||(i+0x401000>=0x573000&&i+0x401000<0x583000)||(i+0x401000>=0x728000&&i+0x401000<0x72A000)||(i+0x401000>=0x7170C0&&i+0x401000<0x7170D0)){ fprintf(lg,"%06lX:",i+0x401000); for(k=0;k<(int)(j-i)&&k<16;k++) fprintf(lg," %02X",p[k]); fprintf(lg,"\n"); } n++; i=j; }
    fprintf(lg,"places %lu\n",n); { DWORD c=0x728350+0; (void)c; } fclose(lg); TerminateProcess(GetCurrentProcess(),0); }
