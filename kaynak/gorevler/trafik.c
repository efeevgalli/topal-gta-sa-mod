/* more cars on the roads, made and removed further away, and never removed only because the camera looked up or down.
   The game makes cars on a ring of 160 m * (70 / angle of the picture): with the wide angle of the driving camera that is under 120 m, in plain view.
   A car out of the picture is taken away beyond 45 m, also one right in front. Included by TopalGorev.c; the numbers of the game are replaced by ours in place */
static int opt_trafik=2;
static struct{ int ok; float spawn,smin,cammin,keep,parts,full,cull; float mine; int calm,n; unsigned next; float dx,dy; }TF={0,160,150,120,170,45,70,150,1};
static const struct{DWORD a;BYTE b[8];BYTE n;BYTE at;float* to;}TP[]={
    {0x43040D,{0xD8,0x0D,0x70,0x89,0x85,0x00},6,2,&TF.spawn},{0x431A22,{0xD8,0x0D,0x28,0x8A,0x85,0x00},6,2,&TF.smin},{0x431A7A,{0xD8,0x0D,0xB0,0x8B,0x85,0x00},6,2,&TF.cammin},{0x4250EE,{0xD8,0x0D,0x98,0x8F,0x85,0x00},6,2,&TF.keep},
    {0x73290A,{0xD8,0x0D,0xB4,0x8C,0x85,0x00},6,2,&TF.parts},{0x732924,{0xD8,0x0D,0xE0,0x8C,0x85,0x00},6,2,&TF.full},{0x73293E,{0xD8,0x0D,0x28,0x8A,0x85,0x00},6,2,&TF.cull},
    {0x4319FA,{0x68,0x00,0x00,0x2A,0x43},5,1,0},{0x4250DE,{0xC7,0x44,0x24,0x34,0x00,0x00,0x34,0x42},8,4,0},{0x430433,{0x68,0x00,0x00,0x18,0x42},5,1,0},{0x431B14,{0xD8,0x0D,0xB4,0x8C,0x85,0x00},6,2,0}};
static const DWORD TCALL[4]={0x43199F,0x425057,0x4252B3,0x4253B1};             /* here the game asks whether a car is in the picture */
static float tf_near=45;
/* in front of the camera (whatever its tilt) or of the car that is driven: such a car counts as seen */
static int tf_ahead(const char* v){
    const char *p=AT(char*,PINFO),*m,*c; const float *f=(float*)(0xB6F028+0x174+0x238*AT(BYTE,0xB6F081)+0x190),*q; float x,y,r,l; if(!p||!v||AT(BYTE,0xB5F851)) return 0;
    c=(*(DWORD*)(p+0x46C)&0x100)?*(char**)(p+0x58C):0; m=*(char**)((c?c:p)+0x14); if(!m) return 0; q=*(char**)(v+0x14)?(float*)(*(char**)(v+0x14)+0x30):(float*)(v+4); x=q[0]-*(float*)(m+0x30); y=q[1]-*(float*)(m+0x34); r=sqrtf(x*x+y*y); if(r<1) return 1;
    l=sqrtf(f[0]*f[0]+f[1]*f[1]); if(l>.0001f&&(x*f[0]+y*f[1])>.42f*r*l) return 1; if(!c||c==v) return 0; f=(float*)(m+0x10); l=sqrtf(f[0]*f[0]+f[1]*f[1]); return l>.2f&&(x*f[0]+y*f[1])>.64f*r*l; }
static int __fastcall tf_seen(char* v){ if(((char(__fastcall*)(void*))0x534540)(v)) return 1; return tf_ahead(v); }
static void imm(DWORD a,float v){ if(AT(float,a)!=v) AT(float,a)=v; }
static int tf_start(void){
    int i; DWORD o; for(i=0;i<(int)(sizeof TP/sizeof*TP);i++) if(memcmp((void*)TP[i].a,TP[i].b,TP[i].n)) return 0; for(i=0;i<4;i++) if(target_of(TCALL[i])!=0x534540) return 0;
    for(i=0;i<(int)(sizeof TP/sizeof*TP);i++){ if(!VirtualProtect((void*)TP[i].a,8,PAGE_EXECUTE_READWRITE,&o)) return 0; }
    for(i=0;i<(int)(sizeof TP/sizeof*TP);i++) if(TP[i].to) AT(float*,TP[i].a+TP[i].at)=TP[i].to; AT(float*,0x431B16)=&tf_near; for(i=0;i<4;i++){ o=(DWORD)tf_seen-TCALL[i]-5; wr(TCALL[i]+1,&o,4); } FlushInstructionCache(GetCurrentProcess(),0,0); return TF.ok=1; }
/* once a frame. W the wished multiplier: 1.45 makes cars at 232 m, keeps them to 246 m and draws them to 307 m at any angle of the picture */
static void tf_run(int mission,int driving){
    float m=AT(float,0xB6F11C),W=opt_trafik>=2?1.45f:1.2f,k,D=AT(float,0x8A5B20),pop=0,T,l,x,y; const float* f; int i; unsigned now=AT(unsigned,0xB7CB84); if(!TF.ok) return;
    if(now<TF.next-2000||now>=TF.next){ DWORD q=AT(DWORD,0xB74494); TF.next=now+500; TF.n=0; if(q){ BYTE* b=*(BYTE**)(q+4); int n=*(int*)(q+8); for(i=0;i<n;i++) TF.n+=!(b[i]&0x80); } if(TF.n>80) TF.calm=1; else if(TF.n<66) TF.calm=0; }      /* the game has room for 110 vehicles */
    k=m>.1f&&m<W&&!TF.calm&&!AT(BYTE,0xB5F851)?W/m:1; if(k>2.4f) k=2.4f; TF.spawn=160*k; TF.smin=150*k; TF.cammin=120*k; TF.keep=170*k; TF.cull=150*k; TF.full=70*(k>1.5f?1.5f:k); TF.parts=45*(k>1.5f?1.5f:k);
    imm(0x4319FB,170*k); i=k>1.01f; imm(0x4250E2,i?95.f:45.f); imm(0x430434,i?72.f:38.f); tf_near=i?82.f:45.f;
    /* the number of cars: only while no mission or scene set a number of its own */
    if(D==1||D==TF.mine){ for(i=0;i<4;i++) pop+=AT(float,0xC0BC30+4*i); T=pop*(mission?(opt_trafik>=2?1.6f:1.3f):(opt_trafik>=2?2.2f:1.6f)); if(T>30) T=30; D=pop>.5f&&T>pop&&!TF.calm?T/pop:1; TF.mine=D; AT(float,0x8A5B20)=D; }
    if(AT(int,0x8A5B24)==12&&!TF.calm) AT(int,0x8A5B24)=30; else if(AT(int,0x8A5B24)==30&&TF.calm) AT(int,0x8A5B24)=12;
    /* the ground of the road ahead has to be there before a car can stand on it. A request of a mission comes first */
    if(k<=1.01f||AT(int,0xB72914)){ TF.dx=TF.dy=0; return; } f=(float*)(0xB6F028+0x174+0x238*AT(BYTE,0xB6F081)+0x190); { char* p=AT(char*,PINFO),*c,*w; if(!p) return; c=driving?*(char**)(p+0x58C):0; w=*(char**)((c?c:p)+0x14); if(!w) return; if(c) f=(float*)(w+0x10);
        l=sqrtf(f[0]*f[0]+f[1]*f[1]); if(l<.05f) return; x=f[0]/l; y=f[1]/l; l=AT(float,0xB7CB5C)/(c?60:130); if(l>1) l=1; TF.dx+=(x-TF.dx)*l; TF.dy+=(y-TF.dy)*l; if(!AT(BYTE,0x965558)){ float at[3]; at[0]=*(float*)(w+0x30)+TF.dx*200; at[1]=*(float*)(w+0x34)+TF.dy*200; at[2]=*(float*)(w+0x38); ((void(__cdecl*)(const float*,int))0x4103A0)(at,0); } } }   /* noted for this frame only: the loader keeps it as long as it is asked for */
static void tf_note(void){ static unsigned at; if(g.now<at&&at-g.now<60000) return; at=g.now+30000; note("%u  cars: %d driving, %d parked, %d in all; %.0f by the hour x %.2f; made at %.0f m\n",g.now,AT(int,0x969094),AT(int,0x9690A0),TF.n,AT(float,0xC0BC30)+AT(float,0xC0BC34)+AT(float,0xC0BC38)+AT(float,0xC0BC3C),AT(float,0x8A5B20),TF.spawn*AT(float,0xB6F11C)); }
