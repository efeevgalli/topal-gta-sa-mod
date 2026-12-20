# -*- coding: utf-8 -*-
"""Draws every HUD piece into one 1024x1024 sheet + hudgen.h; units = 1/1080 of the screen height, sheet = 4/3 px per unit"""
import hud; from hud import *; import pickle,struct,importlib.util as iu
from weapfin import sheet
SS=4; hud.U=U=4/3*SS; u=lambda v:int(round(v*U)); hud.u=u
A=Image.new('RGBA',(1024,2048)); cx=cy=2; rowh=0; OUT=[]
def put(name,L,ox,oy):
    """L: supersampled picture; ox,oy: where its top-left sits relative to the anchor, in units"""
    global cx,cy,rowh
    w,h=-(-L.width//SS),-(-L.height//SS); q=Image.new('RGBA',(w*SS,h*SS)); q.paste(L,(0,0)); q=q.resize((w,h),Image.LANCZOS)
    if name.endswith('F') and '_' in name: a=np.array(q); a[...,:3]=255; q=Image.fromarray(a)
    if cx+w+2>1024: cx=2; cy+=rowh+2; rowh=0
    assert cy+h<2046,(name,cy,h); A.paste(q,(cx,cy)); OUT.append((name,cx,cy,w,h,ox,oy)); cx+=w+2; rowh=max(rowh,h)
P=8.
def canvas(w,h): return Image.new('RGBA',(u(w+2*P),u(h+2*P)))
# rings and bars
# portrait: frames (black disc + coloured ring) and the faces that go on top; order is used by TopalHud.c
R=60+6.5+3.2+1; RED=((255,60,60),(255,86,170)); P1=((255,45,60),(40,120,255))
def split(L,l,r):
    n=np.array(L).astype('f4'); yy,xx=np.mgrid[:n.shape[0],:n.shape[1]]; c=n.shape[0]/2-.5; q=np.hypot(xx-c,yy-c)/U; t=np.clip(((xx-c)*.94+(yy-c)*.34)/U/24+.5,0,1)[...,None]; k=(np.clip((q-62.4)*U+.5,0,1)*np.clip((66.5-q)*U+.5,0,1))[...,None]; n[...,:3]=n[...,:3]*(1-k)+(np.array(l)*(1-t)+np.array(r)*t)*k; return Image.fromarray(n.clip(0,255).astype('u1'))
for n,(p,q) in dict(FRNORM=(CY,VI),FRRED=RED,FRPOLA=P1,FRPOLB=P1[::-1],FRDEAD=((150,150,170),(84,84,110)),FRBUST=((60,130,255),(30,60,190))).items():
    L=Image.new('RGBA',(u(2*R),u(2*R))); disc(L,R,R,60,None,p,q); L=split(L,p,q) if 'POL' in n else L; put(n,L,-R,-R)
MN='normal yarim kapali sol sag aci gergin gergin_kapali yenildi yakalandi'.split(); r_=60.6
for k in range(18):
    im=Image.open(f'pv/mimik/{MN[k%10]}.png'); im=hurt(im) if k>=10 else im; L=im.convert('RGBA').resize((u(2*r_),u(2*r_)),Image.LANCZOS); a=np.array(L); yy,xx=np.mgrid[:a.shape[0],:a.shape[1]]; c_=a.shape[0]/2-.5; a[...,3]=(np.clip(r_*U-1-np.hypot(xx-c_,yy-c_),0,1)*255).astype('u1'); put(f'FC{k}',Image.fromarray(a),-r_,-r_)
R=108+6+3.2+1; L=Image.new('RGBA',(u(2*R),u(2*R))); disc(L,R,R,108,None,w=6); a=np.array(L); yy,xx=np.mgrid[:a.shape[0],:a.shape[1]]; a[np.hypot(xx-a.shape[1]/2+.5,yy-a.shape[0]/2+.5)<u(108)]=0; put('RING',Image.fromarray(a),-R,-R)
for n,h,c in(('BARHP',19,VI),('BARLOW',19,(255,86,170)),('BARAR',10,(196,178,240)),('BARBR',6,CY)): L=canvas(294+h*.55,h); bar(L,P,P+294,P,h,0,c,c); put(n,L,-P,-P)
for n,on in(('STARON',1),('STAROFF',0)): L=Image.new('RGBA',(u(40),u(40))); star(L,20,20,12.5,on); put(n,L,-20,-20)
# lettering: fill layer (white, tinted in game) and black edge layer
ref=art.glyphs('0',h=None).getbbox(); art.LOW['-']=(0,13)
def letters(tag,chars,h,edge,font='font1',gap=.07):
    f=art.FT[font]; w0=f.width//16*10; 
    if font=='font2': b0=art.glyphs('H','font2',h=None); 
    res=[]
    for ch in chars:
        k=10; r,c=art.LOW[ch] if font=='font1' else divmod(ord(ch)-32,16); hh=f.width*40/512; wc=f.width//16; g=f.crop((c*wc,int(r*hh),(c+1)*wc,int((r+1)*hh))).resize((wc*k,int(hh*k)),Image.BICUBIC).filter(ImageFilter.GaussianBlur(4.5)).point(lambda v:max(0,min(255,int((v-112)*9)))); bb=g.getbbox()
        if bb is None: print('empty',tag,ch); continue
        res.append((ch,g.crop((bb[0],0,bb[2],g.height)),bb))
    top,bot=(ref[1],ref[3]) if font=='font1' else next((b[1],b[3]) for ch,_,b in res if ch=='H'); s=u(h)/(bot-top); adv=[]
    for ch,g,bb in res:
        if ch=='-' and font=='font1': g=g.resize((int(g.width*1.1),g.height))
        g2=g.resize((max(1,int(g.width*s)),max(1,int(g.height*s))),Image.LANCZOS); m=edge+2; L=Image.new('L',(g2.width+2*u(m),g2.height+2*u(m))); L.paste(g2,(u(m),u(m))); E=art.grow(L,u(edge)).filter(ImageFilter.GaussianBlur(1.5)); i=ord(ch)
        bx=E.getbbox(); bx=(bx[0]//SS*SS,bx[1]//SS*SS,-(-bx[2]//SS)*SS,-(-bx[3]//SS)*SS); oy=-top*s/U-m+bx[1]/U; ox=-m+bx[0]/U
        bl=Image.new('RGBA',E.size,BK+(0,)); bl.putalpha(E); fi=Image.new('RGBA',L.size,(255,255,255,0)); fi.putalpha(L); put(f'{tag}_{i}E',bl.crop(bx),ox,oy); put(f'{tag}_{i}F',fi.crop(bx),ox,oy); adv.append((i,g2.width/U+gap*w0*s/U))
    return adv
NUM='0123456789:$.-'; SETS=[('M',letters('M',NUM,27,3.2)),('K',letters('K',NUM,20,3.2)),('C',letters('C',NUM,32,3.2)),('R',letters('R',NUM,19,3.2))]
ZCH=''.join(chr(c) for c in list(range(65,91))+list(range(97,123))+list(range(48,58)))+"'-.&!"
SETS.append(('Z',letters('Z',ZCH,40,3.0,'font2',.05)))
W_,info=sheet(); W_.save('out/weap.png')
import importlib.util as iu; sp=iu.spec_from_file_location('pack','../ui/pack.py'); PK_=iu.module_from_spec(sp); sp.loader.exec_module(PK_)
def rgb0(i):                                    # no dark halo: empty pixels take the edge colour
    a=np.array(i); e=a[...,3]==0; a[e,:3]=BK; return Image.fromarray(a)
fa=np.array(A); 
for n,x,y,w,h,_,_ in OUT:
    if n.endswith('F') and '_' in n: fa[y-1:y+h+1,x-1:x+w+1,:3]=255
    else: s=fa[y-1:y+h+1,x-1:x+w+1]; s[s[...,3]==0,:3]=BK
A=Image.fromarray(fa); A.save('out/atlas.png'); body=PK_.native('thud',A,'A888')+PK_.native('tweap',rgb0(W_),'A888'); open('out/topalhud.dat','wb').write(PK_.ck(0x16,PK_.ck(1,struct.pack('<HH',2,2))+body+PK_.ck(3,b'')))
bl={k:Image.frombytes('RGBA',*v) for k,v in pickle.load(open('out/blips.pkl','rb')).items()}; import os; os.makedirs('out/models',exist_ok=True)
PK_.H='.'; PK_.build('hud.txd',{k:(v,'A888') for k,v in bl.items()},'hud.txd')
id_={n:i for i,(n,*_) in enumerate(OUT)}
with open('asi/hudgen.h','w') as f:
    f.write('typedef struct{short x,y,w,h;float ox,oy;}SP;\nstatic const SP sp[]={\n'+''.join(f'{{{x},{y},{w},{h},{ox:.4f}f,{oy:.4f}f}},/*{n}*/\n' for n,x,y,w,h,ox,oy in OUT)+'};\n'+''.join(f'#define S_{n} {i}\n' for n,i in id_.items() if '_' not in n))
    f.write('typedef struct{short e,f;float adv;}GL;\nstatic const GL gl[5][128]={\n'+',\n'.join('{'+','.join(f"[{i}]={{{id_[f'{t}_{i}E']},{id_[f'{t}_{i}F']},{a:.3f}f}}" for i,a in L)+'}' for t,L in SETS)+'};\n')
    f.write('typedef struct{short cell,w;}WP;\nstatic const WP wpn[47]={'+','.join(f'[{i}]={{{c+1},{w}}}' for i,(c,w) in info.items())+'};\n')
print(len(OUT),'sprites, sheet used to',cy+rowh)
