/* the TV in CJ's living room: the pictures of televizyon.dat follow each other on its screen, without sound. The file is only mapped, one picture (87 KB) is copied when it is its turn.
   The screen has a texture of its own (cji_tv in crlsbits); where that is not loaded or looks different nothing happens and the still picture stays */
static int opt_tv=1; static struct{const BYTE* f;int st,w,h,n,fps,len,last;void* rs;unsigned nshown;}TLV;
static void tv_open(void){
    char f[MAX_PATH]; HANDLE a,b; DWORD sz; const int* H; TLV.st=-1; wsprintfA(f,"%stelevizyon.dat",dir); a=CreateFileA(f,GENERIC_READ,FILE_SHARE_READ,0,OPEN_EXISTING,0,0); if(a==INVALID_HANDLE_VALUE){ note("televizyon.dat is missing, the TV shows one picture\n"); return; }
    sz=GetFileSize(a,0); b=CreateFileMappingA(a,0,PAGE_READONLY,0,0,0); CloseHandle(a); if(!b) return; TLV.f=MapViewOfFile(b,FILE_MAP_READ,0,0,0); CloseHandle(b); if(!TLV.f||sz<24||memcmp(TLV.f,"TTV1",4)) return;
    H=(const int*)(TLV.f+4); TLV.w=H[0]; TLV.h=H[1]; TLV.n=H[2]; TLV.fps=H[3]; TLV.len=H[4]; if(TLV.w<4||TLV.w>1024||TLV.h<4||TLV.h>1024||TLV.n<1||TLV.fps<1||TLV.fps>60||TLV.len<TLV.w*TLV.h/2||24+(double)TLV.n*TLV.len>sz) return; TLV.st=1; TLV.last=-1; note("TV: %d pictures of %d x %d\n",TLV.n,TLV.w,TLV.h); }
static void* tv_raster(void){                                               /* the screen's picture, 0 while the room is not loaded */
    int s=((int(__cdecl*)(const char*))0x731850)("crlsbits"); DWORD p=AT(DWORD,0xC8800C); void *d,*t; if(s<0||!p||s>=*(int*)(p+8)||((*(BYTE**)(p+4))[s]&0x80)) return 0; d=*(void**)(*(char**)p+0xC*s); if(!d) return 0; t=((void*(__cdecl*)(void*,const char*))0x7F39F0)(d,"cji_tv"); return t?*(void**)t:0; }
static void tv_run(void){
    void* r; IDirect3DTexture9* x; D3DSURFACE_DESC D; D3DLOCKED_RECT L; int k,lv,w,h; const BYTE* q; static unsigned chk; if(!opt_tv||TLV.st<0||g.area!=3||g.x<2480||g.x>2510||g.y<-1720||g.y>-1685){ TLV.rs=0; return; } if(!TLV.st) tv_open(); if(TLV.st!=1) return;
    k=(int)((GetTickCount()/1000.*TLV.fps)); k%=TLV.n; if(k==TLV.last&&TLV.rs) return; r=tv_raster(); if(!r){ TLV.rs=0; return; } x=*(IDirect3DTexture9**)((char*)r+AT(int,0xB4E9E0)); if(!x) return; (void)chk;
    if(r!=TLV.rs){ if(FAILED(IDirect3DTexture9_GetLevelDesc(x,0,&D))||(int)D.Width!=TLV.w||(int)D.Height!=TLV.h||D.Format!=D3DFMT_DXT1||D.Pool==D3DPOOL_DEFAULT){ note("TV: the screen looks different (%u x %u, %X, pool %d), left alone\n",D.Width,D.Height,D.Format,D.Pool); TLV.st=-1; return; } TLV.rs=r; }
    q=TLV.f+24+k*TLV.len; for(lv=0,w=TLV.w,h=TLV.h;lv<(int)IDirect3DTexture9_GetLevelCount(x);lv++,w/=2,h/=2){ int y,row=(w+3)/4*8,nr=(h+3)/4; if(q+row*nr>TLV.f+24+(k+1)*TLV.len||w<1||h<1) break; if(FAILED(IDirect3DTexture9_LockRect(x,lv,&L,0,0))) break; for(y=0;y<nr;y++) memcpy((char*)L.pBits+y*L.Pitch,q+y*row,row); IDirect3DTexture9_UnlockRect(x,lv); q+=row*nr; }
    TLV.last=k; TLV.nshown++; }
