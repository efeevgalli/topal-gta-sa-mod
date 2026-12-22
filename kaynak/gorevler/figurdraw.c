/* the notice at the top and the page of the shelf; included by draw.c */
static void disc(float x,float y,float r,unsigned c){ ICO s=ico[I_HAP]; quad((x-r)*S_,(y-r)*S_,(x+r)*S_,(y+r)*S_,s.x*TU,s.y*TV,(s.x+s.w)*TU,(s.y+s.h)*TV,c,c); }
static void draw_toast(void){
    const TOAST* q=TQ; float e,a=1,L,w=460,h,x,y=52,cx=960+OX_/S_/2; int i; char t[24]; if(!ntq||!tq0||g.now<tq0) return; e=(g.now-tq0)*.001f; L=toastlen(q)*.001f; if(e>L-.35f) a=(L-e)/.35f; if(a<=0) return;
    if(U.on&&cm>=0&&(U.bn&&U.bf>=0||U.rn)) y=118; if(cm<0&&R.st==3) y=104; y-=(1-ease(e/.32f))*150;
    if(q->k==TK_KAYIT){ w=twid(FA,q->t)+twid(FS,q->s)+96; x=cx-w/2; panel(x,y,w,48,a); ic(q->v?I_TAMAM:I_OLMADI,x+13,y+7,1,al(WHIT,a),al(WHIT,a)); text(FA,q->t,x+58,y+34,WHIT,a,0,0); text(FS,q->s,x+w-20,y+33,GREY,a,0,1); return; }
    h=q->k==TK_FIG?146:118; if(twid(FS,q->s)+48>w) w=twid(FS,q->s)+48; if(twid(FB,q->t)+48>w) w=twid(FB,q->t)+48; x=cx-w/2; panel(x,y,w,h,a); { float k=twid(FS,q->h)+30; rbox(I_HAP,10.7f,x+20,y+16,k,27,al(q->c1,a),al(q->c2,a)); text(FS,q->h,x+20+k/2,y+36,0xFF160A24u,a,0,.5f); }
    if(q->k==TK_FIG){ sprintf(t,"%d / %d",q->v,NFIG); text(FB,t,x+w-22,y+42,GOLD,a,0,1); } else if(q->k==TK_ODUL) ic(I_YILDIZ,x+w-54,y+11,1,al(WHIT,a),al(WHIT,a));
    text(FB,q->t,x+22,y+78,WHIT,a,0,0); text(FS,q->s,x+22,y+104,GREY,a,0,0);
    if(q->k==TK_FIG)for(i=0;i<10;i++) disc(x+30+i*24.f,y+126,i<q->m?8.f:5.f,al(i<q->m?q->c1:0x60FFFFFFu,a)); }
static void draw_raf(void){                                                 /* five kinds under the picture of the shelf */
    float w=SW_/S_-60<1180?SW_/S_-60:1180,h=196,x=960+OX_/S_/2-w/2,y=1080-h-34,c=(w-40)/5; int i,k,all=fcount(-1); char t[48]; panel(x,y,w,h,1); text(FB,"Gizli fig\xfcrler",x+24,y+44,WHIT,1,0,0); sprintf(t,"%d / %d",all,NFIG); text(FB,t,x+w-24,y+44,GOLD,1,0,1); box(x+24,y+60,w-48,2,CYAN,VIOL);
    for(i=0;i<5;i++){ float q=x+24+i*c; int n=fcount(i); disc(q+8,y+88,8,SERC[i]); text(FS,SERN[i],q+24,y+95,WHIT,1,0,0); text(FS,SERY[i],q,y+122,GREY,1,0,0); sprintf(t,"%d / 10",n); text(FS,t,q+c-22,y+122,n==10?0xFF6FE58Eu:GREY,1,0,1); for(k=0;k<10;k++) disc(q+6+k*(c-34)/9,y+142,k<n?6.f:4.f,k<n?SERC[i]:0x50FFFFFFu); }
    text(FS,all==NFIG?"Koleksiyon tamam. Alt\xfdn Sultan telefonda, Sultan sayfas\xfdnda.":all?"Hepsini bulunca Alt\xfdn Sultan a\xe7\xfdl\xfdr. Tak\xfdl\xfdrsan telefondan Necati'den ipucu iste.":"Raf bo\xfe. Haritada parlayan k\xfc\xe7\xfck fig\xfcrleri ara.",x+24,y+178,all==NFIG?0xFF6FE58Eu:GREY,1,0,0); { float v=hintw("Q","kapat"); hint(x+w-v,y+158,"Q","kapat",1); } }
