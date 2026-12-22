# -*- coding: utf-8 -*-
"""pictures for Grove Street"""
import sys,os,io,contextlib,math; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=['D:/GTASA_Yedek/Topal_sehir_kaynak','CALISMA/city','CALISMA/ui','CALISMA']
os.chdir(H); src=open('D:/GTASA_Yedek/Topal_sehir_kaynak/graf.py',encoding='utf8').read(); src=src[:src.index("@tex('grove'")]; H0=H; exec(src); exec(open('D:/GTASA_Yedek/Topal_sehir_kaynak/graf.py',encoding='utf8').read().split("def spray(")[0].split('def piece(')[0][:0])
GRN=(40,150,70); LG=(120,226,130); GOLD=(255,196,70); K=(14,12,18); DOG=Image.open(H0+'/dog.png').convert('RGBA'); DOG=DOG.crop(DOG.getbbox())
def save(n,im,sz): im.resize(sz,Image.LANCZOS).save(f'{H0}/tx/{n}.png'); return im
def rays(W,Hh,c,a,b,n=26,ph=0.):
    y,x=np.mgrid[0:Hh,0:W].astype('f4'); t=np.arctan2(y-c[1],x-c[0]); k=(np.sin(t*n+ph)>0)[...,None]; r=np.hypot(x-c[0],y-c[1])[...,None]/W; return Image.fromarray((np.where(k,np.array(a,'f4'),np.array(b,'f4'))*(1.12-.55*r)).clip(0,255).astype('u1'))
def edge(im,seed=1,w=26,op=.96):
    """paint that ends in uneven brush strokes"""
    W,Hh=im.size; m=np.zeros((Hh,W),'f4'); m[w:-w,w:-w]=1; n=noise(W,Hh,34,seed,3); n2=noise(W,Hh,9,seed+4,2); m=cv2.GaussianBlur(m,(0,0),w*.5); m=np.clip((m+.16*n+.05*n2-.45)*9,0,1)*op; g=np.array(im.convert('RGBA')).astype('f4'); g[...,:3]*=(1+.05*noise(W,Hh,40,seed+2,3))[...,None]; g[...,3]*=m; return Image.fromarray(g.clip(0,255).astype('u1'))
def dog(im,box,back=None):
    x0,y0,x1,y1=box; k=min((x1-x0)/DOG.width,(y1-y0)/DOG.height); q=DOG.resize((int(DOG.width*k),int(DOG.height*k)),Image.LANCZOS); p=(int((x0+x1-q.width)/2),int((y0+y1-q.height)/2)); m=Image.new('L',im.size); m.paste(q.getchannel('A'),p)
    if back: im.paste(Image.new(im.mode,im.size,back),(0,0),grow(m,int(14*im.width/1024))); im.paste(Image.new(im.mode,im.size,K),(0,0),grow(m,int(6*im.width/1024)))
    im.paste(q,p,q)
def skyline(im,y,c,seed=2):
    d=ImageDraw.Draw(im); r=np.random.default_rng(seed); x=-20
    while x<im.width: w=int(r.integers(40,110)); h=int(r.integers(40,190)); d.rectangle([x,y-h,x+w,im.height],fill=c); [d.rectangle([x+8+16*i,y-h+10+22*j,x+15+16*i,y-h+20+22*j],fill=(255,214,120)) for i in range(w//18) for j in range(h//24) if r.random()<.35]; x+=w+int(r.integers(0,14))
def resim1():
    W,Hh=2048,1024; im=rays(W,Hh,(1024,700),(120,46,190),(82,26,150)); L=vgrad_(W,Hh,(255,150,70),(230,60,130)); m=Image.new('L',(W,Hh)); ImageDraw.Draw(m).ellipse([560,180,1488,1108],fill=255); im.paste(L,(0,0),m); skyline(im,820,(38,16,66)); d=ImageDraw.Draw(im); d.rectangle([0,820,W,Hh],fill=(30,96,52))
    for x,s in((150,1.),(1890,1.1),(330,.7),(1720,.75)): palm_(im,x,860,int(560*s))
    dog(im,(700,40,1348,720),WH); p=spray(piece(1400,400,fill=((120,236,130),(24,140,80)),glow=WH,deep=(12,52,30),seed=5),1,3); im.paste(p,(324,626),p)
    T(im,(130,60,640,190),'GROVE ST.','SHOWG.TTF',c=(LG,GRN),st=(8,K),sq=1.6,ang=5); T(im,(1420,70,1920,190),'01 ADANA','SHOWG.TTF',c=((255,200,90),(240,110,30)),st=(8,K),sq=1.6,ang=-5); return save('sk_resim1',edge(im,3),(1024,512))
def vgrad_(w,h,a,b): t=np.linspace(0,1,h)[:,None,None]; return Image.fromarray((np.array(a,'f4')*(1-t)+np.array(b,'f4')*t).repeat(w,1).clip(0,255).astype('u1'))
def palm_(im,x,y,h,c=(20,8,34)):
    d=ImageDraw.Draw(im); d.polygon([(x-h*.03,y),(x+h*.03,y),(x+h*.075,y-h*.8),(x+h*.045,y-h*.8)],fill=c); cx,cy=x+h*.06,y-h*.8
    for a in np.linspace(-15,195,9):
        q=[(cx+math.cos(math.radians(a))*h*.36*t,cy-math.sin(math.radians(a))*h*.26*t+h*.30*t*t) for t in np.linspace(0,1,12)]; up=[(px,py-h*.045*math.sin(math.pi*min(1,t*1.1))) for (px,py),t in zip(q,np.linspace(0,1,12))]; d.polygon(q+up[::-1],fill=c)
def resim2():
    W=1024; im=rays(W,W,(512,560),(36,120,62),(24,88,46),30); m=Image.new('L',(W,W)); ImageDraw.Draw(m).ellipse([150,170,874,894],fill=255); im.paste(vgrad_(W,W,(170,80,240),(80,30,150)),(0,0),m); dog(im,(230,200,794,860),(255,196,70)); T(im,(90,40,934,210),'topal','gta',c='cv',st=(12,K),st2=(20,WH),sq=2); T(im,(120,850,904,990),'GROVE STREET','SHOWG.TTF',c=WH,st=(12,K),sq=2.2); return save('sk_resim2',edge(im,9,22),(512,512))
def yol():
    W=1024; im=Image.new('RGBA',(W,W)); d=ImageDraw.Draw(im); c=512
    d.ellipse([12,12,1012,1012],fill=(230,232,226,255)); d.ellipse([34,34,990,990],fill=(34,120,60,255)); d.ellipse([196,196,828,828],fill=(230,232,226,255)); d.ellipse([214,214,810,810],fill=(70,28,130,255)); rr=np.array(rays(W,W,(c,c),(96,44,170),(70,28,130),18)); m=Image.new('L',(W,W)); ImageDraw.Draw(m).ellipse([214,214,810,810],fill=255); im.paste(Image.fromarray(rr).convert('RGBA'),(0,0),m)
    dog(im,(300,270,724,756),(255,196,70,255))
    def ring(s,a0,a1,r,h,flip):
        n=len(s)
        for i,ch in enumerate(s):
            if ch==' ': continue
            a=math.radians(a0+(a1-a0)*(i+.5)/n); g=tmask(ch,'SHOWG.TTF') if ch!='*' else Image.new('L',(60,60)); 
            if ch=='*': ImageDraw.Draw(g).ellipse([14,14,46,46],fill=255)
            k=h/ (g.height if ch not in'*' else 90); g=g.resize((max(2,int(g.width*k)),max(2,int(g.height*k))),Image.LANCZOS); P=Image.new('L',(h*3,h*3)); P.paste(g,((h*3-g.width)//2,(h*3-g.height)//2)); P=P.rotate(-math.degrees(a)+(180 if flip else 0),Image.BICUBIC); x,y=c+r*math.sin(a),c-r*math.cos(a); im.paste(Image.new('RGBA',P.size,(240,242,236,255)),(int(x-P.width/2),int(y-P.height/2)),P)
    ring('GROVE STREET',-72,72,396,104,0); ring('TOPAL 4 LIFE',108+144,108,396,104,1); [T(im,(c+s*396-40,c-40,c+s*396+40,c+40),'*','SHOWG.TTF',c=GOLD,sq=1) for s in(-1,1)]
    a=np.array(im).astype('f4'); n=noise(W,W,7,3,2); n2=noise(W,W,60,8,3); a[...,3]*=np.clip(.90-.20*np.clip(n,0,2.)-.10*np.clip(n2,0,2),.25,1); a[...,:3]*=(.86+.04*n2)[...,None]; return save('sk_yol',Image.fromarray(a.clip(0,255).astype('u1')),(512,512))
def kopru():
    W,Hh=2048,256; im=Image.new('RGBA',(W,Hh)); T(im,(40,26,2008,222),'GROVE STREET 4 LIFE','SHOWG.TTF',c=((150,244,150),(30,150,76)),st=(13,K),st2=(19,WH),sh=(9,9,K),sq=3); a=np.array(im).astype('f4'); a[...,3]*=np.clip(.96-.14*np.clip(noise(W,Hh,20,5,3),0,2),.3,1); return save('sk_kopru',Image.fromarray(a.clip(0,255).astype('u1')),(1024,128))
def bez():
    """0..256: street banner, 256..768: screen of the stage, 768..1024: cloth strips"""
    W=1024; im=Image.new('RGB',(W,W),K); a=vgrad_(W,248,(38,140,72),(18,86,44)); d=ImageDraw.Draw(a); d.rectangle([0,0,W,12],fill=GOLD); d.rectangle([0,236,W,248],fill=GOLD); T(a,(170,22,854,150),'GROVE STREET','SHOWG.TTF',c=WH,st=(7,K),sq=2); T(a,(190,158,834,226),'TOPAL\'IN MAHALLESİ','arialbd.ttf',c=GOLD,sq=1.6); dog(a,(20,24,160,226),WH); dog(a,(864,24,1004,226),WH); im.paste(a,(0,4))
    s=rays(W,504,(512,260),(150,40,220),(60,16,120),22); dog(s,(30,70,300,440),WH); T(s,(320,40,990,300),'topal','gta',c='cv',st=(10,K),st2=(18,WH),sq=2); T(s,(320,320,990,420),'MAHALLE ŞENLİĞİ','arialbd.ttf',c=GOLD,st=(6,K),sq=1.6); T(s,(420,430,890,486),'GROVE STREET','SHOWG.TTF',c=WH,sq=1.8); im.paste(s,(0,260)); d=ImageDraw.Draw(im)
    for y in range(260,764,4): d.line([0,y,W,y],fill=tuple(int(v*.72) for v in im.getpixel((5,y))),width=1) if 0 else None
    for i,c in enumerate(((46,170,84),(250,190,60),(150,60,220),(236,236,240),(240,110,40),(60,200,230),(230,60,120),(46,170,84))): x=i*128; q=vgrad_(128,120,c,tuple(int(v*.75) for v in c)); im.paste(q,(x,772)); 
    for i in range(16): d.rectangle([i*64,900,i*64+63,1023],fill=((236,96,34),(244,240,232))[i%2])
    return save('sk_bez',im,(512,512))
def stand():
    W,Hh=1024,512; im=Image.new('RGB',(W,Hh),(120,30,22)); a=vgrad_(1016,200,(226,70,30),(160,26,16)); d=ImageDraw.Draw(a); d.rectangle([6,6,1009,193],outline=GOLD,width=6); T(a,(40,14,976,138),'ADANA KEBAP','SHOWG.TTF',c=(WH,(255,226,170)),st=(8,(70,10,6)),sq=2.2); T(a,(300,152,716,184),'TOPAL USTA - 01','arialbd.ttf',c=GOLD,sq=1.4); im.paste(a,(4,4))
    m=Image.new('RGB',(330,292),(30,34,32)); d=ImageDraw.Draw(m); d.rectangle([4,4,325,287],outline=(150,100,50),width=8); T(m,(40,22,290,66),'MENÜ','SHOWG.TTF',c=GOLD,sq=1.6)
    for i,s in enumerate(('ADANA','URFA','CİĞER','ŞALGAM','AYRAN')): T(m,(36,84+i*38,296,112+i*38),s,'arialbd.ttf',c=WH,sq=1.5,al='l')
    im.paste(m,(8,212)); b=vgrad_(660,292,(64,24,120),(28,10,58)); d=ImageDraw.Draw(b); T(b,(30,40,630,190),'topal','gta',c='cv',st=(8,K),st2=(14,WH),sq=2)
    for i in range(33): h=int(20+50*abs(math.sin(i*1.7)*math.cos(i*.6))); d.rectangle([8+i*20,284-h,20+i*20,284],fill=[(60,220,240),(150,90,250),(236,70,190)][i%3])
    im.paste(b,(352,212)); return save('sk_stand',im,(512,256))
def kara():
    """the dark days: other people's paint over everything"""
    W=1024; im=Image.new('RGBA',(W,W)); P=(116,26,150); hand(im,(10,10,1010,360),'BALLAS',P,58,seed=4,op=.95,drip=10); hand(im,(40,360,540,640),'X187X',(20,14,24),34,seed=9,op=.94,drip=6); hand(im,(560,370,1000,640),'KILO',P,40,seed=12,op=.94,drip=6); d=ImageDraw.Draw(im)
    r=np.random.default_rng(3); m=np.zeros((360,1000),np.uint8)
    for i in range(7): y=30+i*45; q=np.array([(20+60*j+r.uniform(-14,14),y+r.uniform(-26,26)) for j in range(17)],int); cv2.polylines(m,[q],False,255,44,cv2.LINE_AA)
    for i in range(16): x=int(r.uniform(40,960)); y=int(r.uniform(200,330)); cv2.line(m,(x,y),(x,min(358,y+int(r.uniform(20,90)))),255,9,cv2.LINE_AA)
    m=cv2.GaussianBlur(m,(0,0),3); q=Image.new('RGBA',(1000,360),(40,20,52,0)); q.putalpha(Image.fromarray((m*.93).astype('u1'))); im.alpha_composite(q,(12,656)); return save('sk_kara',im,(512,512))
def hale():
    y,x=np.mgrid[0:64,0:64]; r=np.hypot(x-31.5,y-31.5)/31.5; a=np.clip(1-r,0,1)**2.2*.75+np.clip(1-r*5,0,1)*.6; q=np.dstack([np.clip(a*255,0,255)]*3).astype('u1'); Image.fromarray(q).save(f'{H0}/tx/sk_hale.png')
def isin(): y,x=np.mgrid[0:128,0:32]; a=np.exp(-((x-15.5)/7.)**2)*(1-y/127.)**1.1; Image.fromarray(np.dstack([a*255]*3).clip(0,255).astype('u1')).save(f'{H0}/tx/sk_isin.png')
if __name__=='__main__':
    for f in(resim1,resim2,yol,kopru,bez,stand,kara,hale,isin): f()
    L=['sk_resim1','sk_resim2','sk_yol','sk_kopru','sk_bez','sk_stand','sk_kara']; o=Image.new('RGB',(1800,1240),(120,120,124)); x=y=h=0
    for n in L:
        a=Image.open(f'{H0}/tx/{n}.png').convert('RGBA'); a.thumbnail((640,420))
        if x+a.width>1800: x=0; y+=h+8; h=0
        o.paste(a,(x,y),a); x+=a.width+8; h=max(h,a.height)
    o.save('doku.png')
