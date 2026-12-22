/* the picture on the screen -> a JPEG file, on the game's Direct3D 9 device.
   The game may use 2 GB in all and seldom has 15 MB left in one piece, so nothing here is large: the screen is fetched in strips of 64 rows, each strip lives in memory of its own
   and the file is written block by block in a thread. Four ways to the picture are tried in turn; foto_neden says what happened and goes to the log. */
#define COBJMACROS
#include <d3d9.h>
#include <math.h>
#include <stdio.h>
#define FS_ 64
typedef struct{int w,h,st;BYTE* s[80];char file[MAX_PATH];}FOTO_; static volatile LONG foto_st;       /* 0 nothing, 1 working, 2 saved, 3 failed */
static char foto_neden[360];
/* ---- a plain JPEG writer: three full-size colour planes, the standard tables ------------------------------------------------------------------------------ */
typedef struct{FILE* f;unsigned b;int n;}JW_;
static void jbit(JW_* j,unsigned v,int n){ j->n+=n; j->b|=v<<(24-j->n); while(j->n>7){ int c=j->b>>16&255; putc(c,j->f); if(c==255) putc(0,j->f); j->b<<=8; j->n-=8; } }
static void jdct(float* d,int s){                                            /* eight numbers, s apart (Arai, Agui, Nakajima) */
    float a0=d[0]+d[7*s],a7=d[0]-d[7*s],a1=d[s]+d[6*s],a6=d[s]-d[6*s],a2=d[2*s]+d[5*s],a5=d[2*s]-d[5*s],a3=d[3*s]+d[4*s],a4=d[3*s]-d[4*s],b0=a0+a3,b3=a0-a3,b1=a1+a2,b2=a1-a2,z1,z2,z3,z4,z5,x,y;
    d[0]=b0+b1; d[4*s]=b0-b1; z1=(b2+b3)*.707106781f; d[2*s]=b3+z1; d[6*s]=b3-z1; b0=a4+a5; b1=a5+a6; b2=a6+a7; z5=(b0-b2)*.382683433f; z2=b0*.5411961f+z5; z4=b2*1.306562965f+z5; z3=b1*.707106781f; x=a7+z3; y=a7-z3;
    d[5*s]=y+z2; d[3*s]=y-z2; d[s]=x+z4; d[7*s]=x-z4; }
static const BYTE JZ[64]={0,1,8,16,9,2,3,10,17,24,32,25,18,11,4,5,12,19,26,33,40,48,41,34,27,20,13,6,7,14,21,28,35,42,49,56,57,50,43,36,29,22,15,23,30,37,44,51,58,59,52,45,38,31,39,46,53,60,61,54,47,55,62,63};
static const BYTE JDB[2][16]={{0,1,5,1,1,1,1,1,1},{0,3,1,1,1,1,1,1,1,1,1}},JAB[2][16]={{0,2,1,3,3,2,4,3,5,5,4,4,0,0,1,0x7D},{0,2,1,2,4,4,3,4,7,5,4,4,0,1,2,0x77}};
static const BYTE JAV[2][162]={{1,2,3,0,4,17,5,18,33,49,65,6,19,81,97,7,34,113,20,50,129,145,161,8,35,66,177,193,21,82,209,240,36,51,98,114,130,9,10,22,23,24,25,26,37,38,39,40,41,42,52,53,54,55,56,57,58,67,68,69,70,71,72,73,74,83,84,85,86,87,88,89,90,99,100,101,102,103,104,105,106,115,116,117,118,119,120,121,122,131,132,133,134,135,136,137,138,146,147,148,149,150,151,152,153,154,162,163,164,165,166,167,168,169,170,178,179,180,181,182,183,184,185,186,194,195,196,197,198,199,200,201,202,210,211,212,213,214,215,216,217,218,225,226,227,228,229,230,231,232,233,234,241,242,243,244,245,246,247,248,249,250},
    {0,1,2,3,17,4,5,33,49,6,18,65,81,7,97,113,19,34,50,129,8,20,66,145,161,177,193,9,35,51,82,240,21,98,114,209,10,22,36,52,225,37,241,23,24,25,26,38,39,40,41,42,53,54,55,56,57,58,67,68,69,70,71,72,73,74,83,84,85,86,87,88,89,90,99,100,101,102,103,104,105,106,115,116,117,118,119,120,121,122,130,131,132,133,134,135,136,137,138,146,147,148,149,150,151,152,153,154,162,163,164,165,166,167,168,169,170,178,179,180,181,182,183,184,185,186,194,195,196,197,198,199,200,201,202,210,211,212,213,214,215,216,217,218,226,227,228,229,230,231,232,233,234,242,243,244,245,246,247,248,249,250}};
static const BYTE JQ[2][64]={{16,11,10,16,24,40,51,61,12,12,14,19,26,58,60,55,14,13,16,24,40,57,69,56,14,17,22,29,51,87,80,62,18,22,37,56,68,109,103,77,24,35,55,64,81,104,113,92,49,64,78,87,103,121,120,101,72,92,95,98,112,100,103,99},
    {17,18,24,47,99,99,99,99,18,21,26,66,99,99,99,99,24,26,56,99,99,99,99,99,47,66,99,99,99,99,99,99,99,99,99,99,99,99,99,99,99,99,99,99,99,99,99,99,99,99,99,99,99,99,99,99,99,99,99,99,99,99,99,99}};
typedef struct{WORD c;BYTE n;}JC_;
static void jcode(const BYTE* bits,const BYTE* v,JC_* o){ int i,k,c=0; for(i=0;i<16;i++){ for(k=0;k<bits[i];k++,c++,v++){ o[*v].c=(WORD)c; o[*v].n=(BYTE)(i+1); } c<<=1; } }
static int jval(int v,unsigned* b){ int a=v<0?-v:v,n=0; while(a){ n++; a>>=1; } *b=(unsigned)(v<0?v-1:v)&((1u<<n)-1); return n; }
static int jpg_save(const FOTO_* F,int q){
    static const float A[8]={1,1.387039845f,1.306562965f,1.175875602f,1,.785694958f,.5411961f,.275899379f}; JC_ (*dc)[256],(*ac)[256]; BYTE Q[2][64],dv[12]; float R[2][64],B[3][64]; int i,k,x,y,c,w=F->w,h=F->h,pd[3]={0},ok; JW_ j={0}; JC_* mem=calloc(4*256,sizeof(JC_)); if(!mem) return 0; dc=(void*)mem; ac=dc+2;
    j.f=fopen(F->file,"wb"); if(!j.f){ free(mem); return 0; } setvbuf(j.f,0,_IOFBF,1<<16); for(i=0;i<12;i++) dv[i]=(BYTE)i; for(c=0;c<2;c++){ jcode(JDB[c],dv,dc[c]); jcode(JAB[c],JAV[c],ac[c]); } q=q<50?5000/q:200-2*q;
    for(c=0;c<2;c++) for(i=0;i<64;i++){ k=(JQ[c][i]*q+50)/100; Q[c][i]=(BYTE)(k<1?1:k>255?255:k); R[c][i]=1/(Q[c][i]*A[i&7]*A[i>>3]*8); }
#define P1(v) putc((v)&255,j.f)
#define P2(v) (P1((v)>>8),P1(v))
    P2(0xFFD8); P2(0xFFE0); P2(16); fwrite("JFIF\0\1\1\0\0\1\0\1\0\0",1,14,j.f); for(c=0;c<2;c++){ P2(0xFFDB); P2(67); P1(c); for(i=0;i<64;i++) P1(Q[c][JZ[i]]); }
    P2(0xFFC0); P2(17); P1(8); P2(h); P2(w); P1(3); for(c=0;c<3;c++){ P1(c+1); P1(0x11); P1(c>0); }
    for(c=0;c<2;c++){ P2(0xFFC4); P2(19+12); P1(c); fwrite(JDB[c],1,16,j.f); fwrite(dv,1,12,j.f); P2(0xFFC4); P2(19+162); P1(16+c); fwrite(JAB[c],1,16,j.f); fwrite(JAV[c],1,162,j.f); }
    P2(0xFFDA); P2(12); P1(3); for(c=0;c<3;c++){ P1(c+1); P1(c?0x11:0); } P1(0); P1(63); P1(0);
    for(y=0;y<h;y+=8) for(x=0;x<w;x+=8){
        for(k=0;k<8;k++){ int Y=y+k<h?y+k:h-1; const BYTE* r=F->s[Y/FS_]+(Y%FS_)*F->st; for(i=0;i<8;i++){ const BYTE* p=r+3*(x+i<w?x+i:w-1); float b=p[0],g=p[1],rr=p[2]; B[0][8*k+i]=.299f*rr+.587f*g+.114f*b-128; B[1][8*k+i]=-.168736f*rr-.331264f*g+.5f*b; B[2][8*k+i]=.5f*rr-.418688f*g-.081312f*b; } }
        for(c=0;c<3;c++){ float* D=B[c]; int T=c>0,v[64],last=0,run=0; unsigned bt; JC_* a=ac[T]; for(i=0;i<8;i++) jdct(D+8*i,1); for(i=0;i<8;i++) jdct(D+i,8); for(i=0;i<64;i++){ float t=D[JZ[i]]*R[T][JZ[i]]; v[i]=(int)(t<0?t-.5f:t+.5f); if(v[i]) last=i; }
            k=jval(v[0]-pd[c],&bt); pd[c]=v[0]; jbit(&j,dc[T][k].c,dc[T][k].n); if(k) jbit(&j,bt,k);
            for(i=1;i<=last;i++){ if(!v[i]){ run++; continue; } while(run>15){ jbit(&j,a[0xF0].c,a[0xF0].n); run-=16; } k=jval(v[i],&bt); jbit(&j,a[run*16+k].c,a[run*16+k].n); jbit(&j,bt,k); run=0; } if(last<63) jbit(&j,a[0].c,a[0].n); } }
    jbit(&j,0x7F,7); P2(0xFFD9); ok=!ferror(j.f); if(fclose(j.f)) ok=0; free(mem); if(!ok) DeleteFileA(F->file); return ok; }
/* ---- fetching the screen ---------------------------------------------------------------------------------------------------------------------------------- */
static void foto_free(FOTO_* f){ int i; if(!f) return; for(i=0;i<80;i++) free(f->s[i]); free(f); }
static int hf_(WORD h){ int e=h>>10&31; float v; if(h&0x8000) return 0; v=e?(1+(h&1023)/1024.f)*(float)ldexp(1,e-15):0; return v>=1?255:(int)(v*255+.5f); }
static void foto_row(const BYTE* s,BYTE* o,int w,int fmt){                   /* any format a game draws on -> 24 bit */
    int x; for(x=0;x<w;x++,o+=3) switch(fmt){
        case D3DFMT_X8R8G8B8: case D3DFMT_A8R8G8B8: o[0]=s[4*x]; o[1]=s[4*x+1]; o[2]=s[4*x+2]; break; case D3DFMT_A8B8G8R8: case D3DFMT_X8B8G8R8: o[0]=s[4*x+2]; o[1]=s[4*x+1]; o[2]=s[4*x]; break;
        case D3DFMT_R5G6B5: { int c=((WORD*)s)[x]; o[0]=(BYTE)((c&31)*255/31); o[1]=(BYTE)((c>>5&63)*255/63); o[2]=(BYTE)((c>>11)*255/31); break; }
        case D3DFMT_X1R5G5B5: case D3DFMT_A1R5G5B5: { int c=((WORD*)s)[x]; o[0]=(BYTE)((c&31)*255/31); o[1]=(BYTE)((c>>5&31)*255/31); o[2]=(BYTE)((c>>10&31)*255/31); break; }
        case D3DFMT_A2R10G10B10: { DWORD c=((DWORD*)s)[x]; o[0]=(BYTE)(c>>2); o[1]=(BYTE)(c>>12); o[2]=(BYTE)(c>>22); break; } case D3DFMT_A2B10G10R10: { DWORD c=((DWORD*)s)[x]; o[2]=(BYTE)(c>>2); o[1]=(BYTE)(c>>12); o[0]=(BYTE)(c>>22); break; }
        case D3DFMT_A16B16G16R16F: { WORD* c=(WORD*)s+4*x; o[2]=(BYTE)hf_(c[0]); o[1]=(BYTE)hf_(c[1]); o[0]=(BYTE)hf_(c[2]); break; } case D3DFMT_A16B16G16R16: { WORD* c=(WORD*)s+4*x; o[2]=(BYTE)(c[0]>>8); o[1]=(BYTE)(c[1]>>8); o[0]=(BYTE)(c[2]>>8); break; } } }
static int foto_bilir(int f){ return f==D3DFMT_X8R8G8B8||f==D3DFMT_A8R8G8B8||f==D3DFMT_A8B8G8R8||f==D3DFMT_X8B8G8R8||f==D3DFMT_R5G6B5||f==D3DFMT_X1R5G5B5||f==D3DFMT_A1R5G5B5||f==D3DFMT_A2R10G10B10||f==D3DFMT_A2B10G10R10||f==D3DFMT_A16B16G16R16F||f==D3DFMT_A16B16G16R16; }
static FOTO_* foto_yeni(int w,int h){ FOTO_* f; int i; if(w<16||h<16||h>80*FS_) return 0; f=calloc(1,sizeof *f); if(!f) return 0; f->w=w; f->h=h; f->st=w*3; for(i=0;i*FS_<h;i++) if(!(f->s[i]=malloc(f->st*FS_))){ foto_free(f); return 0; } return f; }
static int foto_bos(FOTO_* f){ int i,k,lo=255,hi=0; for(i=0;i<24;i++) for(k=0;k<96;k++){ int y=(2*i+1)*f->h/48,x=(2*k+1)*f->w/192*3/3; BYTE* p=f->s[y/FS_]+(y%FS_)*f->st+3*x; int v=(p[0]+p[1]*2+p[2])/4; if(v<lo) lo=v; if(v>hi) hi=v; } return hi-lo<4; }   /* one colour all over: not a picture */
#define TRY_(w,x) if(FAILED(hr=(x))){ adim=w; goto out; }
static FOTO_* foto_yuzey(IDirect3DDevice9* dv,int yol){                      /* 1 what is being drawn on, 2 the screen's own back page */
    IDirect3DSurface9 *a=0,*full=0,*kck=0,*sy=0,*src; D3DSURFACE_DESC d={0}; FOTO_* f=0; int y,k,ok=0; HRESULT hr=0; const char* adim="-"; D3DLOCKED_RECT lr; RECT rc,r0;
    TRY_("surface",yol==1?IDirect3DDevice9_GetRenderTarget(dv,0,&a):IDirect3DDevice9_GetBackBuffer(dv,0,0,D3DBACKBUFFER_TYPE_MONO,&a)) TRY_("size",IDirect3DSurface9_GetDesc(a,&d)) if(!foto_bilir(d.Format)){ adim="format"; goto out; } src=a;
    if(d.MultiSampleType){ TRY_("page without smoothing",IDirect3DDevice9_CreateRenderTarget(dv,d.Width,d.Height,d.Format,D3DMULTISAMPLE_NONE,0,FALSE,&full,0)) TRY_("smoothing",IDirect3DDevice9_StretchRect(dv,a,0,full,0,D3DTEXF_NONE)) src=full; }
    TRY_("strip",IDirect3DDevice9_CreateRenderTarget(dv,d.Width,FS_,d.Format,D3DMULTISAMPLE_NONE,0,FALSE,&kck,0)) TRY_("strip in memory",IDirect3DDevice9_CreateOffscreenPlainSurface(dv,d.Width,FS_,d.Format,D3DPOOL_SYSTEMMEM,&sy,0)) f=foto_yeni(d.Width,d.Height); if(!f){ adim="memory"; goto out; }
    for(y=0;y<f->h;y+=FS_){ int n=f->h-y<FS_?f->h-y:FS_; SetRect(&rc,0,y,f->w,y+n); SetRect(&r0,0,0,f->w,n); TRY_("copy",IDirect3DDevice9_StretchRect(dv,src,&rc,kck,&r0,D3DTEXF_NONE)) TRY_("fetch",IDirect3DDevice9_GetRenderTargetData(dv,kck,sy)) TRY_("lock",IDirect3DSurface9_LockRect(sy,&lr,0,D3DLOCK_READONLY)) for(k=0;k<n;k++) foto_row((BYTE*)lr.pBits+k*lr.Pitch,f->s[y/FS_]+k*f->st,f->w,d.Format); IDirect3DSurface9_UnlockRect(sy); }
    ok=1; adim="fine";
out: wsprintfA(foto_neden+lstrlenA(foto_neden)," [%d: %s %lX, %ux%u form %d smooth %d]",yol,adim,hr,d.Width,d.Height,d.Format,d.MultiSampleType); if(!ok){ foto_free(f); f=0; } if(sy) IDirect3DSurface9_Release(sy); if(kck) IDirect3DSurface9_Release(kck); if(full) IDirect3DSurface9_Release(full); if(a) IDirect3DSurface9_Release(a); return f; }
static FOTO_* foto_pencere(IDirect3DDevice9* dv){                            /* 3 the way any window is copied */
    D3DDEVICE_CREATION_PARAMETERS cp={0}; HWND w; RECT r; HDC sc=0,mc=0; HBITMAP bm=0,ob=0; void* px=0; BITMAPINFO bi={0}; FOTO_* f=0; int y,k,ok=0,st; if(FAILED(IDirect3DDevice9_GetCreationParameters(dv,&cp))||!(w=cp.hFocusWindow)||!GetClientRect(w,&r)||!(sc=GetDC(w))) goto out; f=foto_yeni(r.right,r.bottom); if(!f) goto out;
    bi.bmiHeader.biSize=sizeof bi.bmiHeader; bi.bmiHeader.biWidth=f->w; bi.bmiHeader.biHeight=-FS_; bi.bmiHeader.biPlanes=1; bi.bmiHeader.biBitCount=24; st=(f->w*3+3)&~3; mc=CreateCompatibleDC(sc); bm=CreateDIBSection(sc,&bi,DIB_RGB_COLORS,&px,0,0); if(!mc||!bm) goto out; ob=SelectObject(mc,bm);
    for(y=0;y<f->h;y+=FS_){ int n=f->h-y<FS_?f->h-y:FS_; if(!BitBlt(mc,0,0,f->w,n,sc,0,y,SRCCOPY)) goto out; GdiFlush(); for(k=0;k<n;k++) memcpy(f->s[y/FS_]+k*f->st,(BYTE*)px+k*st,f->st); } ok=1;
out: wsprintfA(foto_neden+lstrlenA(foto_neden)," [3: %s]",ok?"fine":"no"); if(ob) SelectObject(mc,ob); if(bm) DeleteObject(bm); if(mc) DeleteDC(mc); if(sc) ReleaseDC(cp.hFocusWindow,sc); if(!ok){ foto_free(f); f=0; } return f; }
static DWORD WINAPI foto_thread(LPVOID x){ FOTO_* f=x; int ok=jpg_save(f,92); foto_free(f); InterlockedExchange(&foto_st,ok?2:3); return 0; }
static int foto_take(IDirect3DDevice9* dv,const char* folder){               /* 1 when the picture is on its way to the file */
    FOTO_ *f=0,*g; int i,yol; HANDLE th; foto_neden[0]=0; if(!dv||foto_st==1){ lstrcpyA(foto_neden," [no screen]"); return 0; }
    for(yol=1;yol<4;yol++){ g=yol<3?foto_yuzey(dv,yol):foto_pencere(dv); if(!g) continue; if(!foto_bos(g)){ foto_free(f); f=g; break; } lstrcatA(foto_neden," one colour"); if(f) foto_free(g); else f=g; }
    if(!f){ foto_st=3; return 0; } CreateDirectoryA(folder,0); for(i=1;i<10000;i++){ wsprintfA(f->file,"%s\\topal_%04d.jpg",folder,i); if(GetFileAttributesA(f->file)==INVALID_FILE_ATTRIBUTES) break; }
    foto_st=1; th=CreateThread(0,0x20000,foto_thread,f,STACK_SIZE_PARAM_IS_A_RESERVATION,0); if(th) CloseHandle(th); else foto_thread(f); return 1; }
