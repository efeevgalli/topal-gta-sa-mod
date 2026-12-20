/* Topal Ev: the game has room for 10150 collision models and the original game leaves only five of them free.
   The house needs eight more, so the room is made bigger in memory before the game sets it aside. No game file is changed. */
#include <windows.h>
#include <stdio.h>
#define AT(T,a) (*(volatile T*)(a))
#define WANT 10600
BOOL WINAPI DllMain(HINSTANCE h,DWORD r,LPVOID x){
    char p[MAX_PATH],*e; FILE* f; int was=0,now=0,late; DWORD pr,n=WANT;
    if(r!=DLL_PROCESS_ATTACH) return TRUE;
    DisableThreadLibraryCalls(h); late=AT(DWORD,0xB744A4)!=0;
    if(AT(BYTE,0x551106)==0x68&&AT(BYTE,0x55110D)==0xE8){ was=now=AT(int,0x551107);
        if(!late&&was>=10150&&was<WANT&&VirtualProtect((void*)0x551107,4,PAGE_EXECUTE_READWRITE,&pr)){ AT(DWORD,0x551107)=n; VirtualProtect((void*)0x551107,4,pr,&pr); FlushInstructionCache(GetCurrentProcess(),(void*)0x551100,16); now=AT(int,0x551107); } }
    GetModuleFileNameA(h,p,MAX_PATH); e=strrchr(p,'.'); if(e){ strcpy(e,".log"); f=fopen(p,"w"); if(f){ fprintf(f,"collision models: room for %d -> %d%s\n",was,now,late?" (too late, already set aside)":""); fclose(f); } }
    return TRUE; }
