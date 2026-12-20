# -*- coding: utf-8 -*-
"""46 weapon icons on one 2048x1024 sheet (256x128 cells, right aligned)"""
from hud import *; from wink import ss,rd,el,INK; import wink
T={0:'fist',1:'brassknuckle',2:'golfclub',3:'nitestick',4:'knifecur',5:'bat',6:'shovel',7:'poolcue',8:'katana',9:'chnsaw',10:'gun_dildo1',11:'gun_dildo2',12:'gun_vibe1',13:'gun_vibe2',14:'flowera',15:'gun_cane',16:'grenade',17:'teargas',18:'molotov',22:'colt45',23:'silenced',24:'desert_eagle',25:'chromegun',26:'sawnoff',27:'shotgspa',28:'micro_uzi',29:'mp5lng',30:'ak47',31:'m4',32:'tec9',33:'cuntgun',34:'sniper',35:'rocketla',36:'heatseek',37:'flame',38:'minigun',39:'satchel',40:'bomb',41:'spraycan',42:'fire_ex',43:'camera',44:'nvgoggles',45:'irgoggles',46:'gun_para'}
def fromicon(n):
    b=C.gta3([n+'.txd'])[n+'.txd'] if n!='fist' else open(art.G+'/models/hud.txd','rb').read(); i=next(decode(b,t) for t in textures(b) if t['name'].lower().endswith('icon' if n!='fist' else 'fist') and t['name']!='skipicon').convert('RGBA'); i=i.resize((512,512),Image.BICUBIC).filter(ImageFilter.GaussianBlur(5)); a=np.array(i); w=((a[...,:3].mean(2)>118)&(a[...,3]>120)).astype('u1'); k,l,s,_=cv2.connectedComponentsWithStats(w); w=np.isin(l,[j for j in range(1,k) if s[j,4]>250]).astype('u1')
    ctr,h=cv2.findContours(w,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE); body=cv2.dilate(w,el(9)); body=cv2.morphologyEx(body,cv2.MORPH_CLOSE,el(12)); y=np.linspace(0,1,512)[:,None]; c=np.array((255,255,255.))*(1-y[...,None])+np.array((176,154,228.))*y[...,None]; c=np.broadcast_to(c,(512,512,3)); m=cv2.GaussianBlur(w.astype('f4'),(0,0),1.6)[...,None]; o=c*m+INK*(1-m); o=Image.fromarray(np.dstack([o,cv2.GaussianBlur(body.astype('f4'),(0,0),1.6)*255]).clip(0,255).astype('u1')); return o.crop(o.getbbox())
def fistpic():
    n='w_fist1'; alb,lit,nor,dep=[rd(n,p) for p in('alb','lit','nor','dep')]; m=(alb[...,3]>.5).astype('f4'); f=lambda a:cv2.copyMakeBorder(a,90,90,90,90,cv2.BORDER_CONSTANT); lit,nor,dep,m=map(f,(lit,nor,dep,m)); B=lambda a,k:cv2.GaussianBlur(a*m,(0,0),k)/np.maximum(cv2.GaussianBlur(m,(0,0),k),1e-3); L=B(lit[...,0],14); c=np.array((84,52,140),'f4')*np.ones(m.shape+(1,),'f4')
    for a,b in((.22,(168,146,222)),(.45,(226,216,250)),(.68,(255,255,255))): t=ss(L,a-.02,a+.02)[...,None]; c=c*(1-t)+np.array(b,'f4')*t
    N=nor[...,:3]*2-1; N=np.dstack([B(N[...,i],5) for i in range(3)]); N/=np.linalg.norm(N,axis=2,keepdims=True)+1e-6; s=lambda a,x:np.roll(a,14,x); nd=1-np.minimum((N*s(N,0)).sum(2),(N*s(N,1)).sum(2)); D=dep[...,0]; q=lambda x:abs(D-np.roll(D,3,x)); rel=np.maximum(q(0),q(1))/np.maximum(D,.02); e=((nd>.42)|(rel>.006))&(cv2.erode(m,el(25))>0); e=cv2.morphologyEx(e.astype('u1'),cv2.MORPH_OPEN,el(3)); ln=cv2.GaussianBlur(cv2.dilate(e.astype('f4'),el(7)),(0,0),3)[...,None]*.9; c=c*(1-ln)+INK*ln
    big=cv2.GaussianBlur(cv2.dilate(m,el(34)),(0,0),3); mm=cv2.GaussianBlur(m,(0,0),1.5)[...,None]; c=c*mm+INK*(1-mm); o=Image.fromarray(np.dstack([c,big*255]).clip(0,255).astype('u1')); return o.crop(o.getbbox())
ROT={'bat':-20,'golfclub':-20,'shovel':-20,'poolcue':-20,'katana':-20,'gun_cane':-20,'nitestick':-14,'nvgoggles':90,'irgoggles':90}
def sheet():
    S=Image.new('RGBA',(2048,1024)); info={}
    for k,(i,n) in enumerate(T.items()):
        im=fromicon(n) if n in('fist','brassknuckle','flowera','bomb') else Image.open(f'pv/w_{n}.png')
        if n in ROT: im=im.rotate(ROT[n],Image.BICUBIC,expand=True); im=im.crop(im.getbbox())
        q=min(252/im.width,116/im.height)
        if n in('knifecur','gun_dildo2','gun_vibe2','gun_vibe1','gun_dildo1'): q*=.78
        s=(max(1,int(im.width*q)),max(1,int(im.height*q))); im=im.resize(s,Image.LANCZOS); x,y=k%8*256,k//8*128; S.paste(im,(x+254-s[0],y+(128-s[1])//2)); info[i]=(k,s[0])
    return S,info
if __name__=='__main__':
    S,info=sheet(); S.save('out/weap.png'); b=Image.new('RGB',S.size,(95,100,95)); b.paste(S,(0,0),S); b.crop((0,0,2048,768)).save('sheet3.png'); print(info)
