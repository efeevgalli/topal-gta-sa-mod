/* Topal menu: full-screen menu art and purple/cyan menu text. The loading screen code is the game's own.
   GTA SA 1.0 US only: every patch is applied only if the original bytes are there. */
#include <windows.h>
#include <stdio.h>
#include <string.h>
static HMODULE me; static char dir[MAX_PATH]; static FILE* lg;
static void logf_(const char* f,...){ va_list a; if(!lg) return; va_start(a,f); vfprintf(lg,f,a); va_end(a); fputc('\n',lg); fflush(lg); }

static int patch(const char* what,DWORD a,const void* old,const void* new_,int n){
    DWORD p; int same=!memcmp((void*)a,old,n);
    if(same){ VirtualProtect((void*)a,n,PAGE_EXECUTE_READWRITE,&p); memcpy((void*)a,new_,n); VirtualProtect((void*)a,n,p,&p); FlushInstructionCache(GetCurrentProcess(),(void*)a,n); }
    logf_("%-28s %08lX %s",what,a,same?"ok":"SKIPPED (bytes differ)"); return same;
}
#define P(w,a,o,n) patch(w,a,o,n,sizeof(o)-1)
static void init(void){
    char f[MAX_PATH],*s; BYTE* c;
    GetModuleFileNameA(me,dir,MAX_PATH); s=strrchr(dir,'\\'); if(s) s[1]=0;
    wsprintfA(f,"%sTopalMenu.log",dir); lg=fopen(f,"w");
    /* menu picture: use the full-screen rectangle that is already on the stack */
    P("menu full screen",0x57B9F1,"\x8D\x4C\x24\x24\x51","\x8D\x4C\x24\x34\x51");
    /* menu text: selected, normal, disabled */
    P("selected item",0x579A62,"\x68\xF1\0\0\0\x68\xCB\0\0\0\x68\xAC\0\0\0","\x68\xF6\0\0\0\x68\xDE\0\0\0\x68\x78\0\0\0");
    P("normal item",  0x579A87,"\x6A\x6B\x6A\x5A\x6A\x4A","\x6A\xE2\x6A\x92\x6A\xB2");
    P("normal item 2",0x579766,"\x6A\x6B\x6A\x5A\x6A\x4A","\x6A\xE2\x6A\x92\x6A\xB2");
    P("disabled item 1",0x579F2D,"\x6A\x2F\x6A\x1E\x6A\x0E","\x6A\x82\x6A\x4E\x6A\x60");
    P("disabled item 2",0x579FE3,"\x6A\x2F\x6A\x1E\x6A\x0E","\x6A\x82\x6A\x4E\x6A\x60");
    P("disabled item 3",0x57A038,"\x6A\x2F\x6A\x1E\x6A\x0E","\x6A\x82\x6A\x4E\x6A\x60");
    /* shared light blue / blue grey used by titles and the other menu pages */
    P("title colour",0x58FE1E,"\xC6\x46\x0C\xAC\xC6\x46\x0D\xCB\xC6\x46\x0E\xF1","\xC6\x46\x0C\x78\xC6\x46\x0D\xDE\xC6\x46\x0E\xF6");
    P("page text colour",0x58FE78,"\xC6\x46\x30\x4A\xC6\x46\x31\x5A\xC6\x46\x32\x6B","\xC6\x46\x30\xB2\xC6\x46\x31\x92\xC6\x46\x32\xE2");
    c=(BYTE*)0xBAB22C; if(c[0xC]==0xAC&&c[0xD]==0xCB){ c[0xC]=0x78; c[0xD]=0xDE; c[0xE]=0xF6; c[0x30]=0xB2; c[0x31]=0x92; c[0x32]=0xE2; logf_("colour table was already built: updated"); }
}
BOOL WINAPI DllMain(HINSTANCE h,DWORD r,LPVOID x){ if(r==DLL_PROCESS_ATTACH){ me=h; DisableThreadLibraryCalls(h); init(); } return TRUE; }
