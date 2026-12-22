__declspec(dllexport) void __cdecl st_ptr(void** o){ o[0]=rps; o[1]=&mark; o[2]=yaz; o[3]=yon; o[4]=iz; o[5]=&KC; o[6]=&CB; o[7]=v3; o[8]=(void*)sizeof(RP); o[9]=&fire_ent; o[10]=&now; o[11]=onBones; o[12]=onDamage; o[13]=onImpact; o[14]=onFire; o[15]=frame; o[16]=onAlive; o[17]=&oldAlive; o[18]=&oldBones; o[19]=onTraces; }
__declspec(dllexport) void __cdecl st_now(unsigned t){ now=now_=t; }
__declspec(dllexport) int __cdecl st_iz(const float* cp){ return iz_build(cp); }
__declspec(dllexport) int __cdecl st_draw(int w,int h,VX* o){ SW_=w; SH_=h; S_=h/1080.f; nv=0; { int i; if(hr.on) draw_hair(&hr); hr.on=0; draw_mark(&mark); for(i=0;i<6;i++) draw_dir(&yon[i]); for(i=0;i<3;i++) draw_text(&yaz[i],i); if(pname>=0) draw_name(wd[pname].ad,wd[pname].col,tname); } i3[0]=0; memcpy(o,vb,nv*sizeof(VX)); return nv; }
__declspec(dllexport) void __cdecl st_set(int k,float x,float y,int kind,int head,int arm,float str,const char* s,int row,unsigned c){ if(k==0){ mark.t0=now; mark.x=x; mark.y=y; mark.kind=kind; mark.head=head; mark.arm=arm; mark.str=str; } if(k==1) say(row,s,c); if(k==2){ yon[row].t0=now; yon[row].ang=x; yon[row].str=str; } if(k==3){ pname=row; tname=now; } if(k==4){ float g=10,sp=0; sscanf(s,"%f %f",&g,&sp); memset(&hr,0,sizeof hr); hr.on=1; hr.x=x; hr.y=y; hr.cls=kind; hr.who=head; hr.low=arm&1; hr.dry=(arm&2)!=0; hr.boom=str; hr.reload=row<0?-1.f:row*.01f; hr.mov=g; hr.spin=sp; hr.k=1; } }
__declspec(dllexport) void __cdecl st_gore(const float* cam){ gore_build(cam); gflush(); }
__declspec(dllexport) void __cdecl st_render(char* e){ onRender(e,0); }
__declspec(dllexport) int __cdecl st_cut(char* e,int L,const float* d,float sp){ return cut(e,L,d,sp); }
__declspec(dllexport) void __cdecl st_count(int* o){ int i; memset(o,0,24); for(i=0;i<NDK;i++) if(dk[i].life) o[0]++; for(i=0;i<NDR;i++) if(dr[i].life) o[1]++; for(i=0;i<NWN;i++) if(wn[i].h) o[2]++; for(i=0;i<NPC;i++){ if(pc[i].on) o[3]++; if(pc[i].rest) o[4]++; } o[5]=o_kan<<16|o_uzuv; }
__declspec(dllexport) void __cdecl st_clear(void){ gore_clear(); }
__declspec(dllexport) void __cdecl st_load(void){ load(); }
__declspec(dllexport) int __cdecl st_tex(void){ return (tex!=0)|(gtex!=0)<<1; }
__declspec(dllexport) void __cdecl st_wound(char* e,const float* d){ float a[3]={.05f,.10f,1.30f},b[3]={-.06f,.10f,1.05f}; int i=wound(e,a,d,.055f,K_Y0),j=wound(e,b,d,.105f,K_Y2); note("wounds: %d and %d corners\n",i,j); behind(a,d,1.f,1); { float p[3]={.25f,.25f,1.25f}; burst(p,d,16,2.f,1.f,3); } }
__declspec(dllexport) void __cdecl st_step(float dt){ now+=33; pieces_step(dt); }
__declspec(dllexport) void __cdecl st_goredraw(void){ gore_draw(); }

__declspec(dllexport) void __cdecl st_spray(char* p){ spray_who(p); }
