# -*- coding: utf-8 -*-
"""letters (with Turkish ones) and small pictures of the mission add-on: one 1024x1024 sheet + gorfont.h. Units = 1/1080 of the screen height, 4/3 px each"""
import sys,struct,numpy as np,importlib.util as iu; from PIL import Image,ImageDraw,ImageFont,ImageFilter
K=4/3; SS=4; W=1024; HT=512; CY,VI=(72,214,240),(176,66,232); A=Image.new('RGBA',(W,HT),(255,255,255,0)); cx=cy=3; rh=0; OUT=[]
def put(n,im):
    global cx,cy,rh
    if cx+im.width+3>W: cx=3; cy+=rh+3; rh=0
    assert cy+im.height<HT-2,(n,cy); A.paste(im,(cx,cy)); r=(cx,cy,im.width,im.height); OUT.append((n,)+r); cx+=im.width+3; rh=max(rh,im.height); return r
def down(im): return im.resize((im.width//SS,im.height//SS),Image.LANCZOS)
def white(a):                                        # keep the colour solid under soft edges
    q=np.array(a); e=q[...,3]==0; q[e,:3]=255; return Image.fromarray(q)
CH=[chr(c) for c in range(33,127)]+list('ğĞıİşŞçÇöÖüÜâîû•')
def code(c): return c.encode('cp1254')[0]
GL={}; SETS=[('A',25,'SemiBold SemiCondensed'),('B',32,'Bold SemiCondensed'),('S',19.5,'SemiBold SemiCondensed')]
for tag,h,var in SETS:
    f=ImageFont.truetype('C:/Windows/Fonts/bahnschrift.ttf',int(round(h*K*SS))); f.set_variation_by_name(var); asc=f.getbbox('H')[3]; T={}; T[32]=(None,0,0,f.getlength(' ')/K/SS)
    for c in CH:
        b=f.getbbox(c); pad=SS; w=(b[2]-b[0]+2*pad+SS-1)//SS*SS; hh=(b[3]-b[1]+2*pad+SS-1)//SS*SS; L=Image.new('L',(w,hh)); ImageDraw.Draw(L).text((pad-b[0],pad-b[1]),c,font=f,fill=255); L=down(L)
        im=Image.new('RGBA',L.size,(255,255,255,0)); im.putalpha(L); r=put(f'{tag}{code(c)}',im); T[code(c)]=(r,(b[0]-pad)/SS/K,(b[1]-pad-asc)/SS/K,f.getlength(c)/SS/K)
    GL[tag]=T
S=int(K*SS*100)/100
def cv(w,h): return Image.new('RGBA',(int(w*K)*SS,int(h*K)*SS),(255,255,255,0))
def U(*v): return [x*K*SS for x in v]
IC={}
def icon(n,w,h,fn): im=cv(w,h); fn(ImageDraw.Draw(im)); IC[n]=put('I_'+n,white(down(im)))
WH=(255,255,255,255)
icon('DOLU',8,8,lambda d:d.rectangle((0,0,99,99),fill=WH))
def rnd_(r): return lambda d:d.rounded_rectangle(U(0,0,2*r+6,2*r+6),U(r)[0],fill=WH)
icon('PANEL',34,34,rnd_(14)); icon('HAP',22,22,lambda d:d.ellipse(U(0,0,21.4,21.4),fill=WH))
def clock(d): d.ellipse(U(1.5,1.5,22.5,22.5),outline=WH,width=int(U(2.6)[0])); d.line(U(12,12,12,6),fill=WH,width=int(U(2.4)[0])); d.line(U(12,12,16.5,14.5),fill=WH,width=int(U(2.4)[0]))
icon('SAAT',24,24,clock)
def tick(d): d.ellipse(U(0.5,0.5,33.5,33.5),fill=(70,205,110,255)); d.line(U(9,18,15,24,26,11),fill=WH,width=int(U(4)[0]),joint='curve')
icon('TAMAM',34,34,tick)
def cross(d): d.ellipse(U(0.5,0.5,33.5,33.5),fill=(225,70,80,255)); d.line(U(11,11,23,23),fill=WH,width=int(U(4)[0])); d.line(U(23,11,11,23),fill=WH,width=int(U(4)[0]))
icon('OLMADI',34,34,cross)
def star(d):
    p=[]; 
    for k in range(10): a=-np.pi/2+k*np.pi/5; r=16.5 if k%2==0 else 7.2; p+=U(17+r*np.cos(a),18+r*np.sin(a))
    d.polygon(p,fill=(255,205,70,255))
icon('YILDIZ',34,34,star)
def arrow(k):
    def f(d):
        P=[(12,3),(22,14),(15.5,14),(15.5,22),(8.5,22),(8.5,14),(2,14)]; q=[]
        for x,y in P:
            for _ in range(k): x,y=24-y,x
            q+=U(x,y)
        d.polygon(q,fill=WH)
    return f
for k,n in enumerate(('YUKARI','SAG','ASAGI','SOL')): icon(n,24,24,arrow(k))
A.save('gor.png')
spec=iu.spec_from_file_location('pack','CALISMA/ui/pack.py'); PK=iu.module_from_spec(spec); sys.path.insert(0,'../ui'); spec.loader.exec_module(PK)
open('topalgor.dat','wb').write(PK.ck(0x16,PK.ck(1,struct.pack('<HH',3,2))+PK.native('tgor',A,'A888')+PK.native('ttel',Image.open('tel/tel.png').convert('RGBA'),'A888')+PK.native('tson',Image.open('../son/son.png').convert('RGBA'),'A888')+PK.ck(3,b''))); A.tobytes; open('gor.raw','wb').write(A.tobytes())
with open('gorfont.h','w') as f:
    f.write('/* made by atlas.py */\ntypedef struct{short x,y,w,h;float ox,oy,adv;}GLY;\nstatic const GLY gly[3][256]={\n')
    f.write(',\n'.join('{'+','.join('[%d]={%d,%d,%d,%d,%.3ff,%.3ff,%.3ff}'%((c,)+(v[0] or (0,0,0,0))+v[1:]) for c,v in sorted(GL[t].items()))+'}' for t,_,_ in SETS)+'};\n')
    f.write('typedef struct{short x,y,w,h;}ICO;\nenum{'+','.join('I_'+n for n in IC)+'};\nstatic const ICO ico[]={'+','.join('{%d,%d,%d,%d}'%v for v in IC.values())+'};\n')
print('used height',cy+rh,'glyphs',len(OUT))
import json; need=set(''.join(json.load(open('texts.json',encoding='utf-8'))+json.load(open('texts_oda.json',encoding='utf-8')))); print('letters without a picture:',[c for c in need if c!=' ' and c not in CH])
