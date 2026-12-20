/* loads the collision file of the house with the game's own code, with as little room left as in the real game */
#include <windows.h>
#include <stdio.h>
#define AT(T,a) (*(volatile T*)(a))
static LONG WINAPI uef(EXCEPTION_POINTERS* e){ if(e->ExceptionRecord->ExceptionCode!=0xC0000005) return 0; printf("   CRASH at %p writing %p\n",e->ExceptionRecord->ExceptionAddress,(void*)e->ExceptionRecord->ExceptionInformation[1]); { DWORD* q=(DWORD*)e->ContextRecord->Esp; int i; for(i=0;i<40;i++) if(q[i]>0x401000&&q[i]<0x1580000) printf("   from %lX\n",q[i]); } fflush(stdout); ExitProcess(3); return 0; }
static void* __cdecl al(int n){ return calloc(1,n+64); } static void __cdecl nop_(void){}
static int __fastcall zero_(void* t,int e){ return 0; } static void* vt_[32];
static int __cdecl up(int c){ return c>='a'&&c<='z'?c-32:c; }
static void jmp(DWORD a,void* t){ AT(BYTE,a)=0xE9; AT(DWORD,a+1)=(DWORD)t-a-5; }
static int child(char** v){
    FILE* f=fopen(v[1],"rb"); BYTE h[4096]; IMAGE_NT_HEADERS32* nt; IMAGE_SECTION_HEADER* s; int i,n,used=atoi(v[4]),size,freeb=0; BYTE* d; static BYTE mi[8][0x40]; DWORD* po;
    AddVectoredExceptionHandler(1,uef); fread(h,1,4096,f); nt=(void*)(h+((IMAGE_DOS_HEADER*)h)->e_lfanew); s=IMAGE_FIRST_SECTION(nt); for(i=0;i<nt->FileHeader.NumberOfSections;i++){ DWORD k=s[i].SizeOfRawData; if(s[i].Misc.VirtualSize&&k>s[i].Misc.VirtualSize) k=s[i].Misc.VirtualSize; if(!k) continue; fseek(f,s[i].PointerToRawData,0); fread((void*)(0x400000+s[i].VirtualAddress),1,k,f); } fclose(f);
    if(v[3][0]!='-'&&!LoadLibraryA(v[3])){ printf("cannot load %s\n",v[3]); return 2; }
    jmp(0x82119A,al); jmp(0x72F420,al); jmp(0x410820,nop_); jmp(0x53CF49+AT(DWORD,0x53CF45),up);
    ((void(__cdecl*)(void))0x550F10)(); po=(DWORD*)AT(DWORD,0xB744A4); size=po[2]; printf("   room for %d collision models\n",size);
    for(i=0;i<used;i++) if(!((void*(__cdecl*)(int))0x40FC30)(0x30)){ printf("   full after %d\n",i); return 4; }
    f=fopen(v[2],"rb"); fseek(f,0,2); n=ftell(f); rewind(f); d=calloc(1,n+64); fread(d,1,n,f); fclose(f);
    { BYTE* p=d; for(i=0;i<8;i++){ char nm[24]={0}; memcpy(nm,p+8,22); *(DWORD*)(mi[i]+4)=((DWORD(__cdecl*)(char*))0x53CF30)(nm); mi[i][0x12]=0x80; { int q; for(q=0;q<32;q++) vt_[q]=zero_; } *(DWORD*)mi[i]=(DWORD)vt_; AT(DWORD,0xA9B0C8+4* *(WORD*)(p+30))=(DWORD)mi[i]; p+=8+*(DWORD*)(p+4); } }
    ((void(__cdecl*)(void*,int,int))0x5B5000)(d,n,252);
    for(i=0;i<8;i++){ BYTE* c=*(BYTE**)(mi[i]+0x14); printf("   %d: radius %.2f boxes %d\n",18801+i,c?*(float*)(c+0x24):-1,c&&*(BYTE**)(c+0x2C)?*(WORD*)(*(BYTE**)(c+0x2C)+2):0); if(!c) return 5; }
    { /* a look straight down at the floor, with the game's own routine: which light do people standing there get */
      static float ln[8],mt[18]; static BYTE cp[0x40]; float far_=1,k; BYTE* c=*(BYTE**)(mi[0]+0x14); int hit; AT(DWORD,0x9659F8)|=1; ln[0]=0; ln[1]=-4.3f; ln[2]=1.2f; ln[4]=0; ln[5]=-4.3f; ln[6]=-.4f; mt[0]=mt[5]=mt[10]=1;
      hit=((char(__cdecl*)(float*,float*,void*,void*,float*,int,int))0x417950)(ln,mt,c,cp,&far_,0,0)&255; k=((cp[0x25]&15)/30.f)*.95f+.05f; printf("   floor hit %d at height %.2f, floor light %02X -> people lit %.0f%%\n",hit,*(float*)(cp+8),cp[0x25],k*100); }
    po=(DWORD*)AT(DWORD,0xB744A4); for(i=0;i<size;i++) freeb+=((BYTE*)po[1])[i]>>7; printf("   still free: %d\n",freeb); fflush(stdout); return 0; }
int main(int c,char** v){ char cmd[1200]; int t; STARTUPINFOA si={sizeof si}; PROCESS_INFORMATION p; DWORD r; void* a; if(c>5) return child(v);
    for(t=0;t<60;t++){ wsprintfA(cmd,"evhost.exe \"%s\" \"%s\" \"%s\" %s child",v[1],v[2],v[3],v[4]); if(!CreateProcessA("evhost.exe",cmd,0,0,0,CREATE_SUSPENDED,0,0,&si,&p)) return 9; a=VirtualAllocEx(p.hProcess,(void*)0x400000,0x1180000,MEM_RESERVE|MEM_COMMIT,PAGE_EXECUTE_READWRITE); if(!a){ TerminateProcess(p.hProcess,0); WaitForSingleObject(p.hProcess,5000); continue; } ResumeThread(p.hThread); WaitForSingleObject(p.hProcess,20000); GetExitCodeProcess(p.hProcess,&r); printf("   exit %lX\n",r); return r; } printf("no free place\n"); return 8; }
