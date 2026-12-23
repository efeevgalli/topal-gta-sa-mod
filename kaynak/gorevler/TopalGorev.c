/* Topal Gorevler for GTA San Andreas 1.0 US: new steps inside the story missions and optional extras on top of them. The
   game's own mission file is not touched: a mission is changed in memory, after the game has loaded it. Every address is checked first; if anything looks different the add-on switches itself off. */
#include <windows.h>
#include <mmsystem.h>
#include <stdlib.h>
#include "logic.c"
#include "draw.c"
#include "poz.c"
#include "foto.c"
#define AT(T,a) (*(volatile T*)(a))
#define PINFO (0xB7CD98+0x190*AT(BYTE,0xB7CD74))
static FILE* lg; static char dir[MAX_PATH]; static DWORD oldScripts,oldHud; static int opt_on=1,opt_log=1,kPas='K',kDans='J',kKul='E',kTel='T',kKay=VK_F6,vol=5;
/* ---- one script command from C: a tiny private script whose code is built on the fly ------------------------------------- */
static struct{BYTE b[0x200];}S; static BYTE code[64][160],gcode[96][64]; static int slot;
static int runcmd(BYTE* c){
    *(BYTE**)(S.b+0x10)=c; *(BYTE**)(S.b+0x14)=c; S.b[0xC4]=1; S.b[0xC5]=0; S.b[0xC6]=0; *(WORD*)(S.b+0xD0)=0; S.b[0xD2]=0; S.b[0xDC]=0;
    S.b[0xC9]=0xFF;   /* an ordinary script. With 0 here the game takes our first result number for a person as soon as somebody is given a task, and crashes */
    ((char(__fastcall*)(void*,int))0x469EB0)(S.b,0); return S.b[0xC5]; }
static BYTE* pi(BYTE* p,int v){ *p++=1; memcpy(p,&v,4); return p+4; } static BYTE* pf(BYTE* p,float v){ *p++=6; memcpy(p,&v,4); return p+4; }
static int op(int id,const char* f,...){
    BYTE *c=code[slot++&63],*p=c; va_list a; int n=0,i,r; void* out[8]; char kind[8]; const char* q; memset(c,0,160); *(WORD*)p=(WORD)id; p+=2; va_start(a,f);
    for(q=f;*q;q++) switch(*q){ case 'i': p=pi(p,va_arg(a,int)); break; case 'f': p=pf(p,(float)va_arg(a,double)); break;
        case 's': { const char* s=va_arg(a,const char*); int l=lstrlenA(s); *p++=0xE; *p++=(BYTE)l; memcpy(p,s,l); p+=l; break; }
        default: *p++=3; *(WORD*)p=(WORD)n; p+=2; kind[n]=*q; out[n]=va_arg(a,void*); *(int*)(S.b+0x3C+4*n)=0; n++; }
    va_end(a); r=runcmd(c); for(i=0;i<n;i++) *(int*)out[i]=*(int*)(S.b+0x3C+4*i); (void)kind; return r; }
static void glow(int id,float x,float y,float z,float size,int r,int gr,int b){          /* fixed place per light: the game tells lights apart by it */
    if(T.b){ int ek=!ISMAIN(T.b); if(r==72&&gr==214&&b>=240){ r=ek?214:255; gr=ek?160:186; b=ek?255:36; } else if(r==176&&gr==66){ r=ek?176:255; gr=ek?72:236; b=ek?255:170; } else if(ek&&r==255&&gr==190&&b==60){ r=176; gr=72; b=255; } }     /* same colours as the marks: gold is the way of the story, violet an extra */
    BYTE *c=gcode[id%96],*p=c; *(WORD*)p=0x24F; p+=2; p=pf(p,x); p=pf(p,y); p=pf(p,z); p=pf(p,size); p=pi(p,9); p=pi(p,0); p=pi(p,r); p=pi(p,gr); p=pi(p,b); runcmd(c); }
static BYTE mcode[8][64]; static void mark(int id,float x,float y,float z,float rad){       /* the game's own red column: it also knows its columns by the place of the command */
    BYTE *c=mcode[id&7],*p=c; *(WORD*)p=0xFE; p+=2; p=pi(p,g.ped); p=pf(p,x); p=pf(p,y); p=pf(p,z); p=pf(p,rad); p=pf(p,rad); p=pf(p,2.f); p=pi(p,1); runcmd(c); }
/* ---- models: a separate "needed" mark, so a model the mission itself needs is never let go ------------------------------------ */
static int tload(int m){ ((void(__cdecl*)(int,int))0x4087E0)(m,2|8); return AT(BYTE,0x8E4CD0+20*m)==1; }     /* also takes a loaded model off the list of ones that may be thrown out. 8: every picture the game drops the police cars, police men, SWAT, FBI and army of "another town" or another wanted level; without this mark a model that is still being read is dropped with them, over and over, for up to 50 s */
static void tfree(int m){ ((void(__cdecl*)(int))0x409C10)(m); }
static int href(DWORD pool,char* p,int size){ DWORD q=AT(DWORD,pool); int i; if(!q||!p) return 0; i=(p-*(char**)q)/size; if(i<0||i>=*(int*)(q+8)) return 0; return i<<8|((BYTE*)*(DWORD*)(q+4))[i]; }
static void pos(char* p,float* o){ char* m=*(char**)(p+0x14); memcpy(o,m?m+0x30:p+4,12); }
static char* myveh;
static int nearveh(NV* o,int max){
    DWORD q=AT(DWORD,0xB74494); char* ob; BYTE* fl; int i,n=0,sz; float p[3]; if(!q) return 0; ob=*(char**)q; fl=*(BYTE**)(q+4); sz=*(int*)(q+8);
    for(i=0;i<sz&&n<max;i++) if(!(fl[i]&0x80)){ char* v=ob+i*0xA18; if(v==myveh) continue; pos(v,p); if(fabsf(p[0]-g.x)>14||fabsf(p[1]-g.y)>14) continue; o[n].h=i<<8|fl[i]; o[n].x=p[0]; o[n].y=p[1]; o[n].z=p[2]; n++; } return n; }
static void shove(float x,float y,float z){ float* v; if(!myveh) return; v=(float*)(myveh+0x44); v[0]+=x/50; v[1]+=y/50; v[2]+=z/50; }
static int svar(int gl,int i){ return gl?AT(int,0xA49960+i):AT(int,0xA48960+4*i); } static float svarf(int gl,int i){ return gl?AT(float,0xA49960+i):AT(float,0xA48960+4*i); }
/* ---- things of the world that are given back only if nobody else changed them meanwhile ---------------------------------------------- */
static void w_grav(float k){ (void)k; }
static void w_time(float k){ if(k>0) AT(float,0xB7CB64)=k; else if(fabsf(AT(float,0xB7CB64)-.55f)<.001f) AT(float,0xB7CB64)=1; }
static void w_traffic(float k){ static float was=-1; if(k>=0){ if(was<0) was=AT(float,0x8A5B20); AT(float,0x8A5B20)=k; } else if(was>=0){ if(AT(float,0x8A5B20)==0) AT(float,0x8A5B20)=was; was=-1; } }
static void w_clock(int h){ int c=AT(BYTE,0xB70153); if(h<0||c==h||(c+23)%24==h) return; op(0xC0,"ii",h,0); }
/* while a step is played the hour, the weather and the mission's own countdown stand still. The minute is never set back: the game takes that for a new hour and picks other weather */
static void w_still(int on){ static int had; static BYTE was; if(on){ if(!had){ had=1; was=AT(BYTE,0xBA18D9); } AT(BYTE,0xBA18D9)=1; AT(DWORD,0xB70158)=AT(DWORD,0xB7CB84); { float v=AT(float,0xC8130C)-.02f; AT(float,0xC8130C)=v>0?v:0; } } else if(had){ had=0; AT(BYTE,0xBA18D9)=was; } }
static void w_weather(int w){ if(w>=0) op(0x1B6,"i",w); else op(0x1B7,""); }
/* ---- a freshly loaded mission: numbers are replaced, and every new step gets a small waiting loop of its own --------------------------- */
static BYTE stub[8][80]; static int sgate[8],nst; static BYTE* sbase; static int lastpatch=-2; static void note(const char* f,...);
static unsigned crc32_(const BYTE* p,int n){ unsigned c=~0u; int k; while(n--){ c^=*p++; for(k=0;k<8;k++) c=c>>1^(0xEDB88320u&(0u-(c&1))); } return ~c; }
static void gate_open(int g_);
static BYTE* jmp_(BYTE* p,BYTE* to){ int v=-(int)(to-sbase); *p++=2; *p++=0; *p++=1; memcpy(p,&v,4); return p+4; }            /* negative = counted from the start of the mission */
static int patch(BYTE* base){                                       /* 1 patched now, 0 nothing to do, -1 something looks different */
    unsigned c=crc32_(base,64); int m,i,n=0,first=-1; for(m=0;m<NMIS&&sig[m]!=c;m++); if(m==NMIS) return 0;
    for(i=0;i<NEDIT;i++) if(edits[i].mis==m&&(!edits[i].hard||opt_zor)){ if(first<0){ first=1; if(!memcmp(base+edits[i].at,edits[i].now,edits[i].len)) return 0; } if(memcmp(base+edits[i].at,edits[i].was,edits[i].len)) return -1; n++; }
    for(i=0;i<NGATE;i++) if(gates[i].mis==m){ BYTE* p=base+gates[i].at; if(first<0){ first=1; if(p[0]==2&&p[1]==0&&p[2]==1) return 0; } if(memcmp(p,gates[i].was,8)) return -1; n++; }
    if(!n||(char*)stub<(char*)base) return 0; sbase=base; nst=0;
    for(i=0;i<NEDIT;i++) if(edits[i].mis==m&&(!edits[i].hard||opt_zor)) memcpy(base+edits[i].at,edits[i].now,edits[i].len);
    for(i=0;i<NGATE&&nst<8;i++) if(gates[i].mis==m){ const GATE* G=gates+i; BYTE *q=base+G->at,*p=stub[nst],*w; memset(p,0,80); if(G->post){ memcpy(p,q,G->len); p+=G->len; } w=p; *p++=1; *p++=0; *p++=4; *p++=0; p=jmp_(p,w); if(!G->post){ memcpy(p,q,G->len); p+=G->len; } jmp_(p,q+G->len); jmp_(q,stub[nst]); sgate[nst++]=i; }
    lastpatch=m; return 1; }
static int gate_at(BYTE* ip);
static void watch(BYTE* ip){                                        /* last resort: the mission stands at a new step but nobody is working on it */
    static unsigned since; unsigned t=GetTickCount(); int k=gate_at(ip); static int was=-1; if(k<0||g.gate==k||k!=was){ was=k; since=t; return; } if(t-since>6000){ note("step %d let go\n",k); gate_open(k); since=t; } }
static int gate_at(BYTE* ip){ int k; for(k=0;k<nst;k++){ int o=gates[sgate[k]].post?gates[sgate[k]].len:0; if(ip>=stub[k]+o&&ip<stub[k]+o+11) return sgate[k]; } return -1; }
static void gate_open(int g_){ int k; for(k=0;k<nst;k++) if(sgate[k]==g_){ BYTE* w=stub[k]+(gates[g_].post?gates[g_].len:0); jmp_(w+4,w+11); } }
static int rnd(int n){ static unsigned r; if(!r) r=GetTickCount()|1; r=r*1103515245u+12345u; return n>0?(int)((r>>16)%(unsigned)n):0; }
/* ---- the fan house: numbers in the save game (see SLOT), music of its own ------------------------------ */
static void note(const char* f,...);
/* our numbers 290-298 live in statistics that kept a name (safes cracked, furniture, drugs sold ...) but that neither the program nor any script touches, and that are 0 in a
   finished game. Up to 22 December they stood in 290-298 themselves, which turned out to be the results of the races from "Dam Rider" on: those saves are moved over */
static const BYTE SLOT[12]={192,193,203,204,217,218,226,227,201,196,197,207};       /* the last three: found figures, Grove Street */
#define STATI(n) AT(int,0xB78E20+4*(n))
static int sget(int id){ return STATI(SLOT[id-290]); } static void sset(int id,int v){ STATI(SLOT[id-290])=v; }
static int move_old(void){ int i,p=STATI(290),b=STATI(291); if(!p&&!b||p<0||p>999999||STATI(292)!=chk(p,b)) return 0; for(i=0;i<9;i++) if(sget(290+i)) break; if(i==9) for(i=0;i<9;i++) sset(290+i,STATI(290+i)); for(i=0;i<9;i++) STATI(290+i)=0; note("points of an older version moved: %d\n",p); return 1; }
static int onmis(void){ int o=AT(int,0xA476AC); return o&&AT(int,0xA49960+o)==1; }
static int roomok(void){ static int told; int i,n=0; for(i=M_ODA;i<=M_KILIT;i++) n+=AT(DWORD,0xA9B0C8+4*i)!=0; if(!told){ told=1; note("fan house: %d of 10 models known\n",n); } return n==10; }
static int istat(int id){ return id>=295?sget(id):AT(int,0xB78E20+4*id); } static float fstat_(int id){ return AT(float,0xB79380+4*id); }
/* a vehicle by its number, the four looks of the Sultan (the paint jobs of the tuning garage, found by name), photos the way the game's camera takes them */
static char* vptr(int h){ DWORD q=AT(DWORD,0xB74494); int i=h>>8; if(!q||h<=0||i>=*(int*)(q+8)||(*(BYTE**)(q+4))[i]!=(BYTE)h) return 0; return *(char**)q+i*0xA18; }
static int is_sul(int h){ char* v=vptr(h); return v&&*(short*)(v+0x22)==560; }
static void paint_sul(int h,int look){
    static const char* N[4]={"sultan1","sultan2","sultan3","sultan4"}; char *v=vptr(h),*mi=AT(char*,0xA9B0C8+4*560); int k,slot; if(!v||!mi||*(short*)(v+0x22)!=560) return; if(look<1||look>4){ ((void(__fastcall*)(void*,int,int))0x6D0C00)(v,0,-1); *(short*)(v+0x59A)=-1; return; }
    slot=((int(__cdecl*)(const char*))0x731850)(N[look-1]); for(k=0;k<4&&slot>=0;k++) if(((short*)(mi+0x2FA))[k]==slot){ ((void(__fastcall*)(void*,int,int))0x6D0C00)(v,0,k); return; } note("paint job %d is missing\n",look); }
static int foto_want; static void photo(void){ foto_st=1; foto_want=3; } static int photo_state(void){ return foto_st; }          /* taken after three pictures without writing on them */
static void photo_run(void){ char f[MAX_PATH]; const char* u; if(!foto_want||--foto_want) return; foto_st=0; u=((const char*(__cdecl*)(void))0x744FB0)(); if(!u||!*u){ foto_st=3; return; } wsprintfA(f,"%s\\Gallery",u); { int ok=foto_take(AT(IDirect3DDevice9*,0xC97C28),f); note("photo: %s in %s%s\n",ok?"taken":"not possible",f,foto_neden); } }
/* ---- the street lamps of Grove Street: the game asks this mark before it lights a lamp ----------------------------------------------- */
static int modelok(int m){ return AT(DWORD,0xA9B0C8+4*m)!=0; }
static void w_lamps(int on){
    static const float L[4][2]={{2490.1f,-1654.7f},{2507.6f,-1663.1f},{2470.5f,-1674.2f},{2456.4f,-1662.9f}}; static const int Q[2][2]={{0xB7449C,0x19C},{0xB744A0,0x38}}; int q,i,k;
    for(q=0;q<2;q++){ DWORD p=AT(DWORD,Q[q][0]); char* b; BYTE* f; int n; if(!p) continue; b=*(char**)p; f=*(BYTE**)(p+4); n=*(int*)(p+8); for(i=0;i<n;i++,b+=Q[q][1]) if(!(f[i]&0x80)&&*(short*)(b+0x22)==1226){ char* m=*(char**)(b+0x14); float x=m?*(float*)(m+0x30):*(float*)(b+4),y=m?*(float*)(m+0x34):*(float*)(b+8);
        for(k=0;k<4;k++) if(fabsf(x-L[k][0])+fabsf(y-L[k][1])<2){ if(on) *(DWORD*)(b+0x1C)&=~0x200u; else *(DWORD*)(b+0x1C)|=0x200u; } } } }
/* ---- quick and automatic save: the game's own writer, without the six hours and the full health of the bed ------------------------------- */
#define SAVN 0x138
static const char* const SAVNAME[2]={"HIZLI KAYIT","OTOMATIK KAYIT"};
static int slot_file(int s,char* f){ const char* b=(const char*)0xC16F18; char d[MAX_PATH]; if(!*b||strlen(b)>200) return 0; if(b[1]==':'||b[0]=='\\') wsprintfA(f,"%s%d.b",b,s+1); else { const char* u=((const char*(__cdecl*)(void))0x744FB0)(); GetCurrentDirectoryA(MAX_PATH,d); if(!u||!*u) return 0; wsprintfA(f,"%s\\%s%d.b",u,b,s+1); } return 1; }
static BYTE* slurp(const char* f,long* n){ FILE* q=fopen(f,"rb"); BYTE* b; *n=0; if(!q) return 0; fseek(q,0,2); *n=ftell(q); rewind(q); b=*n>0&&*n<4000000?malloc(*n):0; if(b&&fread(b,1,*n,q)!=(size_t)*n){ free(b); b=0; } fclose(q); return b; }
static int spill(const char* f,const BYTE* b,long n){ FILE* q=fopen(f,"wb"); int ok; if(!q) return 0; ok=fwrite(b,1,n,q)==(size_t)n; if(fclose(q)) ok=0; return ok; }
static int w_slot(int s){ char f[2*MAX_PATH]; BYTE h[64]; FILE* q; int i,n; if(s<4||s>7||!slot_file(s,f)) return 3; if(GetFileAttributesA(f)==INVALID_FILE_ATTRIBUTES) return GetLastError()==ERROR_FILE_NOT_FOUND?0:3; q=fopen(f,"rb"); if(!q) return 3; n=(int)fread(h,1,64,q); fclose(q); if(n<64||memcmp(h,"BLOCK",5)) return 3; for(i=0;i<2;i++) if(!strcmp((char*)h+9,SAVNAME[i])) return i+1; return 3; }
static int w_save(int s,int kind,int car){
    static char* ob[350]; char f[2*MAX_PATH],*b,*v; BYTE *old=0,*fl,*d,sel; long on=0,n=0; int i,k=0,ok=0,cnt,st=w_slot(s); DWORD q,sum=0; if((st&&st!=kind)||kind<1||kind>2||!slot_file(s,f)) return 0;          /* never over a save that was not made here */
    if(st){ old=slurp(f,&on); if(!old) return 0; }
    q=AT(DWORD,0xB7449C); if(q){ b=*(char**)q; fl=*(BYTE**)(q+4); cnt=*(int*)(q+8); for(i=0;i<cnt&&k<350;i++,b+=0x19C) if(!(fl[i]&0x80)&&*(short*)(b+0x22)>=18800&&b[0x13C]==2){ ob[k++]=b; b[0x13C]=1; } } v=car?vptr(car):0; if(v&&v[0x4A4]==2) v[0x4A4]=1; else v=0;       /* our own things stay out of the file */
    sel=AT(BYTE,0xBA6748+0x15F); AT(BYTE,0xBA6748+0x15F)=(BYTE)s;             /* CLEO names its own file after the chosen place */
    ((void(__cdecl*)(int))0x5D0E90)(s); AT(int,0xC17034)=0; ((const char*(__cdecl*)(void))0x744FB0)(); ((void(__cdecl*)(void))0x556B10)(); ((void(__cdecl*)(void))0x455470)(); ok=((char(__cdecl*)(int))0x5D13E0)(0)!=0;
    AT(BYTE,0xBA6748+0x15F)=sel; for(i=0;i<k;i++) ob[i][0x13C]=2; if(v) v[0x4A4]=2;
    if(ok){ d=slurp(f,&n); ok=0; if(d&&n>100000&&!memcmp(d,"BLOCK",5)){ memset(d+9,0,23); strcpy((char*)d+9,SAVNAME[kind-1]); for(i=0;i<n-4;i++) sum+=d[i]; memcpy(d+n-4,&sum,4); ok=spill(f,d,n); } free(d); }
    if(!ok){ if(old) spill(f,old,on); else DeleteFileA(f); } free(old); note("%u  save %d in place %d: %s\n",g.now,kind,s+1,ok?"written":"FAILED"); return ok; }
/* ---- the phone in Topal's hand: the arm is aimed after the game has worked out its own animation, so walking and standing go on as always ------- */
static int key(int vk);
static struct{int want,kind,st,saved,pend,left,seen;float ang,t,kw[3];unsigned blk,land;int lp,la,lb;float lm;}HN;       /* lp: the wanted pose of the left arm, la -> lb: the change that is on its way, lm how far it is */ static DWORD oldBones;
static void hand_(int want,int kind,float ang,int lp){ HN.want=want; HN.kind=kind; HN.ang=ang; HN.lp=want&&kind==1&&lp>0&&lp<NPOZ?lp:0; } static void hand_forget(void);
static void hand_forget(void){ memset(&HN,0,sizeof HN); HN.left=1; }
static int hand_has(char* p){ return *(void**)(p+0x4F4)&&*(int*)(p+0x740)==330; }
static void hand_model(char* p,int on){ if(on) ((void(__fastcall*)(void*,int,int))0x5E5ED0)(p,0,330); else ((void(__fastcall*)(void*,int,int))0x5E3990)(p,0,330); }
static void hand_run(void){
    char* p=AT(char*,PINFO); int hard,want,ok,i; if(!p) return; hard=myveh||!g.alive||g.scene||g.jet; if(HN.left){ HN.left=0; if(hand_has(p)) hand_model(p,0); } if(*(DWORD*)(p+0x46C)&1) HN.land=g.now;
    if(key('F')) HN.blk=g.now+2500; else if(!P.fz&&(key(VK_LBUTTON)||key(VK_RBUTTON))&&HN.blk<g.now+900) HN.blk=g.now+900; want=HN.want&&!hard&&g.now>=HN.blk&&g.now-HN.land<350;
    if(!HN.st){ if(HN.pend&&!hard&&g.playing){ if(g.wep<=1&&op(0x491,"ii",g.ped,HN.pend)) op(0x1B9,"ii",g.ped,HN.pend); HN.pend=0; } if(!want) return; HN.st=1; HN.t=0; HN.saved=0; HN.la=HN.lb=0; HN.lm=1; for(i=0;i<3;i++) HN.kw[i]=i==HN.kind; }
    if(want&&g.wep>1){ HN.saved=g.wep; op(0x1B9,"ii",g.ped,0); } ok=tload(330); if(want){ if(ok||HN.t<.32f) HN.t+=g.dt/.95f; if(HN.t>1) HN.t=1; } else HN.t-=g.dt/.6f; if(hard) HN.t=0;
    for(i=0;i<3;i++){ float d=(i==HN.kind)-HN.kw[i],s=g.dt*4; HN.kw[i]+=d>s?s:d<-s?-s:d; }
    if(HN.lm>=1&&HN.lp!=HN.lb){ HN.la=HN.lb; HN.lb=HN.lp; HN.lm=0; } else if(HN.la!=HN.lb||HN.lm<1){ HN.lm+=g.dt/.38f; if(HN.lm>=1){ HN.lm=1; HN.la=HN.lb; } }
    if(HN.t>.34f&&ok&&!myveh&&!hand_has(p)&&g.wep<=1) hand_model(p,1); if(HN.t<=.34f&&hand_has(p)) hand_model(p,0);
    if(HN.t<=0&&!want){ HN.t=0; HN.st=0; tfree(330); HN.pend=HN.saved; } }
static struct{unsigned t;float cam[3],eye[3];}LN;                           /* where the lens and his eyes are in the picture just made */
static int hand_lens(float* cam,float* eye){ if(!LN.t||g.now-LN.t>250||!HN.st||HN.t<1||HN.kw[1]<.98f||fabsf(LN.cam[0]-g.x)>1.6f||fabsf(LN.cam[1]-g.y)>1.6f||fabsf(LN.cam[2]-g.z)>1.8f||fabsf(LN.eye[0]-LN.cam[0])+fabsf(LN.eye[1]-LN.cam[1])<.1f) return 0; memcpy(cam,LN.cam,12); memcpy(eye,LN.eye,12); return 1; }
static void lens_note(char* hier){ char* mt=*(char**)(hier+8); int h=((int(__cdecl*)(void*,int))0x7C51A0)(hier,BONID[B_HAND]),k=((int(__cdecl*)(void*,int))0x7C51A0)(hier,BONID[B_HEAD]),i; float *a,*b; if(h<0||k<0) return; a=(float*)(mt+64*h); b=(float*)(mt+64*k);
    for(i=0;i<3;i++){ LN.cam[i]=a[12+i]+a[i]*LENS[0]+a[4+i]*LENS[1]+a[8+i]*LENS[2]; LN.eye[i]=b[12+i]+b[i]*EYE[0]+b[4+i]*EYE[1]; } LN.t=g.now?g.now:1; }
static float smooth_(float x){ x=x<0?0:x>1?1:x; return x*x*(3-2*x); }
static int bones_pose(char* hier){                                          /* 1 when the arm was aimed */
    char *an=*(char**)(hier+0x20),*mt=*(char**)(hier+8); BON b[NBON]; float q[NBON][4],f[3],l[3],w; int id[NBON],i,k,n=0,st,qo; DWORD fn; static int told_; POZ_ z,y; if(!an||!mt) return 0; fn=*(DWORD*)(an+0x3C); st=*(int*)(an+0x24); qo=fn==0x4D5FA0?0:fn==0x7C5B80?8:-1; if(!told_){ told_=1; note("hand: frames %X size %d nodes %d\n",fn,st,*(int*)(hier+4)); } if(qo<0||st<qo+28||st>0x80) return 0;        /* people of the game keep the turn first (4D5FA0), the general kind has it at 8 */
    for(i=0;i<NBON;i++){ id[i]=((int(__cdecl*)(void*,int))0x7C51A0)(hier,BONID[i]); if(id[i]<0) return 0; for(k=0;k<4;k++) memcpy(k<3?b[i].r[k]:b[i].p,mt+64*id[i]+16*k,12); }
    f[0]=g.hx; f[1]=g.hy; f[2]=0; l[0]=-g.hy; l[1]=g.hx; l[2]=0; { float s=0; for(k=0;k<3;k++) if(HN.kw[k]>.001f){ s+=HN.kw[k]; if(!n++) poz_at(k,b[B_NECK].p,f,l,b[B_HEAD].p,HN.ang,&z); else { poz_at(k,b[B_NECK].p,f,l,b[B_HEAD].p,HN.ang,&y); poz_mix(&z,&y,HN.kw[k]/s); } } } if(!n) return 0;
    w=smooth_((HN.t-.38f)/.62f); if(w<1){ poz_at(PZ_CEP,b[B_NECK].p,f,l,b[B_HEAD].p,0,&y); poz_mix(&y,&z,w); z=y; } w=smooth_(HN.t/.32f); poz_solve(b,&z,q); for(i=B_HEAD;i<NBON;i++) if(i!=B_CLAV) q_mix((float*)(an+0x4C+st*id[i]+qo),q[i],w);
    if(HN.la||HN.lb){                                                       /* the free arm in a selfie: one pose that stays, no animation of the game */
        BON bl[NLB]; int il[NLB]; float ql[NLB][4],m=smooth_(HN.lm); for(i=0;i<NLB;i++){ il[i]=((int(__cdecl*)(void*,int))0x7C51A0)(hier,BONIL[i]); if(il[i]<0) return 1; for(k=0;k<4;k++) memcpy(k<3?bl[i].r[k]:bl[i].p,mt+64*il[i]+16*k,12); }
        m=sol_arm(HN.la,HN.lb,m,bl,b[B_NECK].p,f,l,b[B_HEAD].p,z.hd,ql); m*=w; for(i=L_UP;i<NLB;i++) q_mix((float*)(an+0x4C+st*il[i]+qo),ql[i],m); }
    return 1; }
static void __fastcall onBones(char* e,int dx){
    char* h; ((void(__fastcall*)(void*,int))oldBones)(e,0); (void)dx; if(!HN.st||HN.t<=0||e!=AT(char*,PINFO)||!*(char**)(e+0x18)||(*(DWORD*)(e+0x46C)&0x100)) return; h=((char*(__cdecl*)(void*))0x734A40)(*(char**)(e+0x18)); if(h&&bones_pose(h)){ ((void(__fastcall*)(void*,int))oldBones)(e,0); if(HN.kw[1]>.5f) lens_note(h); } }
/* ---- clothes: the skin script keeps the names (as key numbers) of the parts Topal is made of in a small table; other names there and he is built again ---- */
#define KTAB 0x856E90
static int wr(DWORD a,const void* d,int n);
static const char* const KN[6][10]={      /* models of shirt, head, legs, hair, arms; then their pictures */
    {"chinos","timber","legspants","capandband","cappolice","chucksblack","visor","dustmask","fez","cappolice"},
    {"neck2_bb","timber","neck_bb","capandband","neck2_hoodya","bandanablu","visor","bandanaflag","fez","cappolice"},
    {"neck2_field","timber","neck_field","capandband","cappolice","bandanagang","visor","bandanaleaf","fez","cappolice"},
    {"neck2_pimp","timber","neck_pimp","capandband","neck2_hoodya","bandanared","visor","bandanaskull","fez","capgrey"},
    {"neck2_shirt","timber","neck_shirt","capandband","neck2_hoodya","capgreyback","visor","capgreyup","fez","cappolice"},
    {"neck_hoodya","timber","neck_tracky","watch_hoody","cappolice","capknitblk","capovergang","capnband","capoverred","capnbandgang"}};
static DWORD namekey(const char* s){ DWORD k=0xFFFFFFFFu; for(;*s;s++) k=AT(DWORD,0x8CD068+4*((k^(BYTE)(*s>='a'&&*s<='z'?*s-32:*s))&255))^k>>8; return k; }
static int dress_tab(int k){                                                /* 0 the skin script is not running, 1 nothing to do, 2 the table was changed */
    static DWORD K[6][10]; int i,j,cur=-1; DWORD t[28]; if(!K[0][0]) for(i=0;i<6;i++) for(j=0;j<10;j++) K[i][j]=namekey(KN[i][j]); memcpy(t,(void*)KTAB,sizeof t); for(i=0;i<6;i++) if(t[5]==K[i][0]) cur=i; if(cur<0) return 0; if(k<0||k>5) return 1;
    for(j=0;j<5&&t[5+j]==K[k][j]&&t[23+j]==K[k][5+j];j++); if(j==5) return 1; for(j=0;j<5;j++){ t[5+j]=K[k][j]; t[23+j]=K[k][5+j]; } return wr(KTAB,t,sizeof t)?2:0; }
static int dress(int k){
    int r; if(k<0) return dress_tab(-1); if(!g.alive||g.kind||HN.st||AT(BYTE,0xB5F851)||AT(BYTE,0xB5F852)||AT(BYTE,0xB7CB49)) return 0; r=dress_tab(k); if(r==2){ AT(int,0xBC1C78+36)=1; AT(int,0xBC1C78+40)=1; op(0x70D,"i",0); note("clothes: %d\n",k); } return r>0; }
static int guns(int* t,int max){ char* p=AT(char*,PINFO); int i,n=0; if(!p) return 0; for(i=2;i<10&&n<max;i++){ int w=*(int*)(p+0x5A0+0x1C*i); if(w>0) t[n++]=w; } return n; }
static volatile DWORD beat_; static volatile LONG want_,play_; static BYTE* wav[3];
static DWORD WINAPI player_(LPVOID x){ for(;;){ LONG w=want_; (void)x; if(GetTickCount()-beat_>700) w=0; if(w!=play_){ play_=w; if(w) PlaySoundA((char*)wav[w-1],0,SND_MEMORY|SND_ASYNC|SND_LOOP|SND_NODEFAULT); else PlaySoundA(0,0,0); } Sleep(60); } }
static void music(int k){
    static HANDLE th; if(k<0||k>3) k=0; if(k&&!wav[k-1]){ char f[MAX_PATH]; FILE* q; long n,i; BYTE* b; wsprintfA(f,"%smuzik%d.dat",dir,k); q=fopen(f,"rb"); if(!q) return; fseek(q,0,2); n=ftell(q); rewind(q); b=malloc(n); if(!b||n<100||fread(b,1,n,q)!=(size_t)n||memcmp(b,"RIFF",4)){ fclose(q); free(b); return; } fclose(q); for(i=44;i+1<n;i+=2){ short* s=(short*)(b+i); *s=(short)(*s*vol/10); } wav[k-1]=b; }
    beat_=GetTickCount(); want_=k; if(k&&!th) th=CreateThread(0,0,player_,0,0,0); }
/* the music of the street party: louder when closer. A thread of its own, so that the music box of the room stays as it is */
static volatile LONG fvol_;
static DWORD WINAPI fest_(LPVOID x){
    enum{NB=4}; static short bf[NB][4410]; static WAVEHDR h[NB]; HWAVEOUT wo=0; WAVEFORMATEX wf; char f[MAX_PATH]; BYTE* b; long n=0,p=0,tot; int i,k; float gn=0; short* s; (void)x; wsprintfA(f,"%smuzik1.dat",dir); b=slurp(f,&n); if(!b||n<1000||memcmp(b,"RIFF",4)){ free(b); return 0; } memset(&wf,0,sizeof wf); memcpy(&wf,b+20,16); if(wf.wFormatTag!=1||wf.wBitsPerSample!=16){ free(b); return 0; } s=(short*)(b+44); tot=(n-44)/2;
    for(;;){ float t=GetTickCount()-beat_>400?0:fvol_/256.f; if(!wo){ if(t<=0){ Sleep(120); continue; } if(waveOutOpen(&wo,WAVE_MAPPER,&wf,0,0,CALLBACK_NULL)){ wo=0; Sleep(4000); continue; } memset(h,0,sizeof h); for(i=0;i<NB;i++){ h[i].lpData=(char*)bf[i]; h[i].dwBufferLength=sizeof bf[i]; waveOutPrepareHeader(wo,h+i,sizeof *h); h[i].dwFlags|=WHDR_DONE; } gn=0; }
        for(i=0;i<NB;i++) if(h[i].dwFlags&WHDR_DONE){ for(k=0;k<4410;k++){ gn+=(t-gn)*.0003f; bf[i][k]=(short)(s[p]*gn); if(++p>=tot) p=0; } h[i].dwFlags&=~WHDR_DONE; waveOutWrite(wo,h+i,sizeof *h); }
        if(t<=0&&gn<.004f){ waveOutReset(wo); for(i=0;i<NB;i++) waveOutUnprepareHeader(wo,h+i,sizeof *h); waveOutClose(wo); wo=0; } Sleep(20); } }
static void fest_music(float v){ static HANDLE th; if(v<0) v=0; if(v>1) v=1; fvol_=(LONG)(v*vol*25.6f); if(fvol_&&!th) th=CreateThread(0,0,fest_,0,0,0); }
/* ---- reading the game ------------------------------------------------------------------------------------------------------------------------ */
static int key(int vk){ return (GetAsyncKeyState(vk)&0x8000)&&*(DWORD*)0xC17054&&GetForegroundWindow()==*(HWND*)*(DWORD*)0xC17054; }
static const char* txt(const char* k){ return ((const char*(__fastcall*)(void*,int,const char*))0x6A0050)((void*)0xC1B340,0,k); }
static char lastpass[12];
static void target(void){                                                     /* the mission's own yellow target on the radar */
    int i; float best=0; g.tgt=0; for(i=0;i<175;i++){ DWORD t=0xBA86F0+0x28*i; BYTE d=AT(BYTE,t+0x26); if((d>>2&15)!=4||!(d&2)||AT(BYTE,t+0x24)||!(AT(BYTE,t+0x25)&2)||(AT(BYTE,t+0x25)&4)) continue;
        { float x=AT(float,t+8),y=AT(float,t+12),r=d2(x,y); if(T.blip&&fabsf(x-T.ox)+fabsf(y-T.oy)<1) continue; if(r>best){ best=r; g.tx=x; g.ty=y; g.tgt=1; } } } }
static int gather(void){
    static const char* lasttxt; static int seen=-1,ph,pk,pj,still; char *p=AT(char*,PINFO),*s,*v,*m; float o[3]; int i,k,mi=-1; unsigned now=AT(unsigned,0xB7CB84);
    if(!p||!*(char**)(p+0x14)) return 0; if(now<g.now||now-g.now>6000){ if(g.now) hard_reset(); lasttxt=0; seen=-1; } move_old(); g.dt=(now-g.now)*.001f; if(g.dt>.2f) g.dt=.2f; g.now=now; if(!g.now) g.now=1;
    g.gate=-1; for(s=AT(char*,0xA8B42C),i=0;s&&i<200;s=*(char**)s,i++) if(s[0xDC]) for(k=0;k<NMIS;k++) if(!_strnicmp(s+8,mis[k].name,8)){ mi=k; g.gate=gate_at(*(BYTE**)(s+0x14)); break; }
    if(mi<0&&cm>=0&&mi!=seen){ char n[12]; memcpy(n,(void*)0xA444A0,8); n[8]=0; g.passed=*mis[cm].pass&&!_stricmp(n,mis[cm].pass); } g.mission=mi; seen=mi;
    g.ped=href(0xB74490,p,0x7C4); pos(p,o); g.x=o[0]; g.y=o[1]; g.z=o[2]; g.area=AT(int,0xB72914); g.alive=AT(BYTE,PINFO+0xDC)==0&&*(float*)(p+0x540)>0;
    g.hp=*(float*)(p+0x540); g.ar=*(float*)(p+0x548); g.maxhp=(float)AT(BYTE,PINFO+0x14F); if(g.maxhp<1) g.maxhp=100; g.wep=*(int*)(p+0x5A0+0x1C*(BYTE)p[0x718]);
    v=(*(DWORD*)(p+0x46C)&0x100)?*(char**)(p+0x58C):0; myveh=v; g.veh=0; g.kind=0; g.drv=0; g.air=0; m=*(char**)((v?v:p)+0x14); if(!m) return 0;
    if(v){ static const char KD[12]={1,1,1,6,5,4,7,6,5,2,3,7}; int t=*(int*)(v+0x594),t0=*(int*)(v+0x590); if(t<0||t>11) t=t0; g.veh=href(0xB74494,v,0xA18); g.kind=t>=0&&t<12?KD[t]:7; g.drv=*(char**)(v+0x460)==p; pos(v,o); g.x=o[0]; g.y=o[1]; g.z=o[2]; g.vhp=*(float*)(v+0x4C0); if(g.kind<=3) g.air=op(0x1F3,"i",g.veh); memcpy(o,v+0x44,12); }
    else memcpy(o,p+0x44,12);
    g.vx=o[0]*50; g.vy=o[1]*50; g.vz=o[2]*50; g.spd=sqrtf(g.vx*g.vx+g.vy*g.vy+g.vz*g.vz)*3.6f; g.hx=*(float*)(m+0x10); g.hy=*(float*)(m+0x14); g.fz=*(float*)(m+0x18); g.uz=*(float*)(m+0x28); { float l=sqrtf(g.hx*g.hx+g.hy*g.hy); if(l>.01f){ g.hx/=l; g.hy/=l; } }
    g.jet=!v&&op(0xA0C,"i",0); w_grav(0); g.kills=AT(int,0xB79004); g.heads=AT(int,0xB79028); g.cars=AT(int,0xB79008);
    { char* w=((char*(__cdecl*)(int))0x56E230)(-1); g.wanted=w?*(int*)(w+0x2C):0; }
    k=((char(__fastcall*)(void*))0x53FEE0)((void*)0xB73458)&255; k=k&&v&&g.kind<=3; if(k&&!ph) g.horn++; ph=k; g.hk=k; k=key(kPas); g.kK=k&&!pk; pk=k; k=key(kDans); g.kJ=k&&!pj; pj=k;
    { static int a[4]; g.hu=key(kKul)||key(VK_RETURN)||key(VK_SPACE); k=key(kKul)||key(VK_RETURN); g.ku=k&&!a[0]; a[0]=k; k=key('Q')||key(VK_BACK); g.kb=k&&!a[1]; a[1]=k; k=key('W')||key(VK_UP); g.kup=k&&!a[2]; a[2]=k; k=key('S')||key(VK_DOWN); g.kdn=k&&!a[3]; a[3]=k; g.hl=key('A')||key(VK_LEFT); g.hr=key('D')||key(VK_RIGHT); g.hup=key('W')||key(VK_UP); g.hdn=key('S')||key(VK_DOWN); }
    { static BYTE was[10]; g.dig=-1; for(i=0;i<10;i++){ k=key('0'+i)||key(VK_NUMPAD0+i); if(k&&!was[i]) g.dig=i; was[i]=(BYTE)k; } }
    { static const BYTE K[7]={VK_UP,VK_DOWN,VK_LEFT,VK_RIGHT,VK_RETURN,VK_BACK,VK_SPACE}; static unsigned rep[8]; int* o[7]; unsigned t=GetTickCount(); o[0]=&g.pu; o[1]=&g.pd; o[2]=&g.pl; o[3]=&g.pr; o[4]=&g.pok; o[5]=&g.pbk; o[6]=&g.psp;
      for(i=0;i<7;i++){ *o[i]=0; if(!key(K[i])) rep[i]=0; else if(!rep[i]){ *o[i]=1; rep[i]=t+380; } else if(i<4&&(int)(t-rep[i])>0){ *o[i]=1; rep[i]=t+110; } } k=key(kTel); g.pt=k&&!rep[7]; rep[7]=k; { static int q_; k=kKay&&key(kKay); g.pq=k&&!q_; q_=k; } }
    g.hour=AT(BYTE,0xB70153); g.min=AT(BYTE,0xB70152);
    { static unsigned top,at; unsigned u=AT(unsigned,0x8E4CB4)>>20; if(u>=top+8&&u<4000&&g.now-at>2000){ top=u; at=g.now; note("%u  loading memory in use %u MB of %u\n",g.now,u,AT(unsigned,0x8A5A80)>>20); } }      /* how full the store for models and pictures gets */
    g.scene=AT(BYTE,0xB5F851)||AT(BYTE,0xB5F852)||AT(BYTE,0xB6F065)||op(0x16B,""); k=g.alive&&!g.scene&&!AT(WORD,0xB73458+0x10E)&&!AT(BYTE,0xB7CB49); if(!k) still=0; else if(still<1000) still++; g.playing=still>12;
    target(); if(g.gate>=0&&!g.tgt&&(gates[g.gate].tx||gates[g.gate].ty)){ g.tgt=1; g.tx=gates[g.gate].tx; g.ty=gates[g.gate].ty; }
    { const char* t=AT(const char*,0xC1A7F0); if(t!=lasttxt){ lasttxt=t; if(t&&mi>=0){ int hit=-1; for(k=0;k<mis[mi].nk;k++) if(txt(mis[mi].keys[k])==t){ hit=k; break; } if(hit>=0){ g.msg=hit; g.msgn++; } } } }
    return 1; }
/* ---- harder enemies: people the mission made, of a kind that fights the player, get more health and a better aim once ------------------------- */
static void hurt(float e){ char* p=AT(char*,PINFO); float *a=(float*)(p+0x548),*h=(float*)(p+0x540); if(!p) return; if(*a>0){ float t=*a<e?*a:e; *a-=t; e-=t; } if(e>0&&*h>e+1) *h-=e; }
static void foes_run(void){
    static unsigned next,since[140]; static BYTE seen[140],done_[140]; DWORD q=AT(DWORD,0xB74490); char* ob; BYTE* fl; int i,n; if(!opt_zor||cm<0||!q||g.now<next) return; next=g.now+400; ob=*(char**)q; fl=*(BYTE**)(q+4); n=*(int*)(q+8); if(n>140) n=140;
    for(i=0;i<n;i++){ char* p=ob+i*0x7C4; int t,acc,hp; if((fl[i]&0x80)||fl[i]!=seen[i]){ seen[i]=fl[i]; done_[i]=0; since[i]=g.now; if(fl[i]&0x80) continue; } if(done_[i]||g.now-since[i]<1000||p==AT(char*,PINFO)) continue;
        if(*(BYTE*)(p+0x484)!=2){ done_[i]=1; continue; } t=*(int*)(p+0x598); done_[i]=1; if(t<1||t>31||!(foes[cm]>>t&1)) continue; hp=(int)*(float*)(p+0x540); if(hp<20||hp>600) continue;
        op(0x223,"ii",i<<8|fl[i],hp*4/3); acc=*(BYTE*)(p+0x71A); if(acc<75){ acc=acc*5/4+12; op(0x2E2,"ii",i<<8|fl[i],acc>75?75:acc); } } }
/* while the phone is open its keys (arrows, Enter) do not reach the player; W A S D, F, mouse and the rest work as always */
static void phonekeys(void){
    short* n=(short*)0xB73458; int w=key('W')||key('S'),a=key('A')||key('D'); if(!P.on&&g.now>=P.tail) return;
    if((key(VK_UP)||key(VK_DOWN))&&!w){ n[1]=0; if(myveh) n[14]=n[16]=0; } if((key(VK_LEFT)||key(VK_RIGHT))&&!a) n[0]=0; if(key(VK_RETURN)&&!key('F')) n[15]=0; }
/* ---- the two hooks ---------------------------------------------------------------------------------------------------------------------------- */
static void note(const char* f,...){ va_list a; if(!lg||!opt_log) return; va_start(a,f); vfprintf(lg,f,a); va_end(a); fflush(lg); }
/* ---- what the two surprises need: a body put somewhere, a car that nothing can hurt, a loud sound at once ------------------------------------- */
static char* entp(int car,int h){ return car?vptr(h):AT(char*,PINFO); }
static int ent_put(int car,int h,const float* p,const float* m,const float* v,const float* w){
    char *e=entp(car,h),*M; int i; if(!e||!(M=*(char**)(e+0x14))) return 0; if(p) memcpy(M+0x30,p,12); if(m){ memcpy(M,m,12); memcpy(M+0x10,m+3,12); memcpy(M+0x20,m+6,12); }
    if(v) for(i=0;i<3;i++) ((float*)(e+0x44))[i]=v[i]/50; if(w) for(i=0;i<3;i++) ((float*)(e+0x50))[i]=w[i]/50; if(car) *(DWORD*)(e+0x1C)&=~0x40004u; return 1; }
static void ent_solid(int car,int h,int on){ char* e=entp(car,h); if(!e) return; if(on) *(DWORD*)(e+0x1C)|=1; else *(DWORD*)(e+0x1C)&=~1u; }
static int ent_bits(int h,int set,int val){ char* e=vptr(h); DWORD* f; int o; if(!e) return 0; f=(DWORD*)(e+0x40); o=*f>>18&63; if(set) *f=(*f&~(63u<<18))|(DWORD)(val&63)<<18; return o; }      /* bullets, fire, collisions, blows, everything, explosions */
static void ent_skip(int a,int b){ char *x=vptr(a),*y=vptr(b); if(!x||!y) return; *(char**)(x+0x128)=y; *(char**)(y+0x128)=x; }      /* the game forgets it when the two do not touch */
static void ent_stand(int h){ char* p=AT(char*,PINFO); (void)h; if(p) *(DWORD*)(p+0x46C)|=3; }
static void pad_off(int on){ if(on) AT(WORD,0xB73458+0x10E)|=2; else AT(WORD,0xB73458+0x10E)&=~2; }
#ifdef SELFTEST
static volatile int bpeak,bopen; 
#define BPEAK(s) if(fabsf(s)>bpeak) bpeak=(int)fabsf(s);
#else
#define BPEAK(s)
#endif
static int bvol=80; static volatile LONG bask_,bseq_; static volatile DWORD bnear_; static short* bdat; static int bhead[9];
static DWORD WINAPI boom_(LPVOID x){
    enum{NB=3,NF=882}; static short bf[NB][NF*2]; static WAVEHDR h[NB]; HWAVEOUT wo=0; WAVEFORMATEX wf={WAVE_FORMAT_PCM,2,44100,176400,4,16,0}; int i,k,c,q=-1,old=-1,op_=0,at=0,of=0; LONG seen=bseq_-(bask_?1:0); (void)x;
    for(;;){ DWORD now=GetTickCount(); int hold=now-beat_>400; if(!wo){ if(now-bnear_>4000){ Sleep(100); continue; } if(waveOutOpen(&wo,WAVE_MAPPER,&wf,0,0,CALLBACK_NULL)){ wo=0; Sleep(3000); continue; } memset(h,0,sizeof h); for(i=0;i<NB;i++){ h[i].lpData=(char*)bf[i]; h[i].dwBufferLength=sizeof bf[i]; waveOutPrepareHeader(wo,h+i,sizeof *h); h[i].dwFlags|=WHDR_DONE; } }
        for(i=0;i<NB;i++) if(h[i].dwFlags&WHDR_DONE){ float v; int lv; if(!hold&&seen!=bseq_){ seen=bseq_; old=q; op_=at; of=0; q=bask_-1; at=0; } lv=AT(BYTE,0xBA6797); if(AT(BYTE,0xBA6798)>lv) lv=AT(BYTE,0xBA6798); if(lv>64) lv=64; v=lv?bvol*.01f*(.35f+.65f*lv/64.f):0;
            for(k=0;k<NF;k++) for(c=0;c<2;c++){ float s=0; if(!hold){ if(q>=0&&at<bhead[2+2*q]) s=bdat[(bhead[1+2*q]+at)*2+c]; if(old>=0&&of<900&&op_<bhead[2+2*old]) s+=bdat[(bhead[1+2*old]+op_)*2+c]*(1-of/900.f); if(c){ at++; op_++; of++; } } BPEAK(s) s*=v; bf[i][k*2+c]=(short)(s>32767?32767:s<-32767?-32767:s); }
            if(q>=0&&at>=bhead[2+2*q]) q=-1; h[i].dwFlags&=~WHDR_DONE; waveOutWrite(wo,h+i,sizeof *h); }
        if(q<0&&seen==bseq_&&now-bnear_>4000){ waveOutReset(wo); for(i=0;i<NB;i++) waveOutUnprepareHeader(wo,h+i,sizeof *h); waveOutClose(wo); wo=0; } Sleep(5); } }
/* 0: soon (opens the sound device in advance), 1-4: this sound, now */
static void boom(int k){
    static HANDLE th; static int bad_; if(bad_||bvol<=0) return; if(!bdat){ char f[MAX_PATH]; FILE* q; long n; wsprintfA(f,"%ssaka.dat",dir); q=fopen(f,"rb"); if(!q){ bad_=1; note("saka.dat is missing, no sound\n"); return; } fseek(q,0,2); n=ftell(q)-36; fseek(q,0,0); if(n>0&&fread(bhead,1,36,q)==36&&bhead[0]==4&&bhead[7]>=0&&(bhead[7]+bhead[8])*4<=n&&(bdat=malloc(n))!=0) fread(bdat,1,n,q); fclose(q); if(!bdat){ bad_=1; return; } }
    bnear_=GetTickCount(); if(k>0&&k<5){ bask_=k; InterlockedIncrement(&bseq_); note("%u  sound %d\n",g.now,k); } if(!th) th=CreateThread(0,0,boom_,0,0,0); }
static void tf_run(int mission,int driving); static int opt_trafik; static void tf_note(void);
static void __cdecl onScripts(void){
    static int pm=-2,ptask=-1,pc; ((void(__cdecl*)(void))oldScripts)(); if(!opt_on) return; slot=0; beat_=GetTickCount(); if(opt_main){ char* s=AT(char*,0xA8B42C); int i=0; for(;s&&i<200;s=*(char**)s,i++) if(s[0xDC]&&*(BYTE**)(s+0x10)){ int r=patch(*(BYTE**)(s+0x10)); static BYTE* badb; if(r>0) note("%u  mission %s changed: %d steps\n",AT(unsigned,0xB7CB84),mis[lastpatch].name,nst); if(r<0&&badb!=*(BYTE**)(s+0x10)){ badb=*(BYTE**)(s+0x10); note("a mission looks different, left as it is\n"); } watch(*(BYTE**)(s+0x14)); break; } } if(!gather()) return; tick(); hand_run(); phonekeys(); foes_run(); if(opt_trafik) tf_run(cm>=0||g.mission>=0||T.b||onmis(),g.veh!=0); tf_note();
    if(cm!=pm){ note("%u  mission %s\n",g.now,cm>=0?mis[cm].name:"-"); pm=cm; } if(U.card!=pc){ note("%u  challenge %d (type %d) state %d\n",g.now,T.b?(ISMAIN(T.b)?1000+(int)(T.b-mb):(int)(T.b-mis[cm<0?0:cm].b)):-1,T.b?T.b->type:-1,U.card); pc=U.card; } { static int rs_=-1,pp=-1; if(R.st!=rs_){ note("%u  house state %d at %.0f %.0f %.0f area %d\n",g.now,R.st,g.x,g.y,g.z,g.area); rs_=R.st; } if(opt_room){ int p=pts(); if(p!=pp){ note("%u  points %d\n",g.now,p); pp=p; } } } { static int sf,pa,pf_; if(P.selfie!=sf){ note("%u  camera %s\n",g.now,P.selfie==1?"front":P.selfie==2?"back":"closed"); sf=P.selfie; } { static int ln_; int q=P.selfie==1&&P.lens; if(q!=ln_){ ln_=q; if(q) note("%u  lens %.2f %.2f %.2f eyes %.2f %.2f %.2f\n",g.now,LN.cam[0]-g.x,LN.cam[1]-g.y,LN.cam[2]-g.z,LN.eye[0]-g.x,LN.eye[1]-g.y,LN.eye[2]-g.z); } } if((HN.st&&HN.t>=1)!=pa){ pa=HN.st&&HN.t>=1; note("%u  phone %s\n",g.now,pa?"in the hand":"going back"); } if(foto_st!=pf_){ pf_=foto_st; if(pf_>1) note("photo: %s\n",pf_==2?"saved":"not saved"); } } (void)ptask; }
typedef struct{float x,y,z,rhw;DWORD c;float u,v;}VX; static VX vb[1536]; static int nv; static void* tex; static void* tex2; static void* tex3; static int curtex; static int ready;
static void rs(int s,int v){ void* e=AT(void*,0xC97B24); (*(int(__cdecl**)(int,void*))((char*)e+0x20))(s,(void*)v); }
static void flush(void){ if(nv){ void* e=AT(void*,0xC97B24); rs(1,*(int*)(curtex==2?tex3:curtex?tex2:tex)); (*(int(__cdecl**)(int,void*,int))((char*)e+0x30))(3,vb,nv); nv=0; } }
static void quad(float x0,float y0,float x1,float y1,float u0,float v0,float u1,float v1,unsigned a,unsigned b){
    VX* v; int i; static const char ix[6]={0,1,2,2,1,3}; if(nv>1520) flush(); v=vb+nv; for(i=0;i<6;i++){ int k=ix[i]; v[i].x=(k&1?x1:x0)-.5f; v[i].y=(k&2?y1:y0)-.5f; v[i].z=0; v[i].rhw=1; v[i].c=k&1?b:a; v[i].u=k&1?u1:u0; v[i].v=k&2?v1:v0; } nv+=6; }
static void quadp(const float* p,float u0,float v0,float u1,float v1,unsigned a,unsigned b){
    VX* v; int i; static const char ix[6]={0,1,2,2,1,3}; if(nv>1520) flush(); v=vb+nv; for(i=0;i<6;i++){ int k=ix[i]; v[i].x=p[k*2]-.5f; v[i].y=p[k*2+1]-.5f; v[i].z=0; v[i].rhw=1; v[i].c=k&1?b:a; v[i].u=k&1?u1:u0; v[i].v=k&2?v1:v0; } nv+=6; }
static void usetex(int k){ if(k!=curtex){ flush(); curtex=k; } }
static void load(void){
    char f[MAX_PATH]; int sl,ok=0; void* st; ready=-1; wsprintfA(f,"%stopalgor.dat",dir); sl=((int(__cdecl*)(const char*))0x731C80)("topalgor"); if(sl<0) goto out;
    st=((void*(__cdecl*)(int,int,const char*))0x7ECEF0)(2,1,f); if(!st) goto out; ok=((char(__cdecl*)(int,void*))0x731DD0)(sl,st); ((int(__cdecl*)(void*,void*))0x7ECE20)(st,0); if(!(ok&255)) goto out;
    ((void(__cdecl*)(int))0x731A00)(sl); ((void(__cdecl*)(void))0x7316A0)(); ((void(__cdecl*)(int))0x7319C0)(sl); ((void(__fastcall*)(void**,int,const char*))0x727270)(&tex,0,"tgor"); ((void(__fastcall*)(void**,int,const char*))0x727270)(&tex2,0,"ttel"); ((void(__fastcall*)(void**,int,const char*))0x727270)(&tex3,0,"tson"); if(!tex3) opt_son=0; ((void(__cdecl*)(void))0x7316B0)(); if(tex&&tex2) ready=1;
out: note("pictures: slot %d ok %d -> %s\n",sl,ok&255,ready==1?"ready":"FAILED, nothing is drawn"); if(ready<0) opt_on=0; }
static void tv_run(void);
static void __cdecl onHud(void){
    if(!foto_want) ((void(__cdecl*)(void))oldHud)(); if(!opt_on) return; tv_run(); if(foto_want){ photo_run(); return; } if(!ready) load(); if(ready!=1||(!U.on&&!tel_seen()&&!son_on()&&!saka_seen())||AT(BYTE,0xBA67A4)||AT(BYTE,0xB7CB49)) return; SW_=AT(int,0xC17044); SH_=AT(int,0xC17048); nv=0; curtex=0;
    rs(6,0); rs(8,0); rs(7,2); rs(9,2); rs(2,3); rs(10,5); rs(11,6); rs(12,1); rs(14,0); rs(20,1); draw_all(); flush(); rs(1,0); rs(7,1); }
#include "tv.c"
/* MISSION PASSED / FAILED: the game's own drawing of the large words is left out while ours is on */
static DWORD oldBig;
static void __cdecl onBig(void){
    char* b=(char*)0xBAACC0; int k=0; if(opt_on&&opt_son&&!ready) load(); if(opt_on&&opt_son&&ready==1) k=son_frame(b,txt("M_PASSD"),txt("M_FAIL"),txt("M_PASSR"));
    if(!k){ ((void(__cdecl*)(void))oldBig)(); return; } AT(float,0xBAA3DC)=1; AT(float,0xBAA3A4)=0; if(k==2){ *b=0; AT(float,0xBAA3DC)=0; } }
/* the word for "wasted" / "busted" (58CA50, reached by a jump at 58FD0E) */
static DWORD oldOlum; static void __cdecl onOlum(void){ if(opt_on&&opt_son&&ready==1&&son_soz((char*)0xBAADC0)) return; ((void(__cdecl*)(void))oldOlum)(); }
static int w_calm(void){ char* p=AT(char*,PINFO); return p&&!HN.st&&!P.on&&(*(DWORD*)(p+0x46C)&1)&&!op(0x4AD,"i",g.ped)&&!AT(BYTE,0xBA67A4)&&!AT(BYTE,0xB7CB49); }
/* ---- start ------------------------------------------------------------------------------------------------------------------------------------------ */
static int wr(DWORD a,const void* d,int n){ DWORD p; if(!VirtualProtect((void*)a,n,PAGE_EXECUTE_READWRITE,&p)) return 0; memcpy((void*)a,d,n); VirtualProtect((void*)a,n,p,&p); FlushInstructionCache(GetCurrentProcess(),(void*)a,n); return 1; }
/* the game's shadow of a thing is a closed body; its list of outline edges threw an edge away whenever it came twice, also when both had the same direction (two wires that touch).
   The body then had a hole 9 cm wide and 60 m long, seen as a thin dark line across the whole screen near power lines. Only an edge that comes back the other way may cancel. */
static int golge_kapat(void){ static const BYTE o[5]={0x66,0x3B,0xF7,0x75,0x07}; if(memcmp((void*)0x70FA85,o,5)) return AT(BYTE,0x70FA88)==0xEB; return wr(0x70FA88,"\xEB",1); }
static DWORD target_of(DWORD a){ return AT(BYTE,a)==0xE8?a+5+AT(DWORD,a+1):0; }
static const struct{DWORD a;BYTE n;BYTE b[8];} CK[]={{0x469EB0,7,{0x66,0xFF,0x05,0xF4,0x47,0xA4,0x00}},{0x469EB7,3,{0x8B,0x51,0x14}},{0x409C10,5,{0x56,0x8B,0x74,0x24,0x08}},{0x6A0050,3,{0x83,0xEC,0x20}},{0x53FEE0,8,{0x66,0x83,0xB9,0x0E,0x01,0x00,0x00,0x00}},{0x558E59,3,{0xDB,0x04,0x8D}},{0x583820,5,{0xA0,0x15,0x87,0xBA,0x00}}};
/* Mod Loader and CLEO put a jump of their own at the start of some functions (6A0050 for texts). These are only called here, so that is fine as long as the jump leads to real code. */
static int hooked(DWORD a){ MEMORY_BASIC_INFORMATION mi; DWORD t; if(AT(BYTE,a)!=0xE9||(a!=0x6A0050&&a!=0x409C10&&a!=0x53FEE0)) return 0; t=a+5+AT(DWORD,a+1); if(!VirtualQuery((void*)t,&mi,sizeof mi)||mi.State!=MEM_COMMIT||!(mi.Protect&0xF0)) return 0; note("%X is hooked by another mod, fine\n",a); return 1; }
static int num_of(const char* k,int d){ char f[MAX_PATH]; wsprintfA(f,"%sTopalGorev.ini",dir); return GetPrivateProfileIntA("Ayar",k,d,f); }
static int char_of(const char* k,int d){ char f[MAX_PATH],o[8]; wsprintfA(f,"%sTopalGorev.ini",dir); GetPrivateProfileStringA("Ayar",k,"",o,8,f); return *o?(*o>='a'&&*o<='z'?*o-32:(BYTE)*o):d; }
#include "trafik.c"
BOOL WINAPI DllMain(HINSTANCE h,DWORD r,LPVOID x){
    if(r==DLL_PROCESS_ATTACH){ char f[MAX_PATH]; int n=GetModuleFileNameA(h,dir,MAX_PATH),i,bad=0; DWORD d; (void)x; while(n&&dir[n-1]!='\\') n--; dir[n]=0; wsprintfA(f,"%sTopalGorev.log",dir); lg=fopen(f,"w"); if(!lg) lg=fopen("NUL","w");
        opt_on=num_of("Acik",1); opt_help=num_of("Yardim",1); opt_main=num_of("Icerik",1); i=num_of("Zorluk",2); opt_zor=i>=2; opt_hard=i<=0?1.35f:i==1?1:.8f; kPas=char_of("GecTusu",'K'); kDans=char_of("DansTusu",'J'); kKul=char_of("KullanTusu",'E'); keyname[0]=(char)kKul; opt_tel=num_of("Telefon",1); kTel=char_of("TelefonTusu",'T'); telname[0]=(char)kTel; opt_room=num_of("Oda",1); opt_fig=num_of("Figurler",1); opt_mah=num_of("Mahalle",1); opt_olay=num_of("SokakOlayi",1); opt_kayit=num_of("HizliKayit",1); opt_oto=num_of("OtoKayit",1); opt_son=num_of("SonEkrani",1); i=num_of("HizliKayitTusu",6); if(i<1||i>12) i=6; kKay=VK_F1+i-1; wsprintfA(savename,"F%d",i); opt_trafik=num_of("Trafik",2); opt_saka=num_of("Sakalar",1); opt_tv=num_of("Televizyon",1); bvol=num_of("SakaSesi",80); if(bvol<0)bvol=0; if(bvol>100)bvol=100; vol=num_of("MuzikSes",5); if(vol<0)vol=0; if(vol>10)vol=10;
        memcpy(S.b+8,"topalg",7);
        for(i=0;i<(int)(sizeof CK/sizeof*CK);i++) if(memcmp((void*)CK[i].a,CK[i].b,CK[i].n)&&!hooked(CK[i].a)){ bad++; note("bytes at %X differ\n",CK[i].a); }
        oldScripts=target_of(0x53BFC7); oldHud=target_of(0x53E4FF); if(!oldScripts||!oldHud){ bad++; note("call sites differ: %X %X\n",oldScripts,oldHud); }
        if(!golge_kapat()) note("shadow edges are left alone\n");
        if(bad||!opt_on) note("not active (%d differences, switch %d)\n",bad,opt_on); else { d=(DWORD)onScripts-0x53BFC7-5; wr(0x53BFC8,&d,4); d=(DWORD)onHud-0x53E4FF-5; wr(0x53E500,&d,4); oldBones=target_of(0x5E6664); if(oldBones){ d=(DWORD)onBones-0x5E6664-5; wr(0x5E6665,&d,4); } else note("the arm is left alone\n"); oldBig=target_of(0x58FD09); if(oldBig){ d=(DWORD)onBig-0x58FD09-5; wr(0x58FD0A,&d,4); } else note("the large words are left alone\n"); if(oldBig&&AT(BYTE,0x58FD0E)==0xE9){ oldOlum=0x58FD0E+5+AT(DWORD,0x58FD0F); d=(DWORD)onOlum-0x58FD0E-5; wr(0x58FD0F,&d,4); } else note("the word for dying is left alone\n"); note("active: scripts %X hud %X, %d missions\n",oldScripts,oldHud,NMIS); if(opt_trafik&&!tf_start()) note("the traffic is left alone\n"); } }
    return TRUE; }

#ifdef SELFTEST
__declspec(dllexport) int __cdecl st_boom(int k){ int p=bpeak; beat_=GetTickCount(); if(k>=0) boom(k); bpeak=0; return p; }
__declspec(dllexport) int __cdecl st_body(int k,int car,int h,int v){ static float p[3]={5,6,7},m[9]={0,1,0,-1,0,0,0,0,1},s[3]={50,100,-150}; switch(k){ case 0: return ent_put(car,h,p,m,s,s); case 1: ent_solid(car,h,v); break; case 2: return ent_bits(h,v>=0,v); case 3: ent_skip(h,v); break; case 4: ent_stand(0); break; case 5: pad_off(v); break; } return 0; }
__declspec(dllexport) void* __cdecl st_tf(int mission,int driving){ if(mission>=0) tf_run(mission,driving); return &TF; }
__declspec(dllexport) void* __cdecl st_script(void){ return S.b; }
__declspec(dllexport) int __cdecl st_paint(int h,int look){ paint_sul(h,look); return is_sul(h); }
__declspec(dllexport) int __cdecl st_move(void){ return move_old(); }
__declspec(dllexport) int __cdecl st_slot(int s){ return w_slot(s); }
__declspec(dllexport) int __cdecl st_save(int s,int kind){ return w_save(s,kind,0); }
__declspec(dllexport) int __cdecl st_big(int ok,unsigned now){ int r; ready=ok; g.now=now; cm=-1; r=((DWORD)onBig-0x58FD0E)==AT(DWORD,0x58FD0A); ((void(__cdecl*)(void))target_of(0x58FD09))(); ready=0; return BM.k|(BM.resp<<4)|(r<<8)|(BM.cash<<12); }
__declspec(dllexport) int __cdecl st_istat(int id){ return istat(id); }
__declspec(dllexport) int __cdecl st_bones(char* hier,int kind,float t,float hx,float hy){ int i; g.hx=hx; g.hy=hy; HN.t=t; for(i=0;i<3;i++) HN.kw[i]=(float)(i==kind); HN.ang=.1f; return bones_pose(hier); }
__declspec(dllexport) void __cdecl st_hand(int want,int kind,int now){ g.now=now; g.dt=.033f; g.alive=g.playing=1; HN.land=now; hand_(want,kind,0,0); hand_run(); }
__declspec(dllexport) void __cdecl st_solpose(int p,float dt){ g.dt=dt; g.alive=g.playing=1; HN.want=1; HN.lp=p; HN.land=g.now; hand_run(); }
__declspec(dllexport) void __cdecl st_solget(int* a){ a[0]=HN.la; a[1]=HN.lb; a[2]=(int)(HN.lm*1000); }
__declspec(dllexport) void __cdecl st_cam(int on){ if(on){ op(0x41D,"f",.1); op(0x922,"ffii",84.,84.,500,0); } else op(0x925,""); }
__declspec(dllexport) float* __cdecl st_lens(char* hier){ g.now=1; lens_note(hier); return LN.cam; }
__declspec(dllexport) float __cdecl st_handt(void){ return HN.st?HN.t:-1; }
__declspec(dllexport) void __cdecl st_keys(int on){ P.on=on; P.tail=0; phonekeys(); P.on=0; }
__declspec(dllexport) void __cdecl st_foes(int mi,int t){ cm=mi; g.now+=t; foes_run(); cm=-1; }
__declspec(dllexport) void __cdecl st_hurt(float e){ hurt(e); }
__declspec(dllexport) unsigned __cdecl st_mask(int mi){ return foes[mi]; }
__declspec(dllexport) int __cdecl st_pts(int add){ if(add) pts_add(add); return pts(); }
__declspec(dllexport) int __cdecl st_buy(int i){ g.ped=AT(int,0xA49960+12)?AT(int,0xA49960+12):g.ped; g.maxhp=(float)AT(BYTE,PINFO+0x14F); wait_gun=0; R.msg=0; buy(i); return R.msgok; }
__declspec(dllexport) int __cdecl st_f(int id,const char* f,float a,float b,float c,int i){ int o=0; if(!strcmp(f,"fffiI")) op(id,f,a,b,c,i,&o); else if(!strcmp(f,"fff")) op(id,f,a,b,c); else if(!strcmp(f,"ff")) op(id,f,a,b); return o; }
__declspec(dllexport) int __cdecl st_onmis(void){ return onmis(); }
__declspec(dllexport) int __cdecl st_dress(int k){ return dress_tab(k); }
__declspec(dllexport) int __cdecl st_room(void){ return roomok(); }
__declspec(dllexport) int __cdecl st_patch(BYTE* b,int* o){ int r=patch(b); o[0]=nst; o[1]=lastpatch; o[2]=nst?(int)stub[0]:0; o[3]=nst?sgate[0]:-1; return r; }
__declspec(dllexport) int __cdecl st_gate(BYTE* ip,int open){ int k=gate_at(ip); if(open&&k>=0) gate_open(k); return k; }
__declspec(dllexport) void __cdecl st_watch(BYTE* ip){ g.gate=-1; watch(ip); }
__declspec(dllexport) void __cdecl st_still(int on){ w_still(on); }
__declspec(dllexport) void __cdecl st_amb(int h,int w){ if(h>=0) w_clock(h); w_weather(w); }
__declspec(dllexport) int __cdecl st_op1(int id,int kind,float a,float b,float c,int i1,int i2){ int o=0; switch(kind){ case 0: op(id,"i",i1); break; case 1: op(id,"f",a); break; case 2: op(id,"ii",i1,i2); break; case 3: op(id,"fffI",a,b,c,&o); break; case 4: glow(i1,a,b,c,1.5f,200,100,50); break; case 5: return op(id,""); case 6: return op(id,"i",i1); } return o; }
__declspec(dllexport) int __cdecl st_hooks(DWORD* a){ a[0]=(DWORD)onScripts; a[1]=(DWORD)onHud; return NMIS; }
__declspec(dllexport) void __cdecl st_w(int k,float v){ if(k==0) w_time(v); if(k==2) w_traffic(v); }
__declspec(dllexport) int __cdecl st_gather(int* o){ int r=gather(); o[0]=g.mission; o[1]=g.msg; o[2]=g.msgn; o[3]=g.tgt; o[4]=(int)g.tx; o[5]=(int)g.ty; o[6]=g.kind; o[7]=(int)g.x; o[8]=g.ped; o[9]=g.playing; o[10]=g.passed; return r; }
#endif
