#include <intrin.h>
/* test driver, only for the separate test copy of the game: own save folder, a window that never takes the focus, no sound, and commands read from a file.
   komut.txt (renamed from komut.tmp) is run line by line, a frame at a time; answers go to cevap.txt; "bitti" is the last line */
#define COBJMACROS
#include <windows.h>
#include <stdio.h>
#include <stdarg.h>
#include <math.h>
#include <d3d9.h>
#pragma comment(lib,"user32.lib")
#pragma comment(lib,"gdi32.lib")
#define AT(T,a) (*(volatile T*)(a))
#define PINFO (0xB7CD98+0x190*AT(BYTE,0xB7CD74))
static char dir[MAX_PATH]; static FILE* out; static int W=1600,H=900; static unsigned frame_;
static void say(const char* f,...){ va_list a; char p[MAX_PATH]; if(!out){ sprintf(p,"%scevap.txt",dir); out=fopen(p,"ab"); if(!out) return; } va_start(a,f); vfprintf(out,f,a); va_end(a); fflush(out); }
/* ---- script commands ---- */
static struct{BYTE b[0x200];}S; static BYTE code[64][300]; static int slot;
static int runcmd(BYTE* c){ *(BYTE**)(S.b+0x10)=c; *(BYTE**)(S.b+0x14)=c; S.b[0xC4]=1; S.b[0xC5]=0; S.b[0xC6]=0; *(WORD*)(S.b+0xD0)=0; S.b[0xD2]=0; S.b[0xDC]=0; S.b[0xC9]=0xFF; ((char(__fastcall*)(void*,int))0x469EB0)(S.b,0); return S.b[0xC5]; }
static int VAR[64]; static float* const VF=(float*)VAR;                          /* own variables: @n in a command */
static int val(char* t,int* isf){ *isf=0; if(*t=='@'){ if(t[1]=='f'){ *isf=1; return VAR[atoi(t+2)&63]; } return VAR[atoi(t+1)&63]; } if(!strcmp(t,"ped")){ char* q=AT(char*,0xB74490); char* p=AT(char*,PINFO); int i=(int)(p-*(char**)q)/0x7C4; return i<<8|((BYTE*)*(DWORD*)(q+4))[i]; }
    if(strchr(t,'.')){ float f=(float)atof(t); *isf=1; return *(int*)&f; } return (int)strtoul(t,0,0); }
static int doop(char* l){                                                                 /* op HEX arg...  : 1 1.5 "text" >n (result to own variable) */
    BYTE *c=code[slot++&63],*p=c; char* t; int n=0,i,r,f,v,o[16]; *(WORD*)p=(WORD)strtoul(l,&l,16); p+=2;
    for(;;){ while(*l==' ') l++; if(!*l) break; if(*l=='"'){ char* e=strchr(l+1,'"'); int k; if(!e) break; k=(int)(e-l-1); *p++=0xE; *p++=(BYTE)k; memcpy(p,l+1,k); p+=k; l=e+1; continue; }
        t=l; while(*l&&*l!=' ') l++; if(*l) *l++=0; if(*t=='>'){ *p++=3; *(WORD*)p=(WORD)n; p+=2; o[n]=atoi(t+1)&63; *(int*)(S.b+0x3C+4*n)=0; n++; continue; } v=val(t,&f); *p++=f?6:1; memcpy(p,&v,4); p+=4; }
    memset(p,0,8); r=runcmd(c); for(i=0;i<n;i++) VAR[o[i]]=*(int*)(S.b+0x3C+4*i); return r; }
/* ---- the vehicles: where each one appears and where it goes ---- */
static struct{ int on,id; float x,y,z; char seen; unsigned t; }K[110]; static int trk; static int nnew,ndel; static int hpop[2][8],hdel[2][8];
static int onscr(const float* p,float r){ return ((char(__cdecl*)(const float*,float))0)==0?0:0; }
static float cx_[3],cf_[3],cu_[3]; static float fov_;
static void cam(void){ char* c=(char*)0xB6F028; char* a=c+0x174+0x238*AT(BYTE,0xB6F081); memcpy(cf_,a+0x190,12); memcpy(cx_,a+0x19C,12); memcpy(cu_,a+0x1B4,12); fov_=*(float*)(a+0xB4); }
static int inview(const float* q){ float d[3],l,r[3],u[3],f,x,y,t=tanf(fov_*.5f*3.14159f/180); int i; for(i=0;i<3;i++) d[i]=q[i]-cx_[i]; f=d[0]*cf_[0]+d[1]*cf_[1]+d[2]*cf_[2]; if(f<1) return 0; r[0]=cf_[1]*cu_[2]-cf_[2]*cu_[1]; r[1]=cf_[2]*cu_[0]-cf_[0]*cu_[2]; r[2]=cf_[0]*cu_[1]-cf_[1]*cu_[0]; l=sqrtf(r[0]*r[0]+r[1]*r[1]+r[2]*r[2]); for(i=0;i<3;i++) r[i]/=l; u[0]=r[1]*cf_[2]-r[2]*cf_[1]; u[1]=r[2]*cf_[0]-r[0]*cf_[2]; u[2]=r[0]*cf_[1]-r[1]*cf_[0];
    x=(d[0]*r[0]+d[1]*r[1]+d[2]*r[2])/f/t; y=(d[0]*u[0]+d[1]*u[1]+d[2]*u[2])/f/(t*H/W); return fabsf(x)<1&&fabsf(y)<1; }
static int bin(float d){ static const float B[7]={25,45,70,100,140,200,260}; int i; for(i=0;i<7;i++) if(d<B[i]) return i; return 7; }
static void track(void){ char* q=AT(char*,0xB74494); int i; if(!q) return; cam(); for(i=0;i<110;i++){ BYTE f=(*(BYTE**)(q+4))[i]; char* v=*(char**)q+i*0xA18; int on=!(f&0x80); float d,*m; if(K[i].on&&(!on||K[i].id!=f)){ d=hypotf(K[i].x-cx_[0],K[i].y-cx_[1]); ndel++; hdel[K[i].seen][bin(d)]++; if(trk>1) say("gone %3d %5.0f m %s\n",i,d,K[i].seen?"IN VIEW":"-"); K[i].on=0; }
        if(on){ m=*(float**)(v+0x14); if(!m) continue; if(!K[i].on){ d=hypotf(m[12]-cx_[0],m[13]-cx_[1]); K[i].on=1; K[i].id=f; nnew++; { int s=inview(m+12); hpop[s][bin(d)]++; if(trk>1) say("new  %3d %5.0f m %s model %d by %d\n",i,d,s?"IN VIEW":"-",*(short*)(v+0x22),*(BYTE*)(v+0x4A4)); } } K[i].x=m[12]; K[i].y=m[13]; K[i].z=m[14]; K[i].seen=(char)inview(m+12); } } }
/* ---- picture ---- */
static IDirect3DDevice9* dev; static char shotname[200]; static int shotdiv=1;
static void shot(void){ IDirect3DSurface9 *b=0,*m=0; D3DSURFACE_DESC d; D3DLOCKED_RECT r; if(FAILED(IDirect3DDevice9_GetBackBuffer(dev,0,0,0,&b))){ say("no picture\n"); return; } IDirect3DSurface9_GetDesc(b,&d); { IDirect3DSurface9* n=0; if(d.MultiSampleType){ IDirect3DDevice9_CreateRenderTarget(dev,d.Width,d.Height,d.Format,0,0,0,&n,0); IDirect3DDevice9_StretchRect(dev,b,0,n,0,0); IDirect3DSurface9_Release(b); b=n; } }
    if(SUCCEEDED(IDirect3DDevice9_CreateOffscreenPlainSurface(dev,d.Width,d.Height,d.Format,D3DPOOL_SYSTEMMEM,&m,0))&&SUCCEEDED(IDirect3DDevice9_GetRenderTargetData(dev,b,m))&&SUCCEEDED(IDirect3DSurface9_LockRect(m,&r,0,D3DLOCK_READONLY))){ BITMAPFILEHEADER h={0}; BITMAPINFOHEADER i={0}; char p[400]; FILE* f; UINT y; sprintf(p,"%sresim\\%s.bmp",dir,shotname); f=fopen(p,"wb"); h.bfType=0x4D42; h.bfOffBits=54; h.bfSize=54+d.Width*d.Height*4; i.biSize=40; i.biWidth=d.Width; i.biHeight=-(LONG)d.Height; i.biPlanes=1; i.biBitCount=32; if(f){ fwrite(&h,14,1,f); fwrite(&i,40,1,f); for(y=0;y<d.Height;y++) fwrite((char*)r.pBits+y*r.Pitch,4,d.Width,f); fclose(f); } IDirect3DSurface9_UnlockRect(m); say("picture %s %ux%u\n",shotname,d.Width,d.Height); } else say("picture failed\n"); if(m) IDirect3DSurface9_Release(m); if(b) IDirect3DSurface9_Release(b); }
/* ---- held values: written every frame ---- */
static struct{ DWORD a; int n; DWORD v; }HV[64]; static int nh; static BYTE vk[256]; static int skip_; static float alpha=99;
static double qpf; static LARGE_INTEGER q0; static float ft[4096]; static int nf,fps_on; static int cmpf(const void* a,const void* b){ float x=*(float*)a,y=*(float*)b; return x<y?-1:x>y; }
static char* buf; static char* cur; static unsigned until;
static void state(void){ char* p=AT(char*,PINFO); say("state game %d menu %d frame %u time %u",AT(int,0xC8D4C0),AT(BYTE,0xBA67A4),frame_,AT(unsigned,0xB7CB84)); if(p&&AT(int,0xC8D4C0)==9){ char* v=*(char**)(p+0x58C); float* m=*(float**)(p+0x14); DWORD q=AT(DWORD,0xB74494); int i,n=0; for(i=0;q&&i<110;i++) n+=!((*(BYTE**)(q+4))[i]&0x80); if(m) say(" at %.1f %.1f %.1f hp %.0f ar %.0f area %d car %d",m[12],m[13],m[14],*(float*)(p+0x540),*(float*)(p+0x548),AT(int,0xB72914),(*(DWORD*)(p+0x46C)>>8&1)&&v?*(short*)(v+0x22):0); say(" cars %d hour %d:%02d cutscene %d fade %d big '%s' memory %u of %u MB onmission %d",n,AT(BYTE,0xB70153),AT(BYTE,0xB70152),AT(BYTE,0xB5F851),AT(BYTE,0xC3EFAB),(char*)0xBAACC0,AT(unsigned,0x8E4CB4)>>20,AT(unsigned,0x8A5A80)>>20,AT(int,0xA444A0)); } say("\n"); }
/* ---- who refuses a model that has been read ---- */
static FILE* tf; static unsigned tn; static void tlog(const char* w,int m,int r){ if(!tf) tf=fopen("takip.txt","w"); if(tf&&tn++<6000){ fprintf(tf,"%u %s %d -> %d\n",AT(unsigned,0xB7CB84),w,m,r); fflush(tf); } }
static void __cdecl tr1(int m){ tlog("refused after reading",m,0); ((void(__cdecl*)(int))0x4089A0)(m); } static void __cdecl tr2(int m){ tlog("refused: textures or moves missing",m,0); ((void(__cdecl*)(int))0x4089A0)(m); }
static char __cdecl tr3(void* s,int m){ char r=((char(__cdecl*)(void*,int))0x5372D0)(s,m); tlog("clump",m,r); return r; } static char __cdecl tr4(int m){ char r=((char(__cdecl*)(int))0x408000)(m); tlog("list",m,r); return r; }
static void __cdecl tr5(int m){ tlog("no room in the list",m,0); ((void(__cdecl*)(int))0x4089A0)(m); }
static void __cdecl trm(DWORD* sp){ if(sp[1]==597){ int i; char b[200]; int n=0; for(i=0;i<40&&n<150;i++){ DWORD v=sp[i]; if(i==0||v>0x401000&&v<0x856000||v>0x1560000&&v<0x1600000||v>0x50000000&&v<0x7F000000) n+=sprintf(b+n," %lX",v); } if(!tf) tf=fopen("takip.txt","w"); if(tf&&tn++<6000){ fprintf(tf,"%u removed 597, called from%s\n",AT(unsigned,0xB7CB84),b); fflush(tf); } } }
static BYTE rmt[16]; static __declspec(naked) void rmh(void){ __asm{ pushad
 lea eax,[esp+32]
 push eax
 call trm
 add esp,4
 popad
 push offset rmt
 ret } }
static void tcall(DWORD a,void* f){ DWORD p; VirtualProtect((void*)a,5,PAGE_EXECUTE_READWRITE,&p); AT(DWORD,a+1)=(DWORD)f-(a+5); }
static int dn_,dl_,sk0,sk1,izn=-1;
static int line(char* l){                                                                    /* 1: go on in the same frame */
    char c[32]; int n=0; float x; if(sscanf(l,"%31s%n",c,&n)!=1||*c=='#') return 1; l+=n; while(*l==' ') l++;
    if(!strcmp(c,"op")){ char t[300]; int r; strncpy(t,l,299); t[299]=0; r=doop(t); say("op %s = %d\n",l,r); return 1; }
    if(!strcmp(c,"call")){ DWORD f=0,p[4]={0,0,0,0},e; sscanf(l,"%lx %lx %lx %lx %lx",&f,p,p+1,p+2,p+3); __asm{ push p[12]
 push p[8]
 push p[4]
 push p[0]
 call f
 mov e,eax
 add esp,16 } say("call %lX = %ld (%lX)\n",f,(long)e,e); return 1; }
    if(!strcmp(c,"takip")){ { DWORD p; memcpy(rmt,(void*)0x4089A0,5); rmt[5]=0xE9; *(DWORD*)(rmt+6)=0x4089A5-((DWORD)rmt+10); VirtualProtect(rmt,16,PAGE_EXECUTE_READWRITE,&p); VirtualProtect((void*)0x4089A0,5,PAGE_EXECUTE_READWRITE,&p); AT(BYTE,0x4089A0)=0xE9; AT(DWORD,0x4089A1)=(DWORD)rmh-0x4089A5; } tcall(0x40C871,tr1); tcall(0x40C99A,tr2); tcall(0x40C80F,tr3); tcall(0x40C858,tr4); tcall(0x40E24B,tr5); say("watching\n"); return 1; }
    if(!strcmp(c,"v")){ int i=atoi(l); say("@%d = %d %f\n",i,VAR[i&63],VF[i&63]); return 1; }
    if(!strcmp(c,"set")){ int i,f; char t[64]; sscanf(l,"%d %63s",&i,t); VAR[i&63]=val(t,&f); return 1; }
    if(!strcmp(c,"r")||!strcmp(c,"w")||!strcmp(c,"hold")){ DWORD a,v=0; char t[8],q[64]="0"; int k,f; k=sscanf(l,"%lx %7s %63s",&a,t,q); v=val(q,&f); if(*c=='r'){ if(*t=='b') say("%lX = %d\n",a,AT(BYTE,a)); else if(*t=='s') say("%lX = %d\n",a,AT(short,a)); else if(*t=='f') say("%lX = %f\n",a,AT(float,a)); else if(*t=='z') say("%lX = %s\n",a,(char*)a); else say("%lX = %d (%X)\n",a,AT(int,a),AT(int,a)); return 1; }
        k=*t=='b'?1:*t=='s'?2:4; if(*c=='w'){ DWORD o; VirtualProtect((void*)a,k,PAGE_EXECUTE_READWRITE,&o); memcpy((void*)a,&v,k); VirtualProtect((void*)a,k,o,&o); } else if(nh<64){ HV[nh].a=a; HV[nh].n=k; HV[nh].v=v; nh++; } return 1; }
    if(!strcmp(c,"release")){ nh=0; return 1; }
    if(!strcmp(c,"wait")){ until=GetTickCount()+atoi(l); return 0; } if(!strcmp(c,"next")) return 0;
    if(!strcmp(c,"shot")){ sscanf(l,"%199s",shotname); shot(); return 0; }
    if(!strcmp(c,"state")){ state(); return 1; } if(!strcmp(c,"say")){ say("%s\n",l); return 1; }
    if(!strcmp(c,"key")){ int k,o; sscanf(l,"%i %d",&k,&o); vk[k&255]=(BYTE)o; return 1; }
    if(!strcmp(c,"skip")){ skip_=atoi(l); return 1; } if(!strcmp(c,"look")){ alpha=sscanf(l,"%f",&x)==1?x:99; return 1; }
    if(!strcmp(c,"track")){ trk=atoi(l); memset(hpop,0,sizeof hpop); memset(hdel,0,sizeof hdel); nnew=ndel=0; if(trk){ char* q=AT(char*,0xB74494); int i; memset(K,0,sizeof K); track(); memset(hpop,0,sizeof hpop); nnew=0; (void)q; (void)i; } return 1; }
    if(!strcmp(c,"tally")){ int i; static const char* B[8]={"<25","<45","<70","<100","<140","<200","<260",">260"}; say("made %d, taken %d\n  metres  made in view / out   taken in view / out\n",nnew,ndel); for(i=0;i<8;i++) say("  %-6s %6d /%4d %12d /%4d\n",B[i],hpop[1][i],hpop[0][i],hdel[1][i],hdel[0][i]); return 1; }
    if(!strcmp(c,"cars")){ char* q=AT(char*,0xB74494); char* p=AT(char*,PINFO); float* m=*(float**)(p+0x14); int i; cam(); for(i=0;i<110;i++) if(!((*(BYTE**)(q+4))[i]&0x80)){ char* v=*(char**)q+i*0xA18; float* a=*(float**)(v+0x14); if(a) say("  car %d handle %d model %d at %.1f %.1f %.1f, %.0f m, %s, hp %.0f\n",i,i<<8|(*(BYTE**)(q+4))[i],*(short*)(v+0x22),a[12],a[13],a[14],hypotf(a[12]-m[12],a[13]-m[13]),inview(a+12)?"in view":"-",*(float*)(v+0x4C0)); } return 1; }
    if(!strcmp(c,"fps")){ if(*l=='0'){ int i; float s=0; fps_on=0; qsort(ft,nf,4,cmpf); for(i=0;i<nf;i++) s+=ft[i]; if(nf) say("frames %d, mean %.2f ms (%.0f fps), 99 of 100 under %.2f ms, longest %.1f ms\n",nf,s/nf,1000*nf/s,ft[nf*99/100],ft[nf-1]); } else { fps_on=1; nf=0; } return 1; }
    if(!strcmp(c,"start")){ int k=atoi(l); char* M=(char*)0xBA6748; if(k>0){ M[0x15F]=(char)(k-1); if(!((char(__cdecl*)(int))0x5D1380)(k-1)){ say("place %d cannot be loaded\n",k); return 1; } } ((void(__fastcall*)(void*,int))0x573330)(M,0); M[0x32]=1; AT(BYTE,0xB72910)=0; if(k>0) M[0x60]=1; say("start %d\n",k); return 0; }
    if(!strcmp(c,"atla")){ sk0=sk1=0; sscanf(l,"%d %d",&sk0,&sk1); return 1; } if(!strcmp(c,"cizim")){ say("draws %d\n",dl_); return 1; } if(!strcmp(c,"iz")){ izn=atoi(l); return 1; }
    if(!strcmp(c,"quit")){ say("quit\nbitti\n"); ExitProcess(0); }
    say("? %s\n",c); return 1; }
static void step(void){
    char p[MAX_PATH],q[MAX_PATH]; int i; LARGE_INTEGER t; frame_++; QueryPerformanceCounter(&t); if(fps_on&&nf<4096&&q0.QuadPart) ft[nf++]=(float)((t.QuadPart-q0.QuadPart)*1000/qpf); q0=t; AT(int,0x8D621C)=1;
    for(i=0;i<nh;i++) memcpy((void*)HV[i].a,&HV[i].v,HV[i].n); if(alpha<90){ char* a=(char*)0xB6F028+0x174+0x238*AT(BYTE,0xB6F081); *(float*)(a+0xAC)=alpha; } if(trk&&AT(int,0xC8D4C0)==9) track();
    if(until){ if((int)(GetTickCount()-until)<0) return; until=0; }
    if(!cur){ FILE* f; long n; if(frame_%4) return; sprintf(p,"%skomut.txt",dir); f=fopen(p,"rb"); if(!f) return; fseek(f,0,2); n=ftell(f); fseek(f,0,0); free(buf); buf=malloc(n+2); n=(long)fread(buf,1,n,f); buf[n]=0; fclose(f); sprintf(q,"%skomut.old",dir); DeleteFileA(q); MoveFileA(p,q); cur=buf; }
    { static int m7; if(AT(int,0xC8D4C0)==7&&AT(BYTE,0xBA67A4)) m7++; else m7=0; if(AT(int,0xC8D4C0)<7||(AT(int,0xC8D4C0)==7&&m7<20)) return; }      /* the menu has to be there first */
    for(i=0;i<200&&cur;i++){ char* e=strchr(cur,'\n'); char* l=cur; int go; if(e){ *e=0; cur=e+1; if(e>l&&e[-1]=='\r') e[-1]=0; } else cur=0; go=line(l); if(cur&&!*cur) cur=0; if(!cur) say("bitti\n"); if(!go) break; } }
/* ---- windows ---- */
/* ---- every drawing order has a number inside its frame; any range of them can be left out, any single one described ---- */
static void slotp(void** t,int i,void* n,void** o);
static HRESULT (WINAPI *oDP)(IDirect3DDevice9*,D3DPRIMITIVETYPE,UINT,UINT),(WINAPI *oDI)(IDirect3DDevice9*,D3DPRIMITIVETYPE,INT,UINT,UINT,UINT,UINT),(WINAPI *oDU)(IDirect3DDevice9*,D3DPRIMITIVETYPE,UINT,const void*,UINT),(WINAPI *oDJ)(IDirect3DDevice9*,D3DPRIMITIVETYPE,UINT,UINT,UINT,const void*,D3DFORMAT,const void*,UINT);
static void anlat(IDirect3DDevice9* d,const char* n,int p,UINT c,DWORD* s,const void* v,UINT st){ DWORD r[12]={0}; static const int RS[12]={7,14,27,19,20,15,24,22,161,171,137,60}; IDirect3DBaseTexture9* t=0; DWORD f=0; int i,k=0; D3DMATRIX m; float w[4]={0};
    for(i=0;i<12;i++) IDirect3DDevice9_GetRenderState(d,RS[i],r+i); IDirect3DDevice9_GetTexture(d,0,&t); IDirect3DDevice9_GetFVF(d,&f); IDirect3DDevice9_GetTransform(d,D3DTS_WORLD,&m);
    say("DRAW %d %s kind %d count %u fvf %lX z %lu write %lu blend %lu %lu/%lu alphatest %lu>%lu cull %lu msaa %lu op %lu light %lu tex %p world %.1f %.1f %.1f",dn_,n,p,c,f,r[0],r[1],r[2],r[3],r[4],r[5],r[6],r[7],r[8],r[9],r[10],t,m._41,m._42,m._43);
    if(t){ D3DSURFACE_DESC e; if(IDirect3DBaseTexture9_GetType(t)==D3DRTYPE_TEXTURE&&SUCCEEDED(IDirect3DTexture9_GetLevelDesc((IDirect3DTexture9*)t,0,&e))) say(" [%ux%u form %d]",e.Width,e.Height,e.Format); IDirect3DBaseTexture9_Release(t); } say("\n  stack"); __try{ for(i=0;i<900&&k<26;i++) if((s[i]>0x401000&&s[i]<0x857000)||(s[i]>0x10000000&&s[i]<0x7FFFFFFF&&k<14)){ MEMORY_BASIC_INFORMATION b; BYTE* q=(BYTE*)s[i]; if(!VirtualQuery(q,&b,sizeof b)||b.Type!=MEM_IMAGE||!(b.Protect&0xF0)) continue; if(q[-5]!=0xE8&&q[-6]!=0xFF&&q[-3]!=0xFF&&q[-2]!=0xFF) continue; { char nm[MAX_PATH]="?"; GetModuleFileNameA((HMODULE)b.AllocationBase,nm,MAX_PATH); if((DWORD)b.AllocationBase==0x400000) say(" %lX",s[i]); else say(" %s+%lX",strrchr(nm,'\\')?strrchr(nm,'\\')+1:nm,s[i]-(DWORD)b.AllocationBase); k++; } } }__except(EXCEPTION_EXECUTE_HANDLER){} say("\n");
    if(v&&st>=16) for(i=0;i<6;i++){ const float* q=(const float*)((const char*)v+i*st); const DWORD* u=(const DWORD*)q; say("  v%d %.2f %.2f %.4f %.4f  %08lX %08lX\n",i,q[0],q[1],q[2],q[3],u[3],u[4]); } (void)w; }
#define DN(name,p,c,v,st) { int me=dn_, sk=me>=sk0&&me<sk1; if(me==izn){ izn=-1; __try{ anlat(d,name,p,c,(DWORD*)_AddressOfReturnAddress(),v,st); }__except(EXCEPTION_EXECUTE_HANDLER){ say(" broke\n"); } } dn_++; if(sk) return D3D_OK; }
static HRESULT WINAPI nDP(IDirect3DDevice9* d,D3DPRIMITIVETYPE p,UINT a,UINT c){ DN("buffer",p,c,0,0) return oDP(d,p,a,c); }
static HRESULT WINAPI nDI(IDirect3DDevice9* d,D3DPRIMITIVETYPE p,INT a,UINT b,UINT c,UINT e,UINT f){ DN("indexed",p,f,0,0) return oDI(d,p,a,b,c,e,f); }
static HRESULT WINAPI nDU(IDirect3DDevice9* d,D3DPRIMITIVETYPE p,UINT c,const void* v,UINT s){ DN("direct",p,c,v,s) return oDU(d,p,c,v,s); }
static HRESULT WINAPI nDJ(IDirect3DDevice9* d,D3DPRIMITIVETYPE p,UINT a,UINT b,UINT c,const void* i,D3DFORMAT f,const void* v,UINT s){ DN("direct indexed",p,c,v,s) return oDJ(d,p,a,b,c,i,f,v,s); }
static void cizimkanca(IDirect3DDevice9* d){ void** v=*(void***)d; if(v[81]==(void*)nDP) return; slotp(v,81,nDP,(void**)&oDP); slotp(v,82,nDI,(void**)&oDI); slotp(v,83,nDU,(void**)&oDU); slotp(v,84,nDJ,(void**)&oDJ); }
static HRESULT (WINAPI *oCreate)(IDirect3D9*,UINT,D3DDEVTYPE,HWND,DWORD,D3DPRESENT_PARAMETERS*,IDirect3DDevice9**); static HRESULT (WINAPI *oReset)(IDirect3DDevice9*,D3DPRESENT_PARAMETERS*); static HRESULT (WINAPI *oPresent)(IDirect3DDevice9*,const RECT*,const RECT*,HWND,const RGNDATA*);
static void slotp(void** t,int i,void* n,void** o){ DWORD x; if(t[i]==n) return; VirtualProtect(t+i,4,PAGE_EXECUTE_READWRITE,&x); *o=t[i]; t[i]=n; VirtualProtect(t+i,4,x,&x); }
static void win(D3DPRESENT_PARAMETERS* p,HWND w){ if(!w) w=p->hDeviceWindow; say("device %ux%u windowed %d format %d\n",p->BackBufferWidth,p->BackBufferHeight,p->Windowed,p->BackBufferFormat); p->Windowed=1; p->FullScreen_RefreshRateInHz=0; if(p->BackBufferFormat==D3DFMT_R5G6B5) p->BackBufferFormat=D3DFMT_X8R8G8B8; W=p->BackBufferWidth; H=p->BackBufferHeight; if(w){ SetWindowLongA(w,GWL_STYLE,WS_POPUP|WS_VISIBLE); SetWindowLongA(w,GWL_EXSTYLE,WS_EX_NOACTIVATE|WS_EX_TOOLWINDOW); SetWindowPos(w,HWND_BOTTOM,0,0,W,H,SWP_NOACTIVATE|SWP_FRAMECHANGED); } }
static HRESULT WINAPI nPresent(IDirect3DDevice9* d,const RECT* a,const RECT* b,HWND c,const RGNDATA* e){ dev=d; dl_=dn_; dn_=0; __try{ step(); }__except(say("driver fault %lX at frame %u\n",GetExceptionCode(),frame_),EXCEPTION_EXECUTE_HANDLER){ cur=0; say("bitti\n"); } return oPresent(d,a,b,c,e); }
static HRESULT WINAPI nReset(IDirect3DDevice9* d,D3DPRESENT_PARAMETERS* p){ win(p,0); return oReset(d,p); }
static HRESULT WINAPI nCreate(IDirect3D9* o,UINT a,D3DDEVTYPE t,HWND w,DWORD f,D3DPRESENT_PARAMETERS* p,IDirect3DDevice9** r){ HRESULT h; win(p,w); h=oCreate(o,a,t,w,f,p,r); say("device made: %lX\n",h); if(SUCCEEDED(h)){ void** v=*(void***)*r; slotp(v,16,nReset,(void**)&oReset); slotp(v,17,nPresent,(void**)&oPresent); cizimkanca(*r); } return h; }
static LONG (WINAPI *oReg)(HKEY,LPCSTR,LPDWORD,LPDWORD,LPBYTE,LPDWORD); static LONG WINAPI nReg(HKEY k,LPCSTR n,LPDWORD a,LPDWORD t,LPBYTE d,LPDWORD c){ if(n&&!strcmp(n,"Personal")&&d){ sprintf((char*)d,"%skullanici",dir); return 0; } return oReg(k,n,a,t,d,c); }
static HWND (WINAPI *oWin)(DWORD,LPCSTR,LPCSTR,DWORD,int,int,int,int,HWND,HMENU,HINSTANCE,LPVOID); static HWND WINAPI nWin(DWORD x,LPCSTR c,LPCSTR n,DWORD s,int a,int b,int w,int h,HWND p,HMENU m,HINSTANCE i,LPVOID q){ return oWin(x|WS_EX_NOACTIVATE|WS_EX_TOOLWINDOW,c,n,(s&~WS_VISIBLE)|WS_POPUP,a,b,w,h,p,m,i,q); }
static BOOL WINAPI nShow(HWND w,int c){ (void)c; return ShowWindow(w,SW_SHOWNOACTIVATE); } static BOOL WINAPI nFore(HWND w){ (void)w; return TRUE; } static BOOL WINAPI nClip(const RECT* r){ (void)r; return TRUE; } static BOOL WINAPI nCur(int x,int y){ (void)x; (void)y; return TRUE; }
static SHORT WINAPI nKey(int k){ return vk[k&255]?(SHORT)0x8001:0; } static HWND WINAPI nGet(void){ DWORD g=AT(DWORD,0xC17054); return g?*(HWND*)g:0; }
static void iat(DWORD a,void* n,void** o){ DWORD x; VirtualProtect((void*)a,4,PAGE_EXECUTE_READWRITE,&x); if(o) *o=*(void**)a; *(void**)a=n; VirtualProtect((void*)a,4,x,&x); }
static void modiat(HMODULE m,const char* f,void* n){ BYTE* b=(BYTE*)m; IMAGE_NT_HEADERS* h=(void*)(b+((IMAGE_DOS_HEADER*)b)->e_lfanew); IMAGE_IMPORT_DESCRIPTOR* d=(void*)(b+h->OptionalHeader.DataDirectory[1].VirtualAddress); if((BYTE*)d==b) return; for(;d->Name;d++){ DWORD *o=(DWORD*)(b+(d->OriginalFirstThunk?d->OriginalFirstThunk:d->FirstThunk)),*t=(DWORD*)(b+d->FirstThunk); for(;*o;o++,t++) if(!(*o>>31)&&!strcmp((char*)b+*o+2,f)) iat((DWORD)t,n,0); } }
static LONG WINAPI fault(EXCEPTION_POINTERS* e){ static int n; DWORD c=e->ExceptionRecord->ExceptionCode; if((c==0xC0000005||c==0xC0000094||c==0xC000001D||c==0xC00000FD)&&n<12){ DWORD* s=(DWORD*)e->ContextRecord->Esp; char m[MAX_PATH]="?"; MEMORY_BASIC_INFORMATION b; int i; n++; if(VirtualQuery((void*)e->ContextRecord->Eip,&b,sizeof b)) GetModuleFileNameA((HMODULE)b.AllocationBase,m,MAX_PATH); say("FAULT %lX at %lX (%s, base %p) address %lX eax %lX ecx %lX esi %lX stack",c,e->ContextRecord->Eip,strrchr(m,'\\')?strrchr(m,'\\')+1:m,b.AllocationBase,(DWORD)e->ExceptionRecord->ExceptionInformation[1],e->ContextRecord->Eax,e->ContextRecord->Ecx,e->ContextRecord->Esi); __try{ for(i=0;i<160;i++) if(s[i]>0x401000&&s[i]<0x857000) say(" %lX",s[i]); }__except(EXCEPTION_EXECUTE_HANDLER){} say("\n"); } return EXCEPTION_CONTINUE_SEARCH; }
static IDirect3D9* (WINAPI *oMk)(UINT); static IDirect3D9* WINAPI nMk(UINT v){ IDirect3D9* o=oMk(v); say("d3d made %p\n",o); if(o) slotp(*(void***)o,16,nCreate,(void**)&oCreate); return o; }
static FARPROC (WINAPI *oGpa)(HMODULE,LPCSTR); static FARPROC WINAPI nGpa(HMODULE m,LPCSTR n){ FARPROC f=oGpa(m,n); if((DWORD)n>0xFFFF&&!strcmp(n,"Direct3DCreate9")&&f){ oMk=(void*)f; return (FARPROC)nMk; } return f; }
static char __cdecl skipkey(void){ return (char)(skip_!=0); }
static DWORD WINAPI late(LPVOID x){ int i; (void)x; for(i=0;i<600;i++){ static const char* N[]={"TopalGorev.asi","TopalSilah.asi","TopalIsaret.asi","TopalHud.asi"}; int k,ok=0; for(k=0;k<4;k++){ HMODULE m=GetModuleHandleA(N[k]); if(m){ modiat(m,"GetAsyncKeyState",nKey); modiat(m,"GetForegroundWindow",nGet); ok++; } } if(ok==4) break; Sleep(100); } return 0; }
static void imm(DWORD a,DWORD v,int n){ DWORD x; VirtualProtect((void*)a,n,PAGE_EXECUTE_READWRITE,&x); memcpy((void*)a,&v,n); VirtualProtect((void*)a,n,x,&x); }
/* ---- nothing of this copy may touch the user's own "GTA San Andreas User Files": every open/delete/move there goes to the copy's folder ---- */
static void* det(void* f,void* n){ BYTE* p=(BYTE*)f; DWORD x; BYTE* t; int i; for(i=0;i<8&&p;i++){ if(p[0]==0xFF&&p[1]==0x25) p=*(BYTE**)*(DWORD*)(p+2); else if(p[0]==0xE9) p=p+5+*(int*)(p+1); else break; } if(!p||memcmp(p,"\x8B\xFF\x55\x8B\xEC",5)){ say("GUARD FAILED %p %02X %02X %02X\n",p,p?p[0]:0,p?p[1]:0,p?p[2]:0); return 0; } t=VirtualAlloc(0,32,MEM_COMMIT|MEM_RESERVE,PAGE_EXECUTE_READWRITE); memcpy(t,p,5); t[5]=0xE9; *(DWORD*)(t+6)=(DWORD)(p+5)-((DWORD)t+10); VirtualProtect(p,5,PAGE_EXECUTE_READWRITE,&x); p[0]=0xE9; *(DWORD*)(p+1)=(DWORD)n-((DWORD)p+5); VirtualProtect(p,5,x,&x); return t; }
static int moved; static const WCHAR* rw(LPCWSTR s,WCHAR* o){ const WCHAR* p; WCHAR d[MAX_PATH]; if(!s||!(p=wcsstr(s,L"GTA San Andreas User Files"))) return s; MultiByteToWideChar(CP_ACP,0,dir,-1,d,MAX_PATH); if(wcsstr(s,L"Topal_deneme_oyun")) return s; _snwprintf(o,MAX_PATH,L"%skullanici\\%s",d,p); moved++; return o; }
static const char* ra(LPCSTR s,char* o){ const char* p; if(!s||!(p=strstr(s,"GTA San Andreas User Files"))||strstr(s,"Topal_deneme_oyun")) return s; _snprintf(o,MAX_PATH,"%skullanici\\%s",dir,p); moved++; return o; }
static HANDLE (WINAPI *oCFA)(LPCSTR,DWORD,DWORD,LPSECURITY_ATTRIBUTES,DWORD,DWORD,HANDLE); static HANDLE WINAPI nCFA(LPCSTR s,DWORD a,DWORD b,LPSECURITY_ATTRIBUTES c,DWORD d,DWORD e,HANDLE f){ char o[MAX_PATH]; return oCFA(ra(s,o),a,b,c,d,e,f); }
static HANDLE (WINAPI *oCFW)(LPCWSTR,DWORD,DWORD,LPSECURITY_ATTRIBUTES,DWORD,DWORD,HANDLE); static HANDLE WINAPI nCFW(LPCWSTR s,DWORD a,DWORD b,LPSECURITY_ATTRIBUTES c,DWORD d,DWORD e,HANDLE f){ WCHAR o[MAX_PATH]; return oCFW(rw(s,o),a,b,c,d,e,f); }
static BOOL (WINAPI *oDFA)(LPCSTR); static BOOL WINAPI nDFA(LPCSTR s){ char o[MAX_PATH]; return oDFA(ra(s,o)); }
static BOOL (WINAPI *oDFW)(LPCWSTR); static BOOL WINAPI nDFW(LPCWSTR s){ WCHAR o[MAX_PATH]; return oDFW(rw(s,o)); }
static BOOL (WINAPI *oMVA)(LPCSTR,LPCSTR,DWORD); static BOOL WINAPI nMVA(LPCSTR s,LPCSTR t,DWORD f){ char o[MAX_PATH],q[MAX_PATH]; return oMVA(ra(s,o),ra(t,q),f); }
static BOOL (WINAPI *oMVW)(LPCWSTR,LPCWSTR,DWORD); static BOOL WINAPI nMVW(LPCWSTR s,LPCWSTR t,DWORD f){ WCHAR o[MAX_PATH],q[MAX_PATH]; return oMVW(rw(s,o),rw(t,q),f); }
static BOOL (WINAPI *oSDA)(LPCSTR); static BOOL WINAPI nSDA(LPCSTR s){ char o[MAX_PATH]; return oSDA(ra(s,o)); }
static BOOL (WINAPI *oSDW)(LPCWSTR); static BOOL WINAPI nSDW(LPCWSTR s){ WCHAR o[MAX_PATH]; return oSDW(rw(s,o)); }
static BOOL (WINAPI *oCDA)(LPCSTR,LPSECURITY_ATTRIBUTES); static BOOL WINAPI nCDA(LPCSTR s,LPSECURITY_ATTRIBUTES a){ char o[MAX_PATH]; return oCDA(ra(s,o),a); }
static void* gp(HMODULE k,const char* n){ void* f=(void*)GetProcAddress(k,n); if(!f) f=(void*)GetProcAddress(GetModuleHandleA("kernel32.dll"),n); if(!f) say("no %s\n",n); return f; }
static int guard(void){ HMODULE k=GetModuleHandleA("kernelbase.dll"); return (oSDA=det(gp(k,"SetCurrentDirectoryA"),nSDA))&&(oSDW=det(gp(k,"SetCurrentDirectoryW"),nSDW))&&(oCDA=det(gp(k,"CreateDirectoryA"),nCDA))&&(oCFA=det(gp(k,"CreateFileA"),nCFA))&&(oCFW=det(gp(k,"CreateFileW"),nCFW))&&(oDFA=det(gp(k,"DeleteFileA"),nDFA))&&(oDFW=det(gp(k,"DeleteFileW"),nDFW))&&(oMVA=det(gp(k,"MoveFileExA"),nMVA))&&(oMVW=det(gp(k,"MoveFileExW"),nMVW)); }
BOOL WINAPI DllMain(HINSTANCE h,DWORD r,LPVOID z){ (void)z; if(r==DLL_PROCESS_ATTACH){ char* e; HMODULE d; IDirect3D9* (WINAPI*mk)(UINT); IDirect3D9* o; LARGE_INTEGER q; GetModuleFileNameA(h,dir,MAX_PATH); e=strrchr(dir,'\\'); if(e) e[1]=0; if(!strstr(dir,"Topal_deneme_oyun")) return FALSE; QueryPerformanceFrequency(&q); qpf=(double)q.QuadPart; say("driver on\n"); if(!guard()){ say("GUARD MISSING: closing\n"); if(out) fflush(out); ExitProcess(9); } AddVectoredExceptionHandler(1,fault);
        iat(0x85800C,nReg,(void**)&oReg); iat(0x8582E8,nWin,(void**)&oWin); iat(0x858278,nShow,0); iat(0x8582B8,nFore,0); iat(0x858294,nClip,0); iat(0x858300,nCur,0); imm(0x747FB6,1,4); imm(0x74805A,1,4); AT(int,0xC920CC)=1;
        { DWORD j=(DWORD)skipkey-0x4D5D10-5; imm(0x4D5D11,j,4); imm(0x4D5D10,0xE9,1); }
        modiat(GetModuleHandleA(0),"GetProcAddress",nGpa); oGpa=(void*)GetProcAddress; (void)d; (void)mk; (void)o; CreateThread(0,0,late,0,0,0); } return TRUE; }
