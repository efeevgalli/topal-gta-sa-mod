"""tisr sheet 1024x1024 with mip levels: icons, tail, digits, names, soft strip -> topalisr.dat + isgen.h"""
import struct; from PIL import Image,ImageDraw,ImageFont; import ciz as Z
K=2; A=Image.new('RGBA',(1024,512),(255,255,255,0)); R=[]; x=y=8; rowh=0
SH_=[]                                                       # shelves: [y, height, next x]
def put(name,im,adv=0):
    global y
    best=[q for q in SH_ if im.height<=q[1] and q[2]+im.width+8<=1024]
    if best: q=min(best,key=lambda q:q[1])
    else: q=[y,im.height,8]; SH_.append(q); y+=im.height+7
    A.paste(im,(q[2],q[0])); R.append((name,q[2],q[0],im.width,im.height,adv)); q[2]+=im.width+12; assert q[0]+im.height<=508,name
F=lambda h,v='Bold':(lambda f:(f.set_variation_by_name(v),f)[1])(ImageFont.truetype('C:/Windows/Fonts/bahnschrift.ttf',h))
for n in ('git','dusman','darac','dost','arac','esya','ek','ekd','basla','nokta'): put(n,Z.I[n].resize((128,128),Image.LANCZOS))
t=Z.rnd(Z.poly([(34,34),(94,34),(64,78)]),4); r=Z.grow(t,7); im=Image.new('RGB',(Z.C,Z.C),Z.DARK); Z.fill(im,t,Z.WHITE); im=im.convert('RGBA'); im.putalpha(r); put('kuyruk',im.resize((128,128),Image.LANCZOS).crop((22,22,106,92)))
v=Z.sub(Z.rnd(Z.poly([(20,40),(64,84),(108,40),(108,62),(64,106),(20,62)]),2)); r=Z.grow(v,7); im=Image.new('RGB',(Z.C,Z.C),Z.DARK); Z.fill(im,v,Z.WHITE); im=im.convert('RGBA'); im.putalpha(r); c=im.resize((128,128),Image.LANCZOS).crop((8,28,120,120)); put('kapi',c); put('asagi',c.resize((56,46),Image.LANCZOS)); put('yukari',c.transpose(Image.FLIP_TOP_BOTTOM).resize((56,46),Image.LANCZOS))
def word(s,h,fillc=(255,255,255),st=5):
    f=F(h*4); w=f.getlength(s); im=Image.new('RGBA',(int(w)+st*8+8,h*4+st*8+h),(20,10,36,0)); d=ImageDraw.Draw(im); d.text((st*4+4,st*4+h//4),s,font=f,fill=fillc+(255,),stroke_width=st*4,stroke_fill=(20,10,36,255)); d.text((st*4+4,st*4+h//4),s,font=f,fill=fillc+(255,)); return im.resize((im.width//4,im.height//4),Image.LANCZOS),w/4
for c in '0123456789m,k': g,w=word(c,48); put('g_'+{'m':'m',',':'v','k':'k'}.get(c,c),g,w)
NM=['Gidilecek yer','Düşman','Düşman aracı','Dost','Görev aracı','Görev eşyası','İsteğe bağlı ek görev','İsteğe bağlı ek görev','Görev başlangıcı','İşaretli yer','Hedef']
for i,s in enumerate(NM):
    if i==7: R.append(R[-1]); continue
    f=F(28*4,'SemiBold'); w=int(f.getlength(s)/4)+54+18; im=Image.new('RGBA',(w*4,44*4),(24,14,44,0)); d=ImageDraw.Draw(im); d.rounded_rectangle([2,2,w*4-3,44*4-3],16*4,fill=(24,14,44,216),outline=(120,86,190,235),width=7); d.text((54*4,21.5*4),s,font=f,fill=(255,255,255,255),anchor='lm'); put('ad%d'%i,im.resize((w,44),Image.LANCZOS))
S=Image.new('RGBA',(16,64),(255,255,255,0)); 
for j in range(64):
    for i in range(16): S.putpixel((i,j),(255,255,255,int(255*min(1,max(0,min(j-4,59-j)/9)))))
put('serit',S); put('dolu',Image.new('RGBA',(48,48),(255,255,255,255)))
# colour under transparent texels: spread the outline colour so mip levels get no pale fringe
import numpy as np; a=np.asarray(A).astype('float32').copy(); al=a[...,3:]/255
def mip(p): h,w=p.shape[:2]; q=p.reshape(h//2,2,w//2,2,4); al=q[...,3:4]/255; s=al.sum((1,3)); c=(q[...,:3]*al).sum((1,3))/np.maximum(s,1e-4); c=np.where(s>1e-4,c,q[...,:3].mean((1,3))); return np.concatenate([c,s/4*255],2)
L=[a]
while len(L)<6: L.append(mip(L[-1]))
px=b''.join(struct.pack('<I',p.shape[0]*p.shape[1]*4)+(np.clip(p+.5,0,255).astype('uint8')[...,[2,1,0,3]]).tobytes() for p in L)
ck=lambda t,b:struct.pack('<III',t,len(b),0x1803FFFF)+b
nat=ck(0x15,ck(1,struct.pack('<II',9,0x3306)+b'tisr'.ljust(32,b'\0')+b''.ljust(32,b'\0')+struct.pack('<IIHHBBBB',0x8500,21,1024,512,32,len(L),4,1)+px)+ck(3,b''))
open('topalisr.dat','wb').write(ck(0x16,ck(1,struct.pack('<HH',1,2))+nat+ck(3,b''))); A.save('sayfa.png'); open('tisr.raw','wb').write(np.asarray(A).tobytes())
names=[]; o='/* made by atlas.py */\ntypedef struct{short x,y,w,h;float adv;}PIC; static const PIC pc[]={'
for i,(n,x_,y_,w,h,adv) in enumerate(R): o+='{%d,%d,%d,%d,%.1ff},'%(x_,y_,w,h,adv); names.append('ad7' if n=='ad6' and 'ad6' in names else n)
open('isgen.h','w').write(o[:-1]+'};\nenum{'+','.join('P_'+n.upper() for n in names)+'};\n'); print(len(R),'pictures, used height',y)
