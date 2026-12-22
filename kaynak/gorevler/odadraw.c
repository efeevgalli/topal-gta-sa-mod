/* panels of the fan house; included by draw.c */
static void keycap(float x,float y,const char* k,float a){ float w=twid(FS,k)+18; rbox(I_PANEL,6,x,y,w,28,al(WHIT,a),al(WHIT,a)); text(FS,k,x+w/2,y+21,0xFF221036u,a,0,.5f); }
static float hint(float x,float y,const char* k,const char* t,float a){ keycap(x,y,k,a); x+=twid(FS,k)+18+8; text(FS,t,x,y+21,GREY,a,0,0); return x+twid(FS,t)+22; }
static float hintw(const char* k,const char* t){ return twid(FS,k)+18+8+twid(FS,t)+22; }
static void draw_raf(void);
static void prompt(const char* t){ float k=twid(FS,keyname)+18,w=k+twid(FA,t)+52,x=960+OX_/S_/2-w/2,y=856; panel(x,y,w,50,1); keycap(x+18,y+11,keyname,1); text(FA,t,x+18+k+14,y+35,WHIT,1,0,0); }
static void prompt2(const char* t){ float w=twid(FA,t)+44,x=960+OX_/S_/2-w/2; panel(x,856,w,50,1); text(FA,t,x+w/2,891,WHIT,1,0,.5f); }
static void chip(float x,float y){ char m[16],t[32]; float w; num(m,pts()); sprintf(t,"%s puan",m); w=twid(FA,t)+74; panel(x,y,w,48,1); ic(I_YILDIZ,x+14,y+7,1,WHIT,WHIT); text(FA,t,x+56,y+34,WHIT,1,0,0); }
static void msgline(float x,float y,float w){ float e=(g.now-R.msgt)*.001f,a=e>3.6f?(4-e)*2.5f:1; if(!R.msg||a<=0) return; text(FS,R.msg,x+w/2,y,R.msgok?0xFF6FE58Eu:0xFFFF7A86u,a,0,.5f); }
static void head(float x,float y,float w,const char* t){ char m[16]; text(FB,t,x+24,y+48,WHIT,1,0,0); num(m,pts()); ic(I_YILDIZ,x+w-58,y+18,1,WHIT,WHIT); text(FA,m,x+w-66,y+45,GOLD,1,0,1); box(x+24,y+66,w-48,2,CYAN,VIOL); }
static void row(float x,float y,float w,int sel,const char* n,const char* r,unsigned c,unsigned rc){ if(sel) rbox(I_PANEL,10,x+14,y,w-28,36,al(CYAN,.30f),al(VIOL,.45f)); if(sel) rbox(I_HAP,3,x+14,y+6,6,24,CYAN,CYAN); text(FA,n,x+32,y+27,c,1,0,0); text(FA,r,x+w-32,y+27,rc,1,0,1); }
static void draw_shop(void){
    float x=LX,y=110,w=600,h; int i; char m[24]; h=78+NIT*37+104; panel(x,y,w,h,1); head(x,y,w,"Puan d\xfckk\xe2n\xfd");
    for(i=0;i<NIT;i++){ int o=owned(i),p=price(i),can_=pts()>=p; if(o) strcpy(m,i==I_JET||i==I_ARAC?"DI\xde""ARIDA":"ALINDI"); else sprintf(m,"%d",p); row(x,y+78+i*37,w,i==R.sel,IT[i].n,m,o?GREY:WHIT,o?0xFF6FE58Eu:can_?GOLD:0xFF8C8499u); if(i==I_CANP&&!o){ int k; for(k=0;k<3;k++) rbox(I_HAP,5,x+40+twid(FA,IT[i].n)+k*16,y+78+i*37+13,11,11,k<canlv()?0xFF6FE58Eu:0x50FFFFFFu,k<canlv()?0xFF6FE58Eu:0x50FFFFFFu); } }
    y+=78+NIT*37; text(FS,IT[R.sel].d,x+32,y+28,WHIT,.9f,0,0); msgline(x,y+56,w); y+=66; x+=24; x=hint(x,y,"W/S","se\xe7",1); x=hint(x,y,keyname,"al",1); hint(x,y,"Q","kapat",1); }
static void draw_board(void){
    float x=LX,y=170,w=600,h=78+8*37+108; int i; char m[16]; panel(x,y,w,h,1); head(x,y,w,"Ek g\xf6rev panosu");
    for(i=0;i<7;i++){ sprintf(m,"+%d",jobs[i].rew); row(x,y+78+i*37,w,i==R.sel,JN[i],m,WHIT,GOLD); } row(x,y+78+7*37+6,w,R.sel==7,"Yolda kendili\xf0inden i\xfe gelsin",bits()&B_OTO?"A\xc7IK":"KAPALI",WHIT,bits()&B_OTO?0xFF6FE58Eu:GREY);
    y+=78+8*37+6; text(FS,R.sel==7?"A\xe7\xfdkken ara\xe7 s\xfcrerken ara s\xfdra bir i\xfe \xe7\xfdkar. K ile ge\xe7""ebilirsin.":"\xdd\xfe d\xfd\xfe""ar\xfd""da, bir araca binince ba\xfelar. \xddstedi\xf0in kadar tekrarla.",x+32,y+28,WHIT,.9f,0,0); msgline(x,y+54,w); y+=64; x+=24; x=hint(x,y,"W/S","se\xe7",1); x=hint(x,y,keyname,"al",1); hint(x,y,"Q","kapat",1); }
static void draw_gard(void){
    float x=LX,y=170,w=600,h=78+(NKI+1)*40+112; int i,wn=worn(),k=R.sel; char m[24],t[90]; panel(x,y,w,h,1); head(x,y,w,"Gard\xfdrop");
    for(i=0;i<=NKI;i++){ int o=kown(i),a=kopen(i); unsigned c=0xFF6FE58Eu; if(i==wn) strcpy(m,"\xdcZER\xddNDE"); else if(o){ strcpy(m,"G\xddY"); c=CYAN; } else if(!a){ strcpy(m,"K\xddL\xddTL\xdd"); c=0xFF8C8499u; } else { sprintf(m,"%d",KI[i].p); c=pts()>=KI[i].p?GOLD:0xFFFF7A86u; } row(x,y+80+i*40,w,i==k,KI[i].n,m,o||a?WHIT:GREY,c); }
    y+=78+(NKI+1)*40; if(kown(k)||kopen(k)) text(FS,KI[k].d,x+32,y+32,WHIT,.9f,0,0); else { sprintf(t,"\"%s\" g\xf6revinden sonra a\xe7\xfdl\xfdr.",KI[k].m); text(FS,t,x+32,y+32,GOLD,.9f,0,0); } msgline(x,y+60,w); y+=70; x+=24; x=hint(x,y,"W/S","se\xe7",1); x=hint(x,y,keyname,kown(k)?"giy":"al",1); hint(x,y,"Q","kapat",1); }
static void hints3(float y,const char* a,const char* b){ float w=hintw(keyname,a)+hintw("Q",b)+18,x=960+OX_/S_/2-w/2; panel(x,y,w,48,1); x=hint(x+20,y+10,keyname,a,1); hint(x,y+10,"Q",b,1); }
static void draw_punch(void){
    float w=560,x=960+OX_/S_/2-w/2,y=560,h=176; int i; char m[40]; panel(x,y,w,h,1); text(FB,"Yumruk makinesi",x+24,y+44,WHIT,1,0,0); sprintf(m,"Rekor %d",sget(SY)); text(FS,m,x+w-24,y+42,GOLD,1,0,1);
    if(R.pun<2){ float t=(g.now-R.u0)*.00085f,p; static const unsigned K[3]={0xFFE14650u,0xFFFFC24Bu,0xFF46CD6Eu}; t-=floorf(t); p=t<.5f?t*2:2-t*2; for(i=0;i<28;i++){ float u=fabsf((i+.5f)/28-.5f)*2; unsigned c=u>.5f?mx(K[1],K[0],(u-.5f)*2):mx(K[2],K[1],u*2); box(x+30+i*(w-60)/28+1,y+78,(w-60)/28-2,30,c,c); } if(R.pun==0) rbox(I_HAP,4,x+30+p*(w-60)-4,y+68,8,50,WHIT,WHIT); text(FS,"\xc7izgi tam ortadayken vur.",x+w/2,y+148,GREY,1,0,.5f); }
    else { float k=(g.now-R.u0)*.0012f; int v=(int)(R.hit*ease(k)); sprintf(m,"%d",v); text(FB,m,x+w/2,y+102,GOLD,1,1,.5f); pbar(x+60,y+114,w-120,15,v/999.f,CYAN,VIOL,1); msgline(x,y+158,w); } hints3(y+h+12,R.pun==2?"tekrar":"vur","b\xfdrak"); }
static void draw_wheel(void){ float w=560,x=960+OX_/S_/2-w/2,y=890; panel(x,y,w,60,1); if(R.spun) text(FA,"\xc7""ark d\xf6n\xfcyor...",x+w/2,y+39,WHIT,1,0,.5f); else if(R.msg) text(FA,R.msg,x+w/2,y+39,R.msgok?0xFF6FE58Eu:0xFFFF7A86u,1,0,.5f); if(!R.spun) hints3(y+72,"tekrar \xe7""evir (5 puan)","b\xfdrak"); }
static void draw_arcade(void){
    float W=720,H=640,x=960+OX_/S_/2-W/2,y=150,fx=x+30,fy=y+74,fw=W-60,fh=H-150; int i; char m[48]; panel(x-6,y-6,W+12,H+12,1); rbox(I_PANEL,14,x,y,W,H,0xF2080412u,0xF2080412u);
    text(FB,"TOPAL SALDIRIYOR",x+30,y+46,CYAN,1,0,0); sprintf(m,"Skor %d   Rekor %d",A.score,sget(SA)); text(FS,m,x+W-30,y+44,WHIT,1,0,1); box(fx,fy-8,fw,2,CYAN,VIOL);
#define PX(v) (fx+(v)*fw)
#define PY(v) (fy+(v)*fh)
    for(i=0;i<40;i++){ float a=(float)((i*7919)%997)/997,b=(float)((i*6151+(g.now>>(5+i%2)))%1009)/1009; box(PX(a),PY(b),2,2,0x60FFFFFFu,0x60FFFFFFu); }
    for(i=0;i<32;i++) if(A.al>>i&1){ static const unsigned K[4]={0xFFFF5AC8u,0xFFB042E8u,0xFF48D6F0u,0xFF46CD6Eu}; unsigned c=K[i/8]; float cx=PX(AEX(i%8)),cy=PY(AEY(i/8)),s=3.6f; int t=(g.now/400)&1; box(cx-5*s,cy-2*s,10*s,4*s,c,c); box(cx-3*s,cy-4*s,6*s,2*s,c,c); box(cx-(t?5:4)*s,cy+2*s,2*s,2*s,c,c); box(cx+(t?3:2)*s,cy+2*s,2*s,2*s,c,c); box(cx-3*s,cy-1.5f*s,2*s,2*s,0xFF080412u,0xFF080412u); box(cx+1*s,cy-1.5f*s,2*s,2*s,0xFF080412u,0xFF080412u); }
    for(i=0;i<3;i++) if(A.by[i]>0) box(PX(A.bx[i])-2,PY(A.by[i])-8,4,16,WHIT,WHIT); for(i=0;i<5;i++) if(A.sy[i]>0) box(PX(A.sx[i])-3,PY(A.sy[i])-7,6,14,0xFFFF5060u,0xFFFF5060u);
    if(!(g.now-A.hurt<1400&&A.hurt&&(g.now/120&1))){ float cx=PX(A.x),cy=PY(.94f); box(cx-24,cy,48,14,GOLD,GOLD); box(cx-13,cy-8,26,8,GOLD,GOLD); box(cx-4,cy-18,8,10,GOLD,GOLD); }
    box(fx,PY(1)+4,fw,2,CYAN,VIOL); for(i=0;i<A.lives;i++) rbox(I_HAP,8,fx+i*26,PY(1)+20,18,18,0xFFFF5060u,0xFFFF5060u);
    if(A.over){ rbox(I_PANEL,14,x+170,y+250,W-340,150,0xF0221036u,0xF0221036u); text(FB,"OYUN B\xddTT\xdd",x+W/2,y+305,WHIT,1,0,.5f); sprintf(m,"Skor %d",A.score); text(FA,m,x+W/2,y+342,GOLD,1,0,.5f); msgline(x,y+376,W); }
    { float q=x+W-30-hintw("A/D","git")-hintw(keyname,A.over?"tekrar":"ate\xfe")-hintw("Q","b\xfdrak")+22; if(!A.over) q=hint(q,PY(1)+16,"A/D","git",1); else q+=hintw("A/D","git"); q=hint(q,PY(1)+16,keyname,A.over?"tekrar":"ate\xfe",1); hint(q,PY(1)+16,"Q","b\xfdrak",1); } }
static void oda_draw(void){
    if(R.st==0){ if(R.near_==100) prompt2("Topal'\xfdn evi: kap\xfdya y\xfcr\xfc"); return; } if(R.st!=3) return; chip(LX,44);
    switch(R.ui){ case UI_DUKKAN: draw_shop(); return; case UI_PANO: draw_board(); return; case UI_YUMRUK: draw_punch(); return; case UI_CARK: draw_wheel(); return; case UI_ATARI: draw_arcade(); return; case UI_GARD: draw_gard(); return; case UI_RAF: draw_raf(); return; case UI_DANS: hints3(856,"dans\xfd bitir","b\xfdrak"); return; }
    if(R.near_>=0&&R.near_<NSPOT) prompt(R.near_==4?MUZ[R.music]:SPOT[R.near_].t); }
