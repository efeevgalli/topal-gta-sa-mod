/* quick save (a key) and automatic save after a passed mission. Only the empty places 5-8 or places that were written here before are used:
   a save made by the player in the menu is never touched. Written in UTF-8, trc.py makes kayit.c. No game addresses in here */
static int w_slot(int slot);                                                /* 0 empty, 1 a quick save, 2 an automatic save, 3 somebody else's or unreadable; slot 0-7 */
static int w_save(int slot,int kind,int car);                              /* 1 written; car: must not get into the file */
static int w_calm(void);                                                    /* stands on the ground, nothing in the hand, no menu */
static int son_on(void); static int opt_kayit=1,opt_oto=1;
static struct{int want,told,was; unsigned until,aut,fade,busy_;}SV;
enum{SK_OK,SK_GOREV,SK_ARAC,SK_POLIS,SK_IC,SK_AN,SK_YER,SK_YAZ,SK_KAPALI};
static const char* save_why(int k){ static const char* const W[9]={"","G\xf6rev s\xfdras\xfdnda kay\xfdt olmaz.","\xd6nce ara\xe7tan in.","\xd6nce polisi atlat.","\xdd\xe7""erideyken olmaz, d\xfd\xfe""ar\xfd \xe7\xfdk.","Ayaklar\xfdn yere bas\xfdnca yine dene.","5-8 aras\xfdnda bo\xfe kay\xfdt yeri yok.","Dosya yaz\xfdlamad\xfd.","H\xfdzl\xfd kay\xfdt kapal\xfd."}; return W[k]; }
static int save_slot(int kind){ int i,e=-1; for(i=7;i>=4;i--){ int k=w_slot(i); if(k==kind) return i; if(!k&&e<0) e=i; } return e; }
static int save_can(void){ if(busy()||T.b||R.st) return SK_GOREV; if(g.area) return SK_IC; if(g.kind||g.jet) return SK_ARAC; if(g.wanted) return SK_POLIS; if(!g.alive||g.scene||D.st&&D.st!=DD_GELDI) return SK_AN; return 0; }
static int save_ask(int want){ int k; if(!opt_kayit) return SK_KAPALI; k=save_can(); if(k||!want) return k; SV.want=1; SV.until=g.now+4500; return 0; }
static void save_tell(int kind,int k,int slot){ char t[96]; if(k) strcpy(t,save_why(k)); else sprintf(t,"%d. kay\xfdt yeri",slot+1); toast(TK_KAYIT,"",k?"Kaydedilmedi":kind==2?"Otomatik kaydedildi":"Kaydedildi",t,!k,0,CYANC,VIOLC); sound(k?1085:1058); }
static int save_now(int kind){
    int i,ok,s=save_slot(kind),v; if(s<0) return -1; for(i=0;i<NKAPI;i++) unblip(&R.blip[i]); if(FI.blip) unblip(&FI.blip); if(D.blip) unblip(&D.blip); if(O.blip) olay_off(40);      /* marks of the map are made again a moment later */
    v=sget(SG); sset(SG,v|32); ok=w_save(s,kind,D.held?D.car:0); sset(SG,v&~32); return ok?s:-2; }
static void save_soon(void){ SV.aut=g.now+7000; }
static void save_forget(void){ memset(&SV,0,sizeof SV); }
static void save_run(void){
    int s; if(sget(SG)&32){ sset(SG,sget(SG)&~32); SV.fade=g.now+500; SV.aut=0; SV.want=0; }         /* this game was just loaded from one of our saves: the game itself leaves the picture dark */
    if(SV.fade&&g.now>SV.fade){ SV.fade=0; op(0x16A,"ii",700,1); } if(!opt_kayit) return;
    if(g.pq&&!P.selfie){ s=save_ask(1); if(s) save_tell(1,s,0); }
    if(SV.want){ if(save_can()||g.now>SV.until){ s=save_can(); SV.want=0; save_tell(1,s?s:SK_AN,0); } else if(w_calm()&&g.playing){ SV.want=0; s=save_now(1); save_tell(1,s==-1?SK_YER:s<0?SK_YAZ:0,s); } return; }
    if(!SV.aut) return; if(!opt_oto||(istat(ST)>>7&1)||cm>=0){ SV.aut=0; return; } if((int)(g.now-SV.aut)<0||save_can()||!g.playing||nq||U.st||U.sum||ntq||son_on()||P.on||O.k||!w_calm()) return;
    SV.aut=0; s=save_now(2); if(s>=0) save_tell(2,0,s); else if(!SV.told){ SV.told=1; save_tell(2,s==-1?SK_YER:SK_YAZ,0); } }
