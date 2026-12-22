# -*- coding: utf-8 -*-
"""the picture 'tson' (1024x1024) for the end of a mission + sonfont.h"""
import numpy as np,math; from PIL import Image,ImageDraw,ImageFilter,ImageEnhance
A=np.zeros((1024,1024,4),'u1'); IC={}
def put(n,im,x,y): im=im.convert('RGBA'); a=np.array(im); assert x+a.shape[1]<=1023 and y+a.shape[0]<=1023,(n,x+a.shape[1],y+a.shape[0]); A[y:y+a.shape[0],x:x+a.shape[1]]=a; IC[n]=(x,y,a.shape[1],a.shape[0])
def rs(im,w,h): a=np.array(im.convert('RGBA')).astype('f4'); a[...,:3]*=a[...,3:]/255; a=np.array([np.array(Image.fromarray(a[...,k]).resize((w,h),Image.LANCZOS)) for k in range(4)]).transpose(1,2,0).clip(0,255); a[...,:3]=np.where(a[...,3:]>1,a[...,:3]*255/np.maximum(a[...,3:],1),a[...,:3]); return Image.fromarray(a.clip(0,255).astype('u1'))
def lt(n,h): im=Image.open(n+'.png'); im=im.crop(im.getbbox()); return rs(im,int(im.width*h/im.height),h)
def dilate(im):                                                              # colour under the soft edge, so that no dark line shows
    a=np.array(im); c=Image.fromarray(a[...,:3]); 
    return im
p=lt('passed',258); put('GECTI',p,2,2); f=lt('failed',258); W,H=f.size
# ---- the break through FAILED: two pieces
rng=np.random.default_rng(4); T=[(.565,-.02),(.535,.13),(.585,.25),(.52,.40),(.560,.52),(.485,.66),(.530,.78),(.47,.90),(.49,1.02)]; SS=4
def side(k):
    m=Image.new('L',(W*SS,H*SS),0); d=ImageDraw.Draw(m); q=[(x*W*SS,y*H*SS) for x,y in T]; d.polygon(([(-9,-99),*q,(-9,H*SS+99)] if k==0 else [(W*SS+9,-99),*q,(W*SS+9,H*SS+99)]),fill=255); return m.resize((W,H),Image.LANCZOS)
cr=Image.new('L',(W*SS,H*SS),0); d=ImageDraw.Draw(cr)
def branch(x,y,a,l,w,n=0):
    pts=[(x,y)]; 
    for i in range(5): a+=rng.uniform(-.55,.55); x+=math.cos(a)*l/5; y+=math.sin(a)*l/5; pts.append((x,y)); 
    for i in range(5): d.line([pts[i],pts[i+1]],fill=255,width=max(1,int(w*(1-i/6))))
    if n<2: branch(*pts[2],a+rng.choice([-1,1])*.9,l*.55,w*.6,n+1)
for (x,y),a,l in(((.575,.25),-.15,210),((.525,.40),3.0,230),((.555,.52),.35,190),((.485,.66),2.7,200),((.53,.78),.1,150)): branch(x*W*SS,y*H*SS,a,l*SS*.55,9)
cr=np.array(cr.resize((W,H),Image.LANCZOS)).astype('f4')/255; hi=np.roll(cr,(1,1),(0,1)); fa=np.array(f).astype('f4'); fa[...,:3]=fa[...,:3]*(1-.92*cr[...,None])+np.clip(hi-cr,0,1)[...,None]*np.array([255,150,140])*.6; fa[...,:3]=fa[...,:3].clip(0,255)
xs=[]
for k in(0,1):
    m=np.array(side(k)).astype('f4')/255; e=np.array(Image.fromarray((m*255).astype('u1')).filter(ImageFilter.GaussianBlur(2.2))).astype('f4')/255; q=fa.copy(); rim=np.clip((1-e)*2,0,1)*m; q[...,:3]=q[...,:3]*(1-.55*rim[...,None])+np.array([255,196,170])*(.45*rim[...,None]); q[...,3]*=m; im=Image.fromarray(q.clip(0,255).astype('u1')); b=im.getbbox(); xs.append((b,im.crop(b)))
put('KIRIKL',xs[0][1],2,263); put('KIRIKR',xs[1][1],2+xs[0][1].width+3,263); OFF=xs[1][0][0]
put('GOREVP',lt('mis_p',126),2,524); put('GOREVF',lt('mis_f',126),2+IC['GOREVP'][2]+3,524)
# ---- medals
def medal(bad):
    n=240*4; im=Image.new('RGBA',(n,n),(0,0,0,0)); yy,xx=np.mgrid[0:n,0:n]; r=np.hypot(xx-n/2+.5,yy-n/2+.5)/(n/2); an=np.arctan2(yy-n/2,xx-n/2); 
    R=.80; ring=(r<R)&(r>R-.115); inn=r<=R-.10; a=np.zeros((n,n,4),'f4'); c1,c2=((48,16,86),(18,8,40)) if not bad else ((58,16,22),(20,8,12)); g=np.clip(yy/n,0,1)[...,None]; a[inn]=np.concatenate([np.array(c1)*(1-g)+np.array(c2)*g,np.full(g.shape,255.)],2)[inn]
    sh=.55+.45*np.cos(2*(an+2.2))+.25*np.cos(5*an+1); lo,hi=((120,62,6),(255,232,150)) if not bad else ((52,48,56),(190,184,196)); q=np.clip(sh,0,1)[...,None]; a[ring]=np.concatenate([np.array(lo)*(1-q)+np.array(hi)*q,np.full(q.shape,255.)],2)[ring]
    for e,c in((R,(255,248,210) if not bad else (225,90,90)),(R-.115,(70,30,4) if not bad else (30,10,14))): w=np.clip(1-abs(r-e)/.012,0,1)[...,None]; a[...,:3]=a[...,:3]*(1-w)+np.array(c)*w; a[...,3]=np.maximum(a[...,3],w[...,0]*255*(r<R+.012))
    im=Image.fromarray(a.clip(0,255).astype('u1')); D=Image.open('D:/GTASA_Yedek/Topal_model_kaynak/kiyafet/dog.png').convert('RGBA'); D=D.crop(D.getbbox()); w=int(n*.60); D=D.resize((w,int(w*D.height/D.width)),Image.LANCZOS)
    if bad: c=ImageEnhance.Brightness(ImageEnhance.Color(D.convert('RGB')).enhance(.12)).enhance(.62).convert('RGBA'); c.putalpha(D.getchannel('A')); D=c
    s=Image.new('RGBA',(n,n),(0,0,0,0)); o=Image.new('RGBA',D.size,(8,2,18,255)); o.putalpha(D.getchannel('A')); s.paste(o,((n-w)//2+10,int(n*.47-D.height/2)+14),o); s=s.filter(ImageFilter.GaussianBlur(14)); im=Image.alpha_composite(im,s); t=Image.new('RGBA',(n,n),(0,0,0,0)); t.paste(D,((n-w)//2,int(n*.47-D.height/2)),D); im=Image.alpha_composite(im,t)
    d=ImageDraw.Draw(im)
    if not bad:
        for k in range(3):                                                    # three stars on the lower edge
            an_=math.pi/2+(k-1)*-.50; X,Y=n/2+math.cos(an_)*n/2*(R-.05),n/2+math.sin(an_)*n/2*(R-.05); s_=(62 if k==1 else 46); P=[]
            for j in range(10): u=-math.pi/2+j*math.pi/5; z=s_*(1 if j%2==0 else .44); P.append((X+math.cos(u)*z,Y+math.sin(u)*z))
            d.polygon([(x,y+6) for x,y in P],fill=(40,10,60,255)); d.polygon(P,fill=(255,236,160,255)); d.line(P+[P[0]],fill=(150,80,8,255),width=5)
    else:
        rg=np.random.default_rng(9); x,y=n*.70,n*.13
        L=[(x,y)]
        for k in range(7): x+=rg.uniform(-60,24); y+=n*.045; L.append((x,y))
        d.line(L,fill=(10,4,8,255),width=13); d.line([(a_+6,b_+2) for a_,b_ in L],fill=(255,120,110,190),width=4)
    return im.resize((240,240),Image.LANCZOS)
put('MADP',medal(0),2,654); put('MADF',medal(1),245,654)
# ---- rays: white, the colour comes from the program
n=256*4; yy,xx=np.mgrid[0:n,0:n]; r=np.hypot(xx-n/2+.5,yy-n/2+.5)/(n/2); an=np.arctan2(yy-n/2,xx-n/2); a=np.clip((np.cos(an*14)+.15)*7,0,1)*(.55+.45*np.cos(an*3+1)**2)*np.clip(1-r,0,1)**1.35*1.25+np.clip(1-r*1.5,0,1)**2*.6; z=np.full((n,n,4),255.); z[...,3]=np.clip(a,0,1)*255; put('ISIN',Image.fromarray(z.astype('u1')).resize((256,256),Image.LANCZOS),488,654)
# ---- white shape of PASSED for the light that runs over it
m=np.array(p.resize((360,int(360*p.height/p.width)),Image.LANCZOS)).astype('f4'); lum=m[...,:3].max(2); z=np.full(m.shape,255.); z[...,3]=m[...,3]*np.clip((lum-120)/60,0,1); put('PARLA',Image.fromarray(z.astype('u1')),2,914)
# colour of the invisible points next to the visible ones
im=Image.fromarray(A); q=A.astype('f4'); al=q[...,3:]/255; bl=lambda x:sum(np.roll(x,(i,j),(0,1)) for i in range(-2,3) for j in range(-2,3))/25; w=bl(np.repeat(al,3,2)); c=bl(q[...,:3]*al)/np.maximum(w,1e-4); A[...,:3]=np.where(q[...,3:]<8,np.where(w>1e-3,c,q[...,:3]),q[...,:3]).clip(0,255).astype('u1')
Image.fromarray(A).save('son.png'); open('../gorev2/son.raw','wb').write(A.tobytes()); open('../gorev2/sonfont.h','w').write('/* made by son/doku.py */\nenum{'+','.join('S_'+n for n in IC)+'};\nstatic const ICO sico[]={'+','.join('{%d,%d,%d,%d}'%v for v in IC.values())+'};\n#define KIRIKX %d\n'%OFF)
bg=Image.new('RGB',(1024,1024),(70,90,80)); i=Image.fromarray(A); bg.paste(i,(0,0),i); bg.save('son_v.png'); print(IC,OFF,(W,H))
