# -*- coding: utf-8 -*-
"""pictures of the new house"""
import sys; sys.path[:0]=['../evf']; import tex as X; from tex import *; import json,cv2
import os; H=os.path.dirname(os.path.abspath(__file__)); X.O=H+'/tx/'; save=X.save
def tn(w,h,o,s): n=noise(w,h,o,s); return n
def sm(a,k): m=min(a.shape[0]//2,int(k*4)+1); return cv2.GaussianBlur(np.pad(a.astype('f4'),m,mode='wrap'),(0,0),k)[m:-m,m:-m]
R=np.random.default_rng(11)
def siva():
    W=256; a=np.full((W,W,3),(226,222,214),'f4'); a+=sm(R.normal(0,1,(W,W)),1.2)[...,None]*14+sm(R.normal(0,1,(W,W)),18)[...,None]*90; a[:2]*=.9; a[:,:2]*=.93; save('cje_siva',arr(a))
def tas():
    W=512; a=np.zeros((W,W,3),'f4')+22; y=0
    while y<W:
        h=int(R.choice([24,32,40])); h=min(h,W-y); h=W-y if W-y-h<20 else h; x0=int(R.integers(0,60)); x=x0
        while x<W+x0:
            w=int(R.integers(60,170)); w=W+x0-x if W+x0-x-w<50 else w; c=np.array([74,72,80],'f4')*(1+R.normal(0,.16))+R.normal(0,3,3); xs=np.arange(x+2,x+w-1)%W; a[y+2:y+h-1,xs]=c; a[y+2:y+4,xs]*=1.35; a[y+h-3:y+h-1,xs]*=.7; x+=w
        y+=h
    a*=1+sm(R.normal(0,1,(W,W)),1)[...,None]*.35; save('cje_tas',arr(a))
def ahsap():
    W=512; a=np.zeros((W,W,3),'f4'); n=16; p=W//n
    for k in range(n):
        g=cv2.resize(R.normal(0,1,(9,p)).astype('f4'),(p,W),interpolation=cv2.INTER_CUBIC); g2=cv2.resize(R.normal(0,1,(60,p*2)).astype('f4'),(p,W)); c=np.array([158,98,56],'f4')*(1+R.normal(0,.10)); q=c*(1+.07*g[...,None]+.05*g2[...,None]); q[:,:2]*=.28; q[:,2:4]*=.6; q[:,4:6]*=1.18; q[:,-3:]*=.55; a[:,k*p:(k+1)*p]=q
    save('cje_ahsap',arr(a))
def deck():
    W=512; a=np.zeros((W,W,3),'f4'); n=8; p=W//n
    for k in range(n):
        g=cv2.resize(R.normal(0,1,(p,10)).astype('f4'),(W,p),interpolation=cv2.INTER_CUBIC); c=np.array([134,100,74],'f4')*(1+R.normal(0,.09)); q=c*(1+.06*g[...,None]); j=int(R.integers(0,W)); q[:,j:j+3]*=.45; q[:3]*=.4; q[3:5]*=1.12
        for z in(8,-10): q[p//4:p//4+3,(j+z)%W]=60; q[3*p//4:3*p//4+3,(j+z)%W]=60
        a[k*p:(k+1)*p]=q
    save('cje_deck',arr(a))
def beton():
    W=256; a=np.full((W,W,3),(132,130,134),'f4'); a+=sm(R.normal(0,1,(W,W)),1)[...,None]*16+sm(R.normal(0,1,(W,W)),22)[...,None]*110; a[:3]*=.72; a[:,:3]*=.72; save('cje_beton',arr(a))
def cit():
    W=256; a=np.zeros((W,W,3),'f4')+(18,34,16)
    for _ in range(2600):
        x,y=R.integers(0,W,2); r=int(R.integers(3,7)); c=np.array([58,104,44],'f4')*(.55+.8*R.random())+(R.random()*14,0,0); 
        for dx in(-W,0,W):
            for dy in(-W,0,W): cv2.ellipse(a,(int(x+dx),int(y+dy)),(r,max(2,r//2)),float(R.random()*180),0,360,tuple(map(float,c)),-1)
    save('cje_cit',arr(a))
def su():
    W=256; g=np.zeros((W,W),'f4'); yy,xx=np.mgrid[0:W,0:W]; P=R.integers(0,W,(26,2)); d=np.sort(np.stack([np.hypot((xx-p[0]+W/2)%W-W/2,(yy-p[1]+W/2)%W-W/2) for p in P]),0); e=np.exp(-(d[1]-d[0])/5); a=np.zeros((W,W,3),'f4')+(40,150,190); a+=e[...,None]*(120,90,60); save('cje_su',arr(a))
def cam():
    """1024x512: what is behind the glass. rooms with lamps, drawn once; sky reflection on top"""
    im=Image.new('RGB',(1024,512)); d=ImageDraw.Draw(im); C={}
    def room(n,box,wall,floor_,f):
        x0,y0,x1,y1=box; w,h=x1-x0,y1-y0; p=Image.new('RGB',(w,h),wall); q=ImageDraw.Draw(p); q.rectangle([0,int(h*.80),w,h],fill=floor_); q.rectangle([0,0,w,int(h*.07)],fill=tuple(int(c*1.12) for c in wall)); f(p,q,w,h); a=np.array(p).astype('f4'); yy,xx=np.mgrid[0:h,0:w]; sh=np.zeros((h,w),'f4')
        for lx in(.22,.5,.78): sh+=np.exp(-(((xx/w-lx)/.17)**2+((yy/h-.12)/.45)**2))*.55
        a*=(.50+sh)[...,None]; b=((xx+yy*.6)%(w*.72))/(w*.72); rf=np.clip(1-abs(b-.5)*7,0,1)*.10; a=a*(1-rf[...,None])+np.array((190,215,240))*rf[...,None]; p=arr(a).filter(ImageFilter.GaussianBlur(.9)); im.paste(p,(x0,y0)); C[n]=(x0,y0,w,h)
    def curt(q,w,h,c,k=.13):
        for s in(0,1):
            for i in range(9): x=int((i/9*k if not s else 1-k+i/9*k)*w); q.rectangle([x,0,x+int(w*k/9)+1,h],fill=tuple(int(v*(.72+.28*(i%2))) for v in c))
    def salon(p,q,w,h):
        q.rectangle([w*.30,h*.24,w*.56,h*.50],fill=(18,14,28)); q.rectangle([w*.31,h*.255,w*.55,h*.485],fill=(70,40,150)); T(p,(int(w*.34),int(h*.31),int(w*.52),int(h*.43)),'topal','gta',c='cv'); q.rectangle([w*.24,h*.62,w*.62,h*.84],fill=(92,46,150)); q.rectangle([w*.24,h*.54,w*.62,h*.66],fill=(112,58,176)); [q.rectangle([w*x,h*.56,w*(x+.07),h*.65],fill=c) for x,c in((.27,(240,190,80)),(.52,(230,230,235)))]
        q.line([w*.74,h*.30,w*.74,h*.82],fill=(40,34,38),width=4); q.polygon([(w*.69,h*.40),(w*.79,h*.40),(w*.765,h*.27),(w*.715,h*.27)],fill=(255,232,176)); [q.ellipse([w*(.85+.02*(i%3))-9,h*(.45+.05*i),w*(.89+.02*(i%2))+9,h*(.53+.05*i)],fill=(48,96+8*i,50)) for i in range(5)]; q.rectangle([w*.85,h*.74,w*.91,h*.84],fill=(200,196,190)); curt(q,w,h,(214,206,196),.10)
    def oda(p,q,w,h):
        q.rectangle([w*.24,h*.60,w*.76,h*.88],fill=(226,224,232)); q.rectangle([w*.24,h*.40,w*.76,h*.62],fill=(70,48,40)); q.rectangle([w*.24,h*.70,w*.76,h*.88],fill=(96,52,166)); [q.rectangle([w*x,h*.54,w*(x+.17),h*.65],fill=(246,244,248)) for x in(.30,.53)]; [q.polygon([(w*(x-.05),h*.50),(w*(x+.05),h*.50),(w*(x+.03),h*.40),(w*(x-.03),h*.40)],fill=(255,226,166)) for x in(.17,.83)]; q.rectangle([w*.42,h*.14,w*.58,h*.32],fill=(224,164,52)); q.rectangle([w*.435,h*.155,w*.565,h*.305],fill=(30,20,50)); curt(q,w,h,(150,126,190),.14)
    def mut(p,q,w,h):
        q.rectangle([0,h*.12,w,h*.36],fill=(238,236,238)); [q.line([w*i/6,h*.12,w*i/6,h*.36],fill=(170,168,176),width=3) for i in range(7)]; q.rectangle([0,h*.36,w,h*.56],fill=(180,160,140)); q.rectangle([0,h*.56,w,h*.60],fill=(40,38,44)); q.rectangle([0,h*.60,w,h*.88],fill=(120,76,46)); [q.line([w*i/5,h*.60,w*i/5,h*.88],fill=(70,42,26),width=3) for i in range(6)]; [q.ellipse([w*x-10,h*.17,w*x+10,h*.24],fill=(255,240,200)) for x in(.3,.5,.7)]
    room('salon',(0,0,1024,280),(150,122,104),(104,74,54),salon); room('oda',(0,284,480,512),(120,104,136),(96,72,60),oda); room('mutfak',(484,284,860,512),(200,190,178),(96,72,60),mut)
    room('koridor',(864,284,1024,512),(170,140,116),(96,72,60),lambda p,q,w,h:(q.rectangle([w*.3,h*.25,w*.7,h*.5],fill=(224,164,52)),q.rectangle([w*.34,h*.27,w*.66,h*.48],fill=(40,24,70)))); save('cje_cam',im); json.dump(C,open(H+'/cam.json','w'))
def tabela():
    im=Image.new('RGB',(512,256),(24,20,30)); p=Image.new('RGB',(512,128),(24,20,30)); p=neon(p,'topal',(60,20,452,108),'gta',VIO,w=4); im.paste(p,(0,0)); p=Image.new('RGB',(256,128),(24,20,30)); T(p,(40,12,216,116),'01','impact.ttf',c=(250,248,252)); im.paste(p,(0,128)); p=Image.new('RGB',(256,128),(20,60,30)); T(p,(16,20,240,66),'GROVE','impact.ttf',c=WH); T(p,(16,70,240,112),'STREET 01','impact.ttf',c=WH); ImageDraw.Draw(p).rectangle([4,4,251,123],outline=WH,width=4); im.paste(p,(256,128)); save('cje_tabela',im)
def tente():
    W=256; a=np.zeros((W,W,3),'f4')
    for k in range(8): a[:,k*32:(k+1)*32]=(236,232,238) if k%2 else (98,50,168)
    a*=1+sm(R.normal(0,1,(W,W)),2)[...,None]*.25; save('cje_tente',arr(a))
def kum():       # upholstery
    W=128; a=np.full((W,W,3),(196,192,200),'f4'); a+=R.normal(0,7,(W,W,1)); a[:4]*=.8; a[:,:4]*=.8; save('cje_kumas',arr(a))
for f in(siva,tas,ahsap,deck,beton,cit,su,cam,tabela,tente,kum): f()
X.pal(); os.replace('tx/tev_renk.png','tx/cje_renk.png')
W=1024; o=Image.new('RGB',(1536,1024)); L=['siva','tas','ahsap','deck','beton','cit','su','tente']; [o.paste(Image.open(f'tx/cje_{n}.png').convert('RGB').resize((384,256)),(i%4*384,i//4*256)) for i,n in enumerate(L)]; o.paste(Image.open('tx/cje_cam.png'),(0,512)); o.paste(Image.open('tx/cje_tabela.png'),(1024,512)); o.save('rn/doku.png')
