import sys; sys.path.insert(0,'../ui'); import numpy as np,cv2,art,common as C; from PIL import Image,ImageDraw,ImageFilter; from txdlib import textures,decode
art.LOW.update({str(i):(9,i) for i in range(10)}); art.LOW.update({':':(9,10),'$':(5,13),'.':(12,15)})
CY,VI,PK,BK=(72,214,240),(176,66,232),(255,86,170),(16,8,26); Q=2; U=1440/1080*Q; W,H=2560*Q,1440*Q
u=lambda v:int(round(v*U))
def glyph(t,h,gap=.07):
    g=art.glyphs(t,h=None,gap=gap); bb=g.getbbox(); g=g.crop((bb[0],0,bb[2],g.height)); r=art.glyphs('0',h=None).getbbox(); g=g.crop((0,r[1],g.width,r[3]+18)); return g.resize((int(g.width*h/(r[3]-r[1])),int(g.height*h/(r[3]-r[1]))),Image.LANCZOS)
def ink_text(L,t,x,y,h,a,b=None,al='r',edge=3.2):
    g=glyph(t,u(h)); x=u(x)-(g.width if al=='r' else g.width//2 if al=='c' else 0); y=u(y); m=Image.new('L',L.size); m.paste(g,(x,y),g); e=u(edge); bx=(max(0,x-2*e),max(0,y-2*e),x+g.width+2*e,y+g.height+2*e); mc=m.crop(bx); o=art.grow(mc,e).filter(ImageFilter.GaussianBlur(1.5)); L.paste(Image.new('RGBA',mc.size,BK+(255,)),bx[:2],o)
    f=Image.new('RGBA',mc.size,a+(255,)) if b is None else Image.new('RGBA',mc.size); 
    if b is not None: f.paste(art.grad(g.size,a,b).convert('RGBA'),(x-bx[0],y-bx[1]))
    L.paste(f,bx[:2],mc); return g.width/U
def poly(L,pts,fill):
    q=Image.new('RGBA',L.size); ImageDraw.Draw(q).polygon([(u(x),u(y)) for x,y in pts],fill=fill); L.alpha_composite(q)
def bar(L,x0,x1,y,h,v,a,b,sl=.55):
    s=h*sl; para=lambda x0,x1,y,h,s:[(x0+s,y),(x1+s,y),(x1,y+h),(x0,y+h)]; e=3.2; poly(L,[(x0+s-e*.6,y-e),(x1+s+e*1.2,y-e),(x1+e*.6,y+h+e),(x0-e*1.2,y+h+e)],BK+(255,)); poly(L,para(x0,x1,y,h,s),tuple(int(c*.26+10) for c in b)+(255,))
    if v<=0: return
    xe=x0+(x1-x0)*v; m=Image.new('L',L.size); ImageDraw.Draw(m).polygon([(u(x),u(yy)) for x,yy in para(x0,xe,y,h,s)],fill=255); g=art.grad((u(x1-x0+s),u(h)),a,b); n=np.array(g).astype('f4'); k=n.shape[0]; n[:int(k*.38)]=n[:int(k*.38)]*.70+255*.30; n[int(k*.74):]*=.80; f=Image.new('RGBA',L.size); f.paste(Image.fromarray(n.astype('u1')).convert('RGBA'),(u(x0),u(y))); L.paste(f,(0,0),m)
def star(L,cx,cy,r,on):
    P=lambda R:[(cx+R*(1 if i%2==0 else .46)*np.sin(i*np.pi/5),cy-R*(1 if i%2==0 else .46)*np.cos(i*np.pi/5)) for i in range(10)]
    poly(L,P(r+4.4),BK+((255,) if on else (150,)))
    if not on: poly(L,P(r-1.5),(96,70,130,120)); return
    m=Image.new('L',L.size); ImageDraw.Draw(m).polygon([(u(x),u(y)) for x,y in P(r)],fill=255); f=Image.new('RGBA',L.size); g=art.grad((u(2*r),u(2*r)),(255,200,90),PK).rotate(-90); f.paste(g.convert('RGBA'),(u(cx-r),u(cy-r))); L.paste(f,(0,0),m)
def disc(L,cx,cy,r,im=None,a=CY,b=VI,w=6.5):
    D=Image.new('RGBA',L.size); d=ImageDraw.Draw(D); el=lambda R,c:d.ellipse([u(cx-R),u(cy-R),u(cx+R),u(cy+R)],fill=c); el(r+w+3.2,BK+(255,)); L.alpha_composite(D)
    m=Image.new('L',L.size); ImageDraw.Draw(m).ellipse([u(cx-r-w),u(cy-r-w),u(cx+r+w),u(cy+r+w)],fill=255); R=r+w; g=art.grad((u(2*R),u(2*R)),a,b).rotate(-40,Image.BICUBIC); n=np.array(art.grad((u(2*R)*2,u(2*R)*2),a,b).rotate(-45,Image.BICUBIC)); c=n.shape[0]//4; g=Image.fromarray(n[c:c+u(2*R),c:c+u(2*R)]); f=Image.new('RGBA',L.size); f.paste(g.convert('RGBA'),(u(cx-R),u(cy-R))); L.paste(f,(0,0),m)
    m=Image.new('L',L.size); ImageDraw.Draw(m).ellipse([u(cx-r-2.4),u(cy-r-2.4),u(cx+r+2.4),u(cy+r+2.4)],fill=255); L.paste(Image.new('RGBA',L.size,BK+(255,)),(0,0),m)
    if im is not None: m=Image.new('L',L.size); ImageDraw.Draw(m).ellipse([u(cx-r),u(cy-r),u(cx+r),u(cy+r)],fill=255); f=Image.new('RGBA',L.size); f.paste(im.convert('RGBA').resize((u(2*r),u(2*r)),Image.LANCZOS),(u(cx-r),u(cy-r))); L.paste(f,(0,0),m)
# ---- radar map
PAL=[((0,0,0),(206,190,246)),((255,255,255),(74,46,122)),((150,148,152),(52,33,90)),((200,200,200),(60,38,102)),((38,94,32),(28,74,84)),((120,132,52),(36,88,92)),((104,132,176),(22,44,96)),((222,178,90),(150,104,150)),((80,10,10),(255,86,170)),((100,80,64),(44,30,78))]
def remap(im):
    a=np.array(im.convert('RGB').resize((512,512),Image.BICUBIC).filter(ImageFilter.GaussianBlur(2.2)).filter(ImageFilter.UnsharpMask(3,160,0))).astype('f4'); d=np.stack([((a-np.array(s))**2).sum(2) for s,_ in PAL],-1); w=np.exp(-(d-d.min(-1,keepdims=True))/900.); w/=w.sum(-1,keepdims=True); return Image.fromarray((w@np.array([t for _,t in PAL],'f4')).clip(0,255).astype('u1'))
def radmap(wx,wy,R,px):
    tx,ty=int((wx+3000)//500),int((3000-wy)//500); ids={(x,y):y*12+x for x in(tx-1,tx,tx+1) for y in(ty-1,ty,ty+1) if 0<=x<12 and 0<=y<12}; D=C.gta3(['radar%02d.txd'%i for i in ids.values()]); M=Image.new('RGB',(1536,1536),(22,44,96))
    for (x,y),i in ids.items(): b=D['radar%02d.txd'%i]; M.paste(remap(decode(b,list(textures(b))[0])),((x-tx+1)*512,(y-ty+1)*512))
    cx=(wx+3000-(tx-1)*500)*512/500; cy=(3000-wy-(ty-1)*500)*512/500; r=R*512/500; return M.crop((int(cx-r),int(cy-r),int(cx+r),int(cy+r))).resize((px,px),Image.LANCZOS)
def arrow(L,cx,cy,s):
    for k,c in((1.42,BK+(255,)),(1,(255,255,255,255))): poly(L,[(cx,cy-s*k*1.05),(cx+s*k*.78,cy+s*k*.86),(cx,cy+s*k*.42),(cx-s*k*.78,cy+s*k*.86)],c)
def blip(L,cx,cy,t,c=VI,r=12):
    D=Image.new('RGBA',L.size); d=ImageDraw.Draw(D); d.ellipse([u(cx-r-2.6),u(cy-r-2.6),u(cx+r+2.6),u(cy+r+2.6)],fill=BK+(255,)); d.ellipse([u(cx-r),u(cy-r),u(cx+r),u(cy+r)],fill=c+(255,)); L.alpha_composite(D); g=glyph(t,u(r*1.15)); L.paste(Image.new('RGBA',g.size,(255,255,255,255)),(u(cx)-g.width//2,u(cy)-u(r*1.15)//2),g)
def chick(L,cx,cy,r=13):
    b=open(art.G+'/models/hud.txd','rb').read(); i=next(decode(b,t) for t in textures(b) if t['name']=='radar_chicken').convert('RGBA'); n=u(2*r); a=np.array(i).astype('f4'); big=np.array(i.resize((16*24,16*24),Image.BICUBIC).filter(ImageFilter.GaussianBlur(9))); cols=[(0,0,0),(250,200,40),(225,40,30),(250,250,250)]; d=np.stack([((big[...,:3].astype('f4')-np.array(c))**2).sum(2) for c in cols],-1).argmin(-1); o=np.array([BK,(255,206,60),(240,60,70),(255,255,255)],'u1')[d]; im=Image.fromarray(np.dstack([o,((big[...,3]>120)*255).astype('u1')])).resize((n,n),Image.LANCZOS); L.alpha_composite(im,(u(cx)-n//2,u(cy)-n//2))
def hurt(p):
    n=np.array(p.convert('RGB')).astype('f4'); g=n.mean(2,keepdims=True); n=(n*.55+g*.45)*np.array((1.12,.78,.80)); im=Image.fromarray(n.clip(0,255).astype('u1')); return im
def draw(clock,money,hp,ar,ammo,gun,stars,zone=None,low=False):
    L=Image.new('RGBA',(W,H)); a,b=(CY,VI) if not low else ((255,60,60),(255,86,170)); P=Image.open('pv/face.png'); P=hurt(P) if low else P
    R=1742; X0=1448
    ink_text(L,clock,R+6,144,20,(255,255,255)); ink_text(L,money,R+6,40,27,CY,VI)
    bar(L,X0,R,82,19,hp,a,b); bar(L,X0,R,111,10,ar,(255,255,255),(196,178,240))
    disc(L,1812,102,60,P,a,b)
    if stars is not None:
        for i in range(6): star(L,X0+15+i*36,154,12.5,i<stars)
    if gun:
        g=Image.open(f'pv/w_{gun}.png'); mw,mh=u(190),u(84); k=min(mw/g.width,mh/g.height); g=g.resize((int(g.width*k),int(g.height*k)),Image.LANCZOS); L.alpha_composite(g,(u(1880)-g.width,u(190)+(mh-g.height)//2 if g.height<mh*.8 else u(190)))
        if ammo: w=ink_text(L,ammo[1],1880-g.width/U-16,229,19,(206,190,246)); ink_text(L,ammo[0],1880-g.width/U-16-w-12,216,32,(255,255,255))
    if zone: ink_zone(L,zone)
    return L
def ink_zone(L,t):
    g=art.glyphs(t,'font2',h=u(46),gap=.05,space=.3); x,y=u(1880)-g.width,u(985); m=Image.new('L',L.size); m.paste(g,(x,y),g); L.paste(Image.new('RGBA',L.size,BK+(255,)),(0,0),art.grow(m.crop((x-40,y-40,W,H)),u(3)) if False else Image.fromarray(cv2.dilate(np.array(m),np.ones((u(6),u(6)),'u1')))); f=Image.new('RGBA',L.size); f.paste(art.grad(g.size,CY,VI).convert('RGBA'),(x,y)); L.paste(f,(0,0),m)
def radar(L,wx,wy,R=170):
    cx,cy,r=168,900,108; disc(L,cx,cy,r,radmap(wx,wy,R,u(2*r)),w=6); blip(L,cx,cy-r-3,'n',(40,22,66)); blip(L,cx+20,cy+2,'s'); chick(L,cx-38,cy-98); arrow(L,cx,cy,11)
def comp(bg,L): b=Image.open(bg).convert('RGBA'); b.alpha_composite(L.resize((2560,1440),Image.LANCZOS)); return b.convert('RGB')
if __name__=='__main__':
    import ink; ink.H='.'; ink.ink('portrait',dict(sky=((72,200,236),(120,50,200)),bg='plain',ground=None),1.9,False); p=Image.open('pv/portrait.png'); h=np.array(Image.open('pv/portrait.png').convert('L')); p.crop((960-385,20,960+385,790)).save('pv/face.png')
    L=draw('13:30','$1.453.268',.8,.65,('30','150'),'ak47',3,'Ganton'); radar(L,2487,-1668); d=comp('shots/nohud.png',L); d.save('day.png')
    L=draw('21:34','$268',.18,0,('7','42'),'desert_eagle',5,None,True); radar(L,2487,-1668); n=comp('shots/nohud_night.png',L); n.save('night.png'); o=Image.open('shots/orig_hud.png')
    from PIL import ImageFont; F=lambda z:ImageFont.truetype('C:/Windows/Fonts/bahnschrift.ttf',z); S=Image.new('RGB',(2400,2010),(22,14,36)); D=ImageDraw.Draw(S); A=(1840,20,2560,420); B=(40,1010,440,1410)
    def cell(im,bx,x,y,w,t): c=im.crop(bx); c=c.resize((w,int(c.height*w/c.width)),Image.LANCZOS); S.paste(c,(x,y+58)); D.text((x,y+8),t,font=F(38),fill=(235,228,250)); return c.height
    cell(o,A,40,20,790,'\u00d6nce: sa\u011f \u00fcst'); cell(d,A,870,20,790,'Yeni: sa\u011f \u00fcst'); cell(o,(150,1010,550,1410),40,545,438,'\u00d6nce: radar'); cell(d,B,510,545,438,'Yeni: yuvarlak mor radar'); cell(n,A,980,545,790,'Can azal\u0131nca: k\u0131rm\u0131z\u0131 portre ve bar'); pf=Image.open('pv/face.png').resize((560,560),Image.LANCZOS); S.paste(pf,(1800,78)); D.text((1800,28),'Portre',font=F(38),fill=(235,228,250))
    D.text((40,1075),'Silah simgeleri (oyundaki modellerden \u00e7izildi)',font=F(38),fill=(235,228,250)); D.rectangle([40,1130,2360,1975],fill=(58,52,66))
    for k,g in enumerate('ak47 m4 desert_eagle micro_uzi chromegun sniper rocketla bat katana'.split()):
        i=Image.open(f'pv/w_{g}.png'); i.thumbnail((640,235),Image.LANCZOS); cx=40+387+(k%3)*773; cy=1130+141+(k//3)*281; S.paste(i,(cx-i.width//2,cy-i.height//2),i)
    S.save('detail.png')
