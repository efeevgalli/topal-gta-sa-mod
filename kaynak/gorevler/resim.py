"""pictures of the changed screens in 16:9 and 4:3, drawn by the game's own code: points board, phone page and settings, end screen, summary, event card, top-up"""
import struct,subprocess,re; from PIL import Image; from concurrent.futures import ThreadPoolExecutor
b=open('topalgor.dat','rb').read(); o=24+struct.unpack_from('<I',b,16)[0]; T={}
while o+12<=len(b):
    t,s,v=struct.unpack_from('<III',b,o)
    if t!=0x15: break
    q=o+24; nm=b[q+8:q+40].split(b'\0')[0].decode(); w,h=struct.unpack_from('<HH',b,q+80); sz=struct.unpack_from('<I',b,q+88)[0]; T[nm]=(w,h,b[q+92:q+92+sz]); print(nm,w,h,sz); o+=12+s
def rgba(n): w,h,d=T[n]; r,g,bb,a=Image.frombytes('RGBA',(w,h),d).split(); return Image.merge('RGBA',(bb,g,r,a)).tobytes()
names=list(T); open('gor.raw','wb').write(rgba(next(n for n in names if T[n][:2]==(1024,512)))) if any(T[n][:2]==(1024,512) for n in names) else print('no 1024x512')
big=[n for n in names if T[n][:2]==(1024,1024)]; print(big); open('tel.raw','wb').write(rgba(big[0]))
im=Image.open('D:/GTASA_Yedek/Topal_hud_kaynak/shots/nohud.png').convert('RGB').resize((1600,900),Image.LANCZOS); open('bgw.raw','wb').write(im.tobytes()); open('bg4.raw','wb').write(im.crop((200,0,1400,900)).tobytes())
s=open('test.c',encoding='utf8').read()
for a,c in(('static void quad(float x0','static void ras(float x0,float y0,float x1,float y1,float u0,float v0,float u1,float v1,unsigned a,unsigned b);\nstatic void quad(float x0'),('{ quads++; if(!(x1>=x0-1','{ quads++; ras(x0,y0,x1,y1,u0,v0,u1,v1,a,b); if(!(x1>=x0-1'),('static void usetex(int k){ (void)k; }','static int tex_; static void usetex(int k){ tex_=k; }')): assert s.count(a)==1; s=s.replace(a,c)
sn=open('snap.inc',encoding='utf8').read(); sn=sn[:sn.index('static void snap(void){')]
s=s[:s.index('#define OK_(c')]+sn+r'''int main(int c,char** v){ int s=atoi(v[1]),k,m; FILE* f; (void)c; atl_[0]=load_("gor.raw",1024*512*4); atl_[1]=load_("tel.raw",1024*1024*4); scr=malloc(1600*900*3); bg_[0]=load_("bgw.raw",1600*900*3); bg_[1]=load_("bg4.raw",1200*900*3); say_on=1; ne=1; hard_reset(); memset(&g,0,sizeof g); g.now=500000; g.dt=.033f; g.alive=g.playing=1; g.mission=-1; g.hour=14; R.near_=-1; g.hp=g.maxhp=100; g.x=2000; g.y=-1500; put_(735,B_ILK|B_IPUCU|B_HIKAYE);
    for(m=0;m<52;m++) if(mis[m].var&&saylar_[mis[m].var/4]<mis[m].rank&&mis[m].bol<2) saylar_[mis[m].var/4]=mis[m].rank; saylar_[2180/4]=4; saylar_[2184/4]=2;
    if(s==0){ U.on=1; R.st=3; R.ui=UI_PANO; } if(s==1){ P.on=1; P.a0=g.now-2000; P.app=A_IS; P.sel=2; } if(s==2){ P.on=1; P.a0=g.now-2000; P.app=A_AYA; P.sel=2; } if(s==3){ P.on=1; P.a0=g.now-2000; P.sel=2; }
    if(s==4){ U.sum=1; U.sum0=0; U.spts=30; for(k=0;k<70;k++){ son_frame("MISSION PASSED!~n~~w~$2000~n~~w~RESPECT +","MISSION PASSED!","~r~MISSION FAILED!","MISSION PASSED!~n~~w~RESPECT +"); g.now+=33; son_run(); } }
    if(s==5){ opt_son=0; U.on=1; U.sum=1; U.sum0=g.now-3000; U.spts=30; } if(s==6){ start(ol+2); nq=0; U.on=1; U.c0=g.now-2500; U.cp=1; U.cm=3; U.sw=ol[2].who; U.st=ol[2].msg; U.s0=g.now-1500; U.s1=g.now+3000; }
    if(s==7){ U.on=1; U.sw="PUAN"; U.st="Bitirdi\xf0in ana g\xf6revler i\xe7in +735 puan."; U.s0=g.now-1500; U.s1=g.now+3000; } if(s==8){ start(ol+2); nq=0; U.on=1; U.card=2; U.cp=U.cm; U.c0=g.now-900; U.cres=ol[2].win; U.sw=""; U.st=ol[2].win; U.s0=g.now-900; U.s1=g.now+3000; }
    on_=1; for(k=0;k<2;k++){ char n[64]; SW_=k?1200:1600; SH_=900; memcpy(scr,bg_[k],SW_*900*3); draw_all(); sprintf(n,"rs/%d_%d.raw",s,k); f=fopen(n,"wb"); fwrite(scr,1,SW_*900*3,f); fclose(f); } printf("scene %d, problems %d\n",s,bad); return 0; }
'''
open('resim.c','w',encoding='utf8',newline='\n').write(s); r=subprocess.run(['bash','tb.sh','resim'],capture_output=True,text=True,errors='replace'); print(r.stdout[-1500:])
with ThreadPoolExecutor(6) as ex: L=list(ex.map(lambda i:subprocess.run(['./resim.exe',str(i)],capture_output=True,text=True).stdout,range(9))); print(''.join(L))
S=Image.new('RGB',(3*800,3*450)); F=Image.new('RGB',(3*600,3*450))
for i in range(9):
    for k,(Z,w) in enumerate(((S,1600),(F,1200))): im=Image.frombytes('RGB',(w,900),open(f'rs/{i}_{k}.raw','rb').read()); im.save(f'rs/{i}_{k}.png'); Z.paste(im.resize((w//2,450),Image.LANCZOS),(i%3*w//2,i//3*450))
S.save('rs/genis.png'); F.save('rs/dar.png')
