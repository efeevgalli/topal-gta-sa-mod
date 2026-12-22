# -*- coding: utf-8 -*-
"""letters and marks of the hit-feel add-on: one 1024x512 sheet + silfont.h. Units = 1/1080 of the screen height, 4/3 px each"""
import sys,struct,json,numpy as np,importlib.util as iu; from PIL import Image,ImageDraw,ImageFont,ImageFilter
K=4/3; SS=4; W=1024; HT=512; A=Image.new('RGBA',(W,HT),(255,255,255,0)); cx=cy=3; rh=0
def put(im):
    global cx,cy,rh
    if cx+im.width+3>W: cx=3; cy+=rh+3; rh=0
    assert cy+im.height<HT-2; A.paste(im,(cx,cy)); r=(cx,cy,im.width,im.height); cx+=im.width+3; rh=max(rh,im.height); return r
down=lambda im:im.resize((im.width//SS,im.height//SS),Image.LANCZOS)
def white(a): q=np.array(a); q[q[...,3]==0,:3]=255; return Image.fromarray(q)
CH=[chr(c) for c in range(33,127)]+list('ğĞıİşŞçÇöÖüÜâ'); code=lambda c:c.encode('cp1254')[0]; GL={}; SETS=[('B',40,'Bold SemiCondensed'),('S',20,'SemiBold SemiCondensed')]
for tag,h,var in SETS:
    f=ImageFont.truetype('C:/Windows/Fonts/bahnschrift.ttf',int(round(h*K*SS))); f.set_variation_by_name(var); asc=f.getbbox('H')[3]; T={32:(None,0,0,f.getlength(' ')/K/SS)}
    for c in CH:
        if tag=='B' and c.islower(): continue
        b=f.getbbox(c); pad=SS; w=(b[2]-b[0]+2*pad+SS-1)//SS*SS; hh=(b[3]-b[1]+2*pad+SS-1)//SS*SS; L=Image.new('L',(w,hh)); ImageDraw.Draw(L).text((pad-b[0],pad-b[1]),c,font=f,fill=255); L=down(L); im=Image.new('RGBA',L.size,(255,255,255,0)); im.putalpha(L)
        T[code(c)]=(put(im),(b[0]-pad)/SS/K,(b[1]-pad-asc)/SS/K,f.getlength(c)/SS/K)
    GL[tag]=T
IC={}
def shape(n,w,h,fn,blur=0,shadow=0):
    im=Image.new('L',(int(w*K)*SS,int(h*K)*SS)); fn(ImageDraw.Draw(im),lambda *v:[x*K*SS for x in v]); 
    if blur: im=im.filter(ImageFilter.GaussianBlur(blur*K*SS))
    a=np.zeros((im.height,im.width,4),'u1'); a[...,:3]=255; a[...,3]=np.array(im)
    if shadow:
        s=np.array(im.filter(ImageFilter.GaussianBlur(shadow*K*SS))).astype('f4')/255; s=np.clip(s*1.7,0,1)*.75; m=np.array(im).astype('f4')/255; al=m+s*(1-m); a[...,:3]=(np.where(al>0,m/np.maximum(al,1e-4),1)[...,None]*255).astype('u1'); a[...,3]=(al*255).astype('u1')
    IC[n]=put(white(down(Image.fromarray(a))))
shape('DOLU',8,8,lambda d,U:d.rectangle((0,0,999,999),fill=255))
shape('CIZ',12,34,lambda d,U:d.polygon(U(6,3,8.2,8,7.4,31,4.6,31,3.8,8),fill=255),shadow=1.2)                 # one arm of the hit mark, thin end inwards is at the bottom
shape('KALIN',16,40,lambda d,U:d.polygon(U(8,3,12.4,11,10.2,37,5.8,37,3.6,11),fill=255),shadow=1.4)            # stronger one: kill
shape('HALKA',84,84,lambda d,U:d.ellipse(U(5,5,79,79),outline=255,width=int(U(3.4)[0])),blur=.35)
def arc(d,U):                                      # which side the shot came from: a crescent
    R=250; c=(105,R+10); p=[]; n=40
    for i in range(n+1): a=np.radians(-90+(i/n-.5)*42); p.append((c[0]+R*np.cos(a),c[1]+R*np.sin(a)))
    for i in range(n,-1,-1): t=abs(i/n-.5)*2; a=np.radians(-90+(i/n-.5)*42); r=R-12*(1-t**2); p.append((c[0]+r*np.cos(a),c[1]+r*np.sin(a)))
    d.polygon([v*K*SS for q in p for v in q],fill=255)
    d.polygon(U(105,0.5,114,13,96,13),fill=255)
shape('YAY',210,56,arc,shadow=1.6)
shape('PANEL',28,28,lambda d,U:d.rounded_rectangle(U(0,0,40,27.4),U(9)[0],fill=255))                            # rounded on the left, open on the right
def skull(d,U):
    d.ellipse(U(4,2,40,34),fill=255); d.rounded_rectangle(U(12,24,32,42),U(4)[0],fill=255); d.ellipse(U(10,14,20,25),fill=0); d.ellipse(U(24,14,34,25),fill=0); d.polygon(U(22,25,25,31,19,31),fill=0)
    for x in (17,22,27): d.line(U(x,35,x,42),fill=0,width=int(U(1.6)[0]))
shape('KAFA',44,44,skull,shadow=1.5)
# ---- crosshair parts
shape('NOKTA',9,9,lambda d,U:d.ellipse(U(2.2,2.2,6.8,6.8),fill=255),shadow=.8)
shape('TIK',9,19,lambda d,U:d.rounded_rectangle(U(2.7,2.7,6.3,16.3),U(1.8)[0],fill=255),shadow=.9)               # short arm
shape('UZUN',9,27,lambda d,U:d.polygon(U(4.5,2.5,6.1,4.5,5.7,24.5,3.3,24.5,2.9,4.5),fill=255),shadow=.9)            # long arm, wide end outwards = top
shape('SERIT',24,11,lambda d,U:d.rectangle(U(-9,3.8,99,7.2),fill=255),shadow=.9)                                    # cross-section of a curved line
def corner(d,U): d.line(U(4,20,4,4,20,4),fill=255,width=int(U(3.6)[0]),joint='curve'); d.ellipse(U(2.2,18.2,5.8,21.8),fill=255); d.ellipse(U(18.2,2.2,21.8,5.8),fill=255)
shape('KOSE',24,24,corner,shadow=1.)
def chev(d,U): d.line(U(4,9.5,12,4,20,9.5),fill=255,width=int(U(3.2)[0]),joint='curve')
shape('OK',24,14,chev,shadow=.9)
A.save('sil.png'); sys.path.insert(0,'CALISMA/ui')
sp=iu.spec_from_file_location('pack','CALISMA/ui/pack.py'); PK=iu.module_from_spec(sp); sp.loader.exec_module(PK)
sys.path.insert(0,'..'); from ihrac import native as nat; KAN=nat('tkan',Image.open('../rn/tkan.png'),b'DXT5',True); open('topalsil.dat','wb').write(PK.ck(0x16,PK.ck(1,struct.pack('<HH',2,2))+PK.native('tsil',A,'A888')+KAN+PK.ck(3,b''))); open('sil.raw','wb').write(A.tobytes())
with open('silfont.h','w') as f:
    f.write('/* made by atlas.py */\ntypedef struct{short x,y,w,h;float ox,oy,adv;}GLY;\nstatic const GLY gly[2][256]={\n'); f.write(',\n'.join('{'+','.join('[%d]={%d,%d,%d,%d,%.3ff,%.3ff,%.3ff}'%((c,)+(v[0] or (0,0,0,0))+v[1:]) for c,v in sorted(GL[t].items()))+'}' for t,_,_ in SETS)+'};\n')
    f.write('typedef struct{short x,y,w,h;}ICO;\nenum{'+','.join('I_'+n for n in IC)+'};\nstatic const ICO ico[]={'+','.join('{%d,%d,%d,%d}'%v for v in IC.values())+'};\n')
print('used height',cy+rh)
