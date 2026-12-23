/* a player who knows how every new kind of play works. returns 0 for the old kinds */
static void vehicle(int k);
static float cv[2]; static int slot_[8];
static void press_(int* k,int every){ if((int)(g.now/33)%every==0) *k=1; }
static void drv(float tx,float ty,float v){                                  /* a careful driver: speed and direction change little by little */
    float l=d2(tx,ty),dx,dy,ax,ay,a; if(l<.05f) l=.05f; if(l<60) v=v<sqrtf(2*2.2f*l)?v:sqrtf(2*2.2f*l); dx=(tx-g.x)/l*v; dy=(ty-g.y)/l*v; ax=dx-cv[0]; ay=dy-cv[1]; a=sqrtf(ax*ax+ay*ay); if(a>5*g.dt){ ax*=5*g.dt/a; ay*=5*g.dt/a; } cv[0]+=ax; cv[1]+=ay; g.x+=cv[0]*g.dt; g.y+=cv[1]*g.dt; g.vx=cv[0]; g.vy=cv[1]; a=sqrtf(cv[0]*cv[0]+cv[1]*cv[1]); g.spd=a*3.6f; if(a>.5f){ g.hx=cv[0]/a; g.hy=cv[1]/a; } }
static void to_(float x,float y,float v){ if(g.kind) mv(x,y,d2(x,y)>30?22.f:d2(x,y)>2?6.f:2.f); else mv(x,y,v); }
static void hit(int h,int d){ if(h>0&&h<ne&&en[h].used&&!en[h].immune&&!en[h].dead){ en[h].hp-=d; if(en[h].hp<=0){ en[h].dead=1; g.kills++; } } }
static void say_(void){ int i; const DLG* d=dlg+T.b->ref; if(Z.ds==3&&g.now-Z.ut>600) for(i=0;i<3;i++) if(Z.perm[i]==(quick&&rnd(3)==0?1:d->q[Z.dq].ok)) g.dig=i+1; }
static int foot_(void){ return SCENE(T.b->type)&&Z.go==2&&g.kind; }
static int yeni(const BEAT* b){
    int i,t; float r; g.pt=g.pu=g.pd=g.pl=g.pr=g.pok=g.pbk=g.psp=g.ku=g.hu=g.hl=g.hr=g.hup=g.hdn=g.hk=0; g.dig=-1; crouch_=0;
    if(!b){ if(CH.gate>=0&&CH.i<gates[CH.gate].n){ const BEAT* n=mb+gates[CH.gate].beat+CH.i; if(n->cond==C_DRIVE&&(g.kind<1||g.kind>3)) vehicle(1); if(n->cond==C_FLY) vehicle(5); if(n->cond==C_FOOT||n->type==T_THUGS) vehicle(0); cv[0]=cv[1]=0; g.hp=100; } return 0; }
    t=b->type; if(!SCENE(t)) return 0; if(player==2){ if(rnd(500)==0) hit(1+rnd(ne),500); if(rnd(300)==0) vehicle(g.kind?0:1); }
    if(foot_()&&(t==T_DINLE||t==T_FOTO||t==T_SIZ||t==T_TASI||t==T_KUR||t==T_SAVUN||t==T_KORU||t==T_YAYA||t==T_SORGU||t==T_BUL||t==T_GOLGE||t==T_REIS||t==T_SELFI)){ vehicle(0); return 1; }
    if(TAM(b)&&Z.go>0&&Z.go<3&&player!=2){ if(d2(T.ox,T.oy)<40) g.z=T.oz+1; if(!g.kind&&d2(T.ox,T.oy)>120) vehicle(1); if(g.kind&&d2(T.ox,T.oy)<15) vehicle(0); if(g.kind) to_(T.ox,T.oy,12); else mv(T.ox,T.oy,3); return 1; }
    if(T.b->cond==C_ANY&&Z.go==1){ if(!g.kind&&d2(T.ox,T.oy)>120) vehicle(1); to_(T.ox,T.oy,6); return 1; }
    switch(t){
        case T_ARA: case T_SORU: case T_KONUS: if(t==T_KONUS&&T.st>=2){ if(Z.n) hit(Z.p->h,rnd(12)); return 1; } if(t==T_ARA){ if(!P.on){ press_(&g.pt,30); return 1; } if(T.st==1){ if(P.gm==GM_GELEN) press_(&g.pok,20); else if(P.gm==GM_LISTE){ if(Z.sel==Z.pos) press_(&g.pok,12); else press_(&g.pd,8); } else if((int)strlen(Z.dial)<4){ if((g.now/33)%8==0) g.dig=Z.num[strlen(Z.dial)]-'0'; } else press_(&g.pok,10); return 1; } } say_(); if(t==T_ARA&&g.kind) mv(g.x+99,g.y+30,12); return 1;
        case T_DINLE: if(T.st==1){ r=d2(Z.p->x,Z.p->y); if(r>9.5f) mv(Z.p->x,Z.p->y,2.5f); else if(r<7) mv(2*g.x-Z.p->x,2*g.y-Z.p->y,2.5f); } else say_(); return 1;
        case T_FOTO: if(!P.on||P.selfie!=2){ for(i=0;i<Z.n;i++) if(!Z.p[i].k&&d2(Z.p[i].x,Z.p[i].y)>36){ mv(Z.p[i].x,Z.p[i].y,3); return 1; } if(T.st) press_(&g.pt,25); return 1; } for(i=0;i<Z.n;i++) if(!Z.p[i].k){ float a=atan2f(Z.p[i].y-g.y,Z.p[i].x-g.x)-P.yaw; while(a>PI_) a-=2*PI_; while(a<-PI_) a+=2*PI_; if(a>.05f) g.hl=1; else if(a<-.05f) g.hr=1; else press_(&g.pok,15); break; } return 1;
        case T_SINYAL: if(T.st) to_(Z.f[0],Z.f[1],5); return 1;
        case T_KILIT: if(Z.fz&&g.now-Z.ut>300&&fabsf(pinat(Z.pos)-Z.f[Z.pos])<.05f) g.pok=1; return 1;
        case T_KABLO: if(Z.fz&&(g.now/33)%30==0) for(i=0;i<Z.len;i++) if(Z.in[i]==Z.seq[Z.pos]) g.dig=i+1; return 1;
        case T_SIFRE: if(Z.fz&&(g.now/33)%10==0) g.dig=Z.err>1?Z.seq[Z.pos]:1+rnd(6); return 1;
        case T_HAFIZA: if(Z.fz&&Z.ds==1&&(g.now/33)%12==0){ int* K[4]; K[0]=&g.pu; K[1]=&g.pr; K[2]=&g.pd; K[3]=&g.pl; *K[Z.seq[Z.pos]]=1; } return 1;
        case T_NABIZ: { float ph=Z.v/.95f,k=floorf(ph+.5f); if(Z.fz&&k>0&&(int)k!=Z.k&&fabsf(ph-k)<.05f) g.pok=1; return 1; }
        case T_DENGE: { float e=Z.v+Z.w*.45f; if(e>.05f) g.hl=1; if(e<-.05f) g.hr=1; return 1; }
        case T_HAT: if(Z.fz){ float a=Z.f[0]-Z.f[2],c=Z.f[1]-Z.f[3]; if(a>.012f) g.hr=1; if(a<-.012f) g.hl=1; if(c>.012f) g.hup=1; if(c<-.012f) g.hdn=1; } return 1;
        case T_SIZ: if(T.st<2) return 1; crouch_=1; if(Z.alarm){ for(i=0;i<Z.n;i++) if(!gone(Z.p+i)){ if(rnd(20)==0) hit(Z.p[i].h,40); return 1; } mv(Z.f[0],Z.f[1],5); return 1; }
            { float ax=0,ay=0,l=d2(Z.f[0],Z.f[1])+.01f; for(i=0;i<Z.n;i++) if(!gone(Z.p+i)){ ZP* p=Z.p+i; float hd=en[p->h].hd*.0174533f,dx=g.x-p->x,dy=g.y-p->y,q=hyp(dx,dy)+.01f,c=(-sinf(hd)*dx+cosf(hd)*dy)/q; if(q<13){ float w=(13-q)/13*(c>.3f?2.2f:.9f); ax+=dx/q*w; ay+=dy/q*w; } } ax+=(Z.f[0]-g.x)/l; ay+=(Z.f[1]-g.y)/l; mv(g.x+ax*9,g.y+ay*9,1.8f); } return 1;
        case T_TASI: if(!T.st) return 1; if(Z.held) mv(T.ox,T.oy,3); else for(i=0;i<Z.no;i++) if(Z.o[i].h&&!Z.o[i].k){ mv(Z.o[i].x,Z.o[i].y,5); break; } return 1;
        case T_KUR: if(!T.st) return 1; for(i=0;i<Z.len;i++) if(!Z.o[i].k){ if(d2(Z.o[i].x,Z.o[i].y)>.6f) mv(Z.o[i].x,Z.o[i].y,5); else g.hu=1; break; } return 1;
        case T_SAVUN: for(i=0;i<Z.n;i++) if(rnd(90)==0) hit(Z.p[i].h,60); if(d2(T.ox,T.oy)>9) mv(T.ox,T.oy,4); return 1;
        case T_KORU: for(i=1;i<Z.n;i++) if(rnd(100)==0) hit(Z.p[i].h,60); if(Z.n&&rnd(200)==0) hit(Z.p->h,8); return 1;
        case T_YAYA: if(Z.n&&T.st==1) mv(Z.p->x,Z.p->y,6.2f); return 1;
        case T_SORGU: if(Z.n&&T.st==1){ if(d2(Z.p->x,Z.p->y)>1.8f) mv(Z.p->x,Z.p->y,5); if(rnd(25)==0) hit(Z.p->h,18); } return 1;
        case T_BUL: if(T.st==1) for(i=0;i<Z.n;i++) if(Z.p[i].k==b->a){ if(d2(Z.p[i].x,Z.p[i].y)>1.5f) mv(Z.p[i].x,Z.p[i].y,4); else press_(&g.ku,9); } return 1;
        case T_GOLGE: if(Z.n&&T.st==1){ r=d2(Z.p->x,Z.p->y); if(r>13) mv(Z.p->x,Z.p->y,2.4f); else if(r<8) mv(2*g.x-Z.p->x,2*g.y-Z.p->y,2); } return 1;
        case T_KAC: mv(g.x+99,g.y+20,g.kind?20.f:6.4f); return 1;
        case T_ROTA: if(T.st) mv(T.ox,T.oy,b->b*1.15f); else mv(g.x+g.hx*99,g.y+g.hy*99,12); return 1;
        case T_HIZB: mv(g.x+cosf(g.now*.0001f)*999,g.y+sinf(g.now*.0001f)*999,(b->a+12)/3.6f); return 1;
        case T_YUK: if(Z.go==1) drv(T.ox,T.oy,15); else drv(g.x+g.hx*50,g.y+g.hy*50,2); return 1;
        case T_YAKIT: if(T.st) mv(T.ox,T.oy,20); else mv(g.x+g.hx*99,g.y+g.hy*99,15); return 1;
        case T_PARK: if(Z.go==1){ to_(T.ox,T.oy,5); return 1; } if(d2(T.ox,T.oy)>.4f) mv(T.ox,T.oy,2); else { float a=T.oh*.0174533f; g.hx=-sinf(a); g.hy=cosf(a); } return 1;
        case T_YANYANA: if(T.st){ EN* e=en+Z.c[0].h; float x=e->x-0.f,y=e->y+3.2f; r=d2(x,y); if(r>2) mv(x,y,r>12?24.f:e->spd+3); else { g.x=x; g.y=y; g.spd=e->spd*3.6f; g.vx=e->spd; } } return 1;
        case T_KONVOY: if(T.st){ EN* e=en+Z.c[0].h; mv(e->x,e->y+5,20); for(i=1;i<Z.nc;i++) if(rnd(500)==0) en[Z.c[i].h].dead=1; if(rnd(60)==0) e->hp-=12; } else mv(g.x+99,g.y,13); return 1;
        case T_PAKET: if(!T.st&&!Z.held){ mv(g.x+g.hx*99,g.y+g.hy*99,14); return 1; } { float dx=T.ox-g.x,dy=T.oy-g.y,l=hyp(dx,dy)+.01f,px=-dy/l*7,py=dx/l*7,f; if(l>24) mv(T.ox+px,T.oy+py,15); else mv(g.x+g.hx*99,g.y+g.hy*99,15); f=(T.ox-g.x)*g.hx+(T.oy-g.y)*g.hy; if(!Z.held&&fabsf(f-g.spd/3.6f*.6f)<1.6f&&l<40) g.ku=1; } return 1;
        case T_DEVRIYE: if(!T.st||Z.go<1){ if(Z.go==1&&d2(T.ox,T.oy)>520) mv(T.ox,T.oy,17); else mv(g.x+99,g.y,9); return 1; } { float n=999; for(i=0;i<Z.nc;i++) if(!cgone(i)){ r=d2(en[Z.c[i].h].x,en[Z.c[i].h].y); if(r<n) n=r; } mv(T.ox,T.oy,n<55?12.f:17.f); } return 1;
        case T_POLIS: mv(g.x+99,g.y,20); if(g.wanted&&rnd(300)==0) g.wanted--; return 1;
        case T_KSIFRE: if(Z.go==1){ to_(T.ox,T.oy,5); return 1; } { const char* c=rts_kod[b->a]; int e=(g.now/33)%28; if(Z.pos<(int)strlen(c)) g.hk=e<(c[Z.pos]=='-'?20:5); } return 1;
        case T_ASILI: if(T.st){ g.z+=(T.oz-g.z)*.05f; if(d2(T.ox,T.oy)>9) mv(T.ox,T.oy,g.kind==5?45.f:9.f); else g.z=T.oz; } return 1;
        case T_ALCAK: g.z+=(20-g.z)*.05f; mv(g.x+99,g.y,45); return 1;
        case T_BIRAK: if(T.st){ float h=g.z-2.5f-T.oz,tf=sqrtf(2*(h>0?h:0)/9.8f); mv(T.ox+g.hx*40,T.oy+g.hy*40,30); r=(T.ox-g.x)*g.hx+(T.oy-g.y)*g.hy; if(!Z.held&&fabsf(r-30*tf)<5) g.ku=1; } else mv(g.x+99,g.y,30); return 1;
        case T_REIS: if(bos[b->ref].style==RS_ARAC){ if(Z.nc){ EN* e=en+Z.c[0].h; r=d2(e->x,e->y); mv(e->x,e->y+4,r>14?26.f:e->spd); if(T.st==3&&r<25&&rnd(18)==0) e->hp-=60; else if(r<25&&rnd(60)==0) e->hp-=40; } return 1; }
            if(!Z.n) return 1; { ZP* p=Z.p; int st=bos[b->ref].style; if(st==RS_BOGA&&T.st==4){ float dx=g.x-p->x,dy=g.y-p->y,l=hyp(dx,dy)+.01f; mv(g.x-dy/l*9,g.y+dx/l*9,5.5f); return 1; }
              if(st==RS_NISAN&&Z.no) for(i=0;i<Z.no;i++) if(!Z.o[i].k){ float dx=g.x-Z.o[i].x,dy=g.y-Z.o[i].y,l=hyp(dx,dy)+.01f; if(l<4.5f){ mv(g.x+dx/l*9,g.y+dy/l*9,5.5f); return 1; } }
              if(st==RS_ZIRH&&!Z.alarm&&Z.no) for(i=0;i<3;i++) if(!Z.o[i].k){ mv(Z.o[i].x,Z.o[i].y,5.5f); return 1; }
              for(i=Z.n-1;i>0;i--) if(!gone(Z.p+i)){ if(rnd(35)==0) hit(Z.p[i].h,60); return 1; }
              if(p->h&&rnd(16)==0) hit(p->h,22); } return 1;
        case T_KOMBO: if(rnd(40)==0) g.kills++; return 1; case T_SILAH: { static const int W[6]={0,22,25,29,31,34}; g.wep=W[b->a]; if(rnd(80)==0) g.kills++; return 1; }
        case T_GERI: g.hx=1; g.hy=0; g.vx=-8; g.spd=29; g.x-=.26f; return 1; case T_FREN: if(!T.st||(g.now/1000)%6<4) mv(g.x+99,g.y,(b->a+5)/3.6f); return 1;
        case T_ATLA: if((g.now-T.t0)>4000&&g.kind){ vehicle(0); return 1; } if(g.kind) mv(g.x+99,g.y,(b->a+8)/3.6f); return 1;
        case T_SELFI: if(!P.on) press_(&g.pt,25); else if(P.selfie==1) press_(&g.pok,40); return 1; }
    return 1; }
