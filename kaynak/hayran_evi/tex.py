# -*- coding: utf-8 -*-
"""pictures of the fan room"""
import sys,os,numpy as np,cv2; H=os.path.dirname(os.path.abspath(__file__)); S='CALISMA/'; sys.path[:0]=[S+'city',S+'ui',S]
from PIL import Image,ImageDraw,ImageFilter,ImageChops,ImageEnhance
from kit import T,tmask,vgrad,noise,grow,grad,CYAN,VIO,PUR
D='KULLANICI/Desktop/topal/'; O=H+'/tx/'; GOLD=(255,196,70); INK=(16,10,28); WH=(255,255,255)
def save(n,im): im.save(O+n+'.png'); return im
def arr(a): return Image.fromarray(np.clip(a,0,255).astype('u1'))
def glow(im,m,c,r,k=1.):
    """light around a mask"""
    b=np.array(m.filter(ImageFilter.GaussianBlur(r))).astype('f4')/255*k; a=np.array(im.convert('RGB')).astype('f4'); return arr(a+b[...,None]*np.array(c,'f4'))
def neon(im,s,box,f,c,core=WH,w=5):
    """a word as a glowing tube"""
    W,Hh=im.size; m=Image.new('L',(W,Hh)); q=Image.new('RGB',(W,Hh)); T(q,box,s,f,c=WH); m=q.convert('L'); e=ImageChops.subtract(grow(m,w),m.filter(ImageFilter.MinFilter(3))) if w else m
    im=glow(im,m,c,26,.9); im=glow(im,m,c,9,.9); im.paste(Image.new('RGB',(W,Hh),tuple(c)),(0,0),grow(m,max(1,w//2))); im.paste(Image.new('RGB',(W,Hh),tuple(core)),(0,0),m); return im
# ---- palette of plain colours: 8 x 8 cells
PAL=dict(black=(14,12,18),dark=(30,26,38),grey=(82,78,92),lgrey=(150,146,160),white=(238,236,244),vdark=(38,20,66),violet=(92,40,168),vbright=(176,66,232),cdark=(16,62,84),cyan=(48,168,200),cbright=(120,236,255),gdark=(120,78,22),gold=(224,164,52),gbright=(255,222,120),wood=(92,58,40),wdark=(52,32,28),red=(206,36,44),rdark=(110,18,28),orange=(246,128,36),yellow=(252,214,60),green=(70,196,96),blue=(48,92,220),pink=(244,96,176),steel=(124,130,146),skin=(214,160,124),cream=(236,222,196))
def pal():
    im=Image.new('RGB',(128,128),(128,128,128)); d=ImageDraw.Draw(im)
    for i,(n,c) in enumerate(PAL.items()): x,y=i%8*16,i//8*16; d.rectangle([x,y,x+15,y+15],fill=c)
    save('tev_renk',im)
def floor():
    W=512; o=np.zeros((W,W,3),'f4'); r=np.random.default_rng(3); ph=64; n=noise(W,W,5,2); g=cv2.resize(noise(64,W,24,5),(W,W)).T      # grain along the plank
    for k in range(W//ph):
        off=int(r.integers(0,W)); xs=[off%W,(off+W//2+int(r.integers(-50,50)))%W]; 
        base=np.array([86,56,44],'f4')*(1+r.normal(0,.10)); o[k*ph:(k+1)*ph]=base
        seg=np.arange(W); t=((seg-xs[0])%W)<((xs[1]-xs[0])%W); o[k*ph:(k+1)*ph,t]*=1+r.normal(0,.09)
        o[k*ph:k*ph+3]*=.45; o[k*ph+3:k*ph+5]*=1.18
        for x in xs: o[k*ph:(k+1)*ph,x:x+3]*=.5
    gr=cv2.resize(r.normal(0,1,(W//2,10)).astype('f4'),(W,W),interpolation=cv2.INTER_CUBIC); o*=1+.07*gr[...,None]+.035*n[...,None]; save('tev_zemin',arr(o*1.18))
def wall():
    W=512; a=np.array(vgrad(W,W,(66,36,118),(54,28,100))).astype('f4'); a*=1+.03*noise(W,W,30,7)[...,None]; im=arr(a); d=ImageDraw.Draw(im,'RGBA')
    for x in range(0,W,64): d.rectangle([x,0,x+31,W],fill=(84,48,146,70))
    m=tmask('t','gta').resize((44,44),Image.LANCZOS)
    for j in range(4):
        for i in range(4): x=i*128+(64 if j&1 else 0)+10; y=j*128+42; q=Image.new('L',(W,W)); [q.paste(m,((x+s)%W if (x+s)<W else x+s-W,y)) for s in(0,)]; im.paste(Image.new('RGB',(W,W),(112,70,184)),(0,0),q.point(lambda v:v*110//255))
    save('tev_duvar',im)
def wain():
    W,Hh=256,256; im=vgrad(W,Hh,(58,36,34),(44,26,28)); a=np.array(im).astype('f4')*(1+.05*cv2.resize(np.random.default_rng(5).normal(0,1,(6,W//2)).astype('f4'),(W,Hh),interpolation=cv2.INTER_CUBIC)[...,None]); im=arr(a); d=ImageDraw.Draw(im,'RGBA')
    d.rectangle([0,0,W,16],fill=(104,66,52,255)); d.rectangle([0,16,W,21],fill=(18,8,12,200)); d.rectangle([0,Hh-30,W,Hh],fill=(72,44,40,255)); d.rectangle([0,Hh-34,W,Hh-30],fill=(16,8,10,220))
    for x in(0,128): d.rectangle([x+14,38,x+113,Hh-50],outline=(16,8,12,230),width=5); d.rectangle([x+19,43,x+108,Hh-55],outline=(112,70,58,210),width=3)
    save('tev_lambri',im)
def ceil():
    W=256; im=Image.new('RGB',(W,W),(38,30,56)); a=np.array(im).astype('f4')*(1+.05*noise(W,W,60,9)[...,None]); im=arr(a); d=ImageDraw.Draw(im,'RGBA')
    for k in(0,128): d.rectangle([k,0,k+5,W],fill=(20,14,32,255)); d.rectangle([0,k,W,k+5],fill=(20,14,32,255)); d.rectangle([k+6,0,k+8,W],fill=(66,54,92,160)); d.rectangle([0,k+6,W,k+8],fill=(66,54,92,160))
    save('tev_tavan',im)
def maskcut(sz):
    """the channel's logo (dog with the wrestling mask), as it already stands on the loading screens"""
    s=Image.open(D+'topal_yukleme_ekranlari.png').convert('RGB'); c=s.crop((960,2160,1920,2700)).crop((400,30,950,530)); return c.resize(sz,Image.LANCZOS)
def rug():
    W=512; im=Image.new('RGBA',(W,W),(60,28,112,255)); d=ImageDraw.Draw(im)
    for r,c in((255,(24,12,44)),(246,(176,66,232)),(236,(24,12,44)),(228,(72,214,240)),(221,(52,24,98)),(160,(40,18,76))): d.ellipse([256-r,256-r,256+r,256+r],fill=c+(255,))
    for k in range(24): a=k*np.pi/12; x,y=256+190*np.cos(a),256+190*np.sin(a); s=9 if k&1 else 14; d.polygon([(x+s*np.cos(a+t),y+s*np.sin(a+t)) for t in(0,np.pi/2,np.pi,3*np.pi/2)],fill=((255,196,70) if k&1 else (72,214,240))+(255,))
    rgb=im.convert('RGB'); T(rgb,(112,196,400,316),'topal','gta',c='cv',st=(7,INK)); a=np.array(rgb).astype('f4'); r=np.random.default_rng(1); a*=1+r.normal(0,.06,(W,W,1)); save('tev_hali',arr(a))
def posters():
    s=Image.open(D+'topal_yukleme_ekranlari.png').convert('RGB'); w,h=960,540; P=[(0,0,430),(1,0,600),(2,0,640),(0,1,650),(1,2,480),(0,2,520),(0,3,625),(1,3,600),(2,3,560),(0,4,640),(2,1,560),(1,1,520)]
    at=Image.new('RGB',(1024,1024)); NAMES=['EFSANE','NİŞANCI','TOPAL','DÜŞÜNÜR','İKİ TEKER','BMX','GECE','KESKİN GÖZ','PUSUDA','FİRARİ','MOR ARABA','SAHİLDE']
    for k,(cx,cy,x) in enumerate(P[:8]):
        c=s.crop((cx*w,cy*h,cx*w+w,cy*h+h)); hw=180; x=min(max(x,hw),w-hw); c=c.crop((x-hw,0,x+hw,540)).resize((256,384),Image.LANCZOS); p=Image.new('RGB',(256,512),INK); p.paste(c,(0,0)); p.paste(grad((256,6),CYAN,VIO),(0,384))
        T(p,(16,402,240,462),NAMES[k],'impact.ttf',c=WH,st=(3,(40,16,74))); T(p,(40,472,216,498),'SAN ANDREAS','impact.ttf',c=(170,140,220)); at.paste(p,(k%4*256,k//4*512))
    save('tev_poster',at)
def signs():
    """atlas of lit signs 1024 x 1024 (rows)"""
    W=1024; im=Image.new('RGB',(W,W),(12,6,24)); R={}
    def row(n,y,h,s,f,c,x0=0,x1=W,w=3,bg=(20,10,40)):
        p=Image.new('RGB',(x1-x0,h),bg); p=neon(p,s,(int(h*.35),int(h*.2),x1-x0-int(h*.35),int(h*.8)),f,c,w=w); d=ImageDraw.Draw(p); d.rectangle([3,3,x1-x0-4,h-4],outline=tuple(c),width=3); im.paste(p,(x0,y)); R[n]=(x0,y,x1-x0,h)
    row('dukkan',0,150,'PUAN DÜKKÂNI','impact.ttf',CYAN); row('cark',150,118,'ŞANS ÇARKI','impact.ttf',GOLD,0,512); row('yumruk',150,118,'YUMRUK MAKİNESİ','impact.ttf',(255,70,70),512,1024)
    row('pano',268,118,'EK GÖREV PANOSU','impact.ttf',(90,255,130),0,512); row('muzik',268,118,'MÜZİK KUTUSU','impact.ttf',VIO,512,1024); row('cikis',386,90,'ÇIKIŞ','impact.ttf',(90,255,130),0,256); row('dans',386,90,'DANS PİSTİ','impact.ttf',(255,90,200),256,640); row('dolap',386,90,'FİGÜR KOLEKSİYONU','impact.ttf',CYAN,640,1024)
    row('kapi',476,170,'TOPAL HAYRAN EVİ','impact.ttf',VIO)
    p=Image.new('RGB',(512,200),(26,16,10)); T(p,(40,30,472,120),'topal','gta',c=((255,236,160),(214,140,40))); T(p,(70,130,442,172),"GROVE STREET'İN GURURU",'impact.ttf',c=(255,222,130)); ImageDraw.Draw(p).rectangle([6,6,505,193],outline=(224,164,52),width=5); im.paste(p,(0,646)); R['plaket']=(0,646,512,200)
    p=Image.new('RGB',(512,200),(30,12,52)); q=ImageDraw.Draw(p); q.rectangle([8,8,503,191],outline=CYAN,width=5); T(p,(40,26,472,104),'HOŞ GELDİN','impact.ttf',c='cv'); T(p,(60,122,452,168),'AYAKKABIYLA GİRİLİR','impact.ttf',c=WH); im.paste(p,(512,646)); R['paspas']=(512,646,512,200)
    # price labels under the things on the wall
    for k,(a,b) in enumerate([('MİNİGUN','75'),('ROKETATAR','60'),('JETPACK','100'),('ZIRH','100'),('CAN','60'),('CEPHANE','15'),('ARAÇ','50'),('USTALIK','90')]):
        p=Image.new('RGB',(256,89),(18,10,34)); T(p,(10,8,246,46),a,'impact.ttf',c=WH); T(p,(20,50,236,82),b+' PUAN','impact.ttf',c=GOLD); ImageDraw.Draw(p).rectangle([2,2,253,86],outline=VIO,width=3); x,y=k%4*256,846+k//4*89; im.paste(p,(x,y)); R['f%d'%k]=(x,y,256,89)
    save('tev_tabela',im); import json; json.dump(R,open(H+'/signs.json','w'))
def signs2():
    """signs of the wardrobe room, 1024 x 512"""
    im=Image.new('RGB',(1024,512),(12,6,24)); L=[('GROVE','KAPÜŞONLUSU',150,(90,220,120)),('ADANA','FORMASI',180,(255,150,60)),('SULTAN','PİLOTU',230,CYAN),('GECE','TAKIMI',270,VIO),('MASKELİ','EFSANE',350,GOLD)]
    p=Image.new('RGB',(1024,150),(20,10,40)); p=neon(p,'GARDIROP',(40,28,984,122),'impact.ttf',VIO); ImageDraw.Draw(p).rectangle([3,3,1020,146],outline=tuple(VIO),width=3); im.paste(p,(0,0))
    for k,(a,b,c,f) in enumerate(L):
        p=Image.new('RGB',(204,150),(18,10,34)); T(p,(10,8,194,50),a,'impact.ttf',c=WH); T(p,(10,54,194,92),b,'impact.ttf',c=f); T(p,(24,102,180,138),str(c)+' PUAN','impact.ttf',c=GOLD); ImageDraw.Draw(p).rectangle([2,2,201,147],outline=tuple(f),width=3); im.paste(p,(k*205,154))
    p=Image.new('RGB',(512,200),(26,8,16)); T(p,(40,22,472,100),'KİLİTLİ','impact.ttf',c=(255,80,90)); T(p,(40,112,472,146),'BODY HARVEST GÖREVİNDEN','impact.ttf',c=WH); T(p,(120,152,392,184),'SONRA AÇILIR','impact.ttf',c=WH); ImageDraw.Draw(p).rectangle([4,4,507,195],outline=(255,80,90),width=5); im.paste(p,(0,308))
    p=Image.new('RGB',(512,200),(20,10,40)); T(p,(30,40,482,150),'topal','gta',c='cv'); im.paste(p,(512,308)); save('tev_tabel2',im)
def neonsign():
    """the big TOPAL on the back wall: drawn over black, the dark part is see-through"""
    im=Image.new('RGB',(1024,256),(0,0,0)); m=Image.new('RGB',(1024,256)); T(m,(90,46,934,210),'topal','gta',c=WH); m=m.convert('L'); out=ImageChops.subtract(grow(m,9),grow(m,3)); g=np.array(grad((1024,256),CYAN,VIO)).astype('f4')
    a=np.zeros((256,1024,3),'f4')
    for r,k in((30,.75),(12,.8),(4,.6)): a+=g*(np.array(out.filter(ImageFilter.GaussianBlur(r))).astype('f4')/255*k*1.6)[...,None]
    a+=g*(np.array(m).astype('f4')/255*.45)[...,None]; o_=np.array(out).astype('f4')/255; a=a*(1-o_[...,None])+(g*.35+255*.65)*o_[...,None]; a=np.clip(a,0,255); al=np.clip(a.max(2)*1.15,0,255); rgb=a/np.maximum(al[...,None]/255,.05); save('tev_neon',Image.fromarray(np.dstack([np.clip(rgb,0,255),al]).astype('u1'),'RGBA'))
def wheel():
    """10 fields, the first one centred at the top, then clockwise"""
    W=512; im=Image.new('RGB',(W,W),(24,12,44)); d=ImageDraw.Draw(im); L=[('+25',(255,196,70)),('BOŞ',(44,36,64)),('+5',(72,160,220)),('ZIRH',(92,40,168)),('+10',(60,180,96)),('BOŞ',(44,36,64)),('+5',(72,160,220)),('CAN',(206,36,60)),('+15',(246,128,36)),('CEPHANE',(150,50,200))]
    for k,(t,c) in enumerate(L):
        a=-90+k*36; d.pieslice([6,6,W-7,W-7],a-18,a+18,fill=c,outline=(16,8,28),width=4)
    for k,(t,c) in enumerate(L):
        p=Image.new('RGBA',(W,W),(0,0,0,0)); T(p,(206,30,306,84) if len(t)<5 else (200,34,312,74),t,'impact.ttf',c=(INK if k==0 else WH),st=None if k==0 else (2,INK)); p=p.rotate(-k*36,Image.BICUBIC,center=(W/2-.5,W/2-.5)); im.paste(p,(0,0),p)
    d.ellipse([256-62,256-62,256+62,256+62],fill=(16,8,28)); d.ellipse([256-54,256-54,256+54,256+54],fill=(224,164,52)); d.ellipse([256-46,256-46,256+46,256+46],fill=(40,18,76)); T(im,(220,236,292,276),'topal','gta',c='cv'); d.ellipse([3,3,W-4,W-4],outline=(224,164,52),width=9); save('tev_cark',im)
def tile():
    W=64; y,x=np.mgrid[0:W,0:W]; r=np.hypot(x-31.5,y-31.5)/40; a=np.clip(1.05-r*.55,0,1)*255; b=np.minimum(np.minimum(x,63-x),np.minimum(y,63-y)); a=np.where(b<3,22,a); save('tev_karo',arr(np.repeat(a[...,None],3,2)))
def arcade():
    W=512; im=Image.new('RGB',(W,W),INK); d=ImageDraw.Draw(im)
    p=vgrad(256,512,(96,36,176),(20,12,48)).convert('RGB'); q=ImageDraw.Draw(p)
    for k in range(9): q.polygon([(0,70+k*56),(256,-30+k*56),(256,-12+k*56),(0,88+k*56)],fill=(72,214,240) if k%2 else (140,60,214))
    m=maskcut((236,214)); p.paste(m,(10,120)); q.rectangle([8,118,247,335],outline=CYAN,width=4); T(p,(16,360,240,430),'topal','gta',c='cv',st=(4,INK)); im.paste(p,(0,0))          # side
    g=Image.new('RGB',(256,192),(10,8,34)); r=np.random.default_rng(4); q=ImageDraw.Draw(g)                                  # screen: a small pixel game
    for _ in range(60): q.point((int(r.integers(0,256)),int(r.integers(0,120))),fill=(200,200,255))
    for j in range(3):
        for i in range(7): x,y=22+i*31,34+j*24; c=[(255,90,120),(90,255,130),(72,214,240)][j]; [q.rectangle([x+a*3,y+b*3,x+a*3+2,y+b*3+2],fill=c) for b,row in enumerate(['0100010','0111110','1101011','1111111','0101010']) for a,v in enumerate(row) if v=='1']
    q.rectangle([118,160,142,168],fill=(176,66,232)); q.rectangle([127,152,133,160],fill=(176,66,232)); q.rectangle([129,118,131,134],fill=WH); T(g,(6,4,120,20),'PUAN 04200','impact.ttf',c=WH,al='l'); im.paste(g,(256,0))
    t=Image.new('RGB',(256,80),(30,12,60)); t=neon(t,'TOPAL SALDIRIYOR',(12,16,244,64),'impact.ttf',GOLD,w=2); im.paste(t,(256,192))            # top sign
    c=Image.new('RGB',(256,120),(26,20,36)); q=ImageDraw.Draw(c); q.ellipse([40,44,76,80],fill=(12,10,16)); q.ellipse([46,36,70,60],fill=(206,36,44))
    for k,cc in enumerate([(252,214,60),(70,196,96),(48,92,220),(244,96,176)]): q.ellipse([118+k*32,40+(k&1)*16,142+k*32,64+(k&1)*16],fill=cc,outline=(12,10,16),width=3)
    im.paste(c,(256,272)); f=vgrad(256,120,(40,20,78),(18,10,34)); q=ImageDraw.Draw(f); q.rectangle([96,24,160,96],fill=(60,58,70)); q.rectangle([108,36,114,60],fill=(255,60,60)); q.rectangle([140,36,146,60],fill=(255,60,60)); im.paste(f,(256,392)); save('tev_atari',im)
def tv():
    s=Image.open(D+'topal_yukleme_ekranlari.png').convert('RGB'); c=s.crop((960,1080,1920,1620)).resize((512,288),Image.LANCZOS); im=Image.new('RGB',(512,512),(8,6,14)); im.paste(c,(0,0))
    b=Image.new('RGB',(512,224),(176,128,84)); a=np.array(b).astype('f4'); r=np.random.default_rng(2); a*=1+r.normal(0,.10,(224,512,1)); a*=1+.06*noise(512,224,40,3)[...,None]; b=arr(a); d=ImageDraw.Draw(b)      # cork board with notes
    N=[(16,16,(255,244,170),'5 PİZZA TOPLA','+5'),(138,26,(190,240,255),'KONİ DEVİR','+5'),(262,12,(255,200,225),'DRİFT YAP','+6'),(386,24,(200,255,205),'RAMPADAN UÇ','+8'),(40,124,(255,214,170),'KUYRUĞU ATLAT','+10'),(178,120,(255,244,170),'MAKAS AT','+8'),(318,122,(216,200,255),'YARIŞ','+12')]
    for x,y,c,t,v in N:
        p=Image.new('RGBA',(108,86),c+(255,)); T(p,(6,12,102,42),t,'comicbd.ttf',c=(40,30,60)); T(p,(22,46,86,80),v,'impact.ttf',c=(150,30,160)); p=p.rotate((hash(t)%9)-4 if 0 else ((x*7+y)%9)-4,Image.BICUBIC,expand=True); b.paste(Image.new('RGB',p.size,(96,66,40)),(x+3,y+4),p.getchannel('A').point(lambda v:v*120//255)); b.paste(p,(x,y),p); d.ellipse([x+50,y+2,x+60,y+12],fill=(206,36,44))
    im.paste(b,(0,288)); save('tev_ekran',im)
def door():
    W,Hh=256,512; im=vgrad(W,Hh,(84,50,40),(62,36,32)); a=np.array(im).astype('f4')*(1+.05*cv2.resize(np.random.default_rng(8).normal(0,1,(8,W//2)).astype('f4'),(W,Hh),interpolation=cv2.INTER_CUBIC)[...,None]); im=arr(a); d=ImageDraw.Draw(im)
    for b in((34,34,118,200),(138,34,222,200),(34,236,118,470),(138,236,222,470)): d.rectangle(b,outline=(26,14,14),width=6); d.rectangle([b[0]+6,b[1]+6,b[2]-6,b[3]-6],outline=(130,84,66),width=3)
    d.ellipse([222,250,242,270],fill=(224,164,52)); d.ellipse([226,252,234,260],fill=(255,236,170)); save('tev_kapi',im)
def juke():
    W=256; im=vgrad(W,512,(70,24,120),(22,10,42)); d=ImageDraw.Draw(im)
    for r,c in((122,(255,196,70)),(112,(255,90,160)),(100,(72,214,240)),(88,(20,10,38))): d.pieslice([128-r,128-r,128+r,128+r],180,360,fill=c); d.rectangle([128-r,128,128+r,330],fill=c)
    d.rectangle([52,120,204,230],fill=(14,8,26)); T(im,(58,132,198,176),'topal fm','gta',c='cv'); 
    for k in range(5): d.rectangle([62,184+k*9,62+[120,86,104,70,96][k],189+k*9],fill=[CYAN,VIO,GOLD,(90,255,130),(255,90,200)][k])
    for k in range(6): d.ellipse([60+k*23,246,74+k*23,260],fill=[(255,90,90),(255,196,70),(90,255,130),(72,214,240),(176,66,232),WH][k])
    for k in range(14): d.rectangle([40,348+k*11,216,352+k*11],fill=(150,96,40) if k&1 else (224,164,52))
    save('tev_kutu',im)
def gold():
    W=64; y=np.linspace(0,1,W); c=np.interp(y,[0,.28,.5,.58,.8,1],[1.,.82,.5,.92,.6,.42]); a=np.array([255,200,84],'f4')[None,None]*c[:,None,None].repeat(W,1); save('tev_altin',arr(a))
def ball():
    r=np.random.default_rng(6); a=np.zeros((64,64,3),'f4')
    for j in range(16):
        for i in range(16): v=r.random(); c=np.array([210,214,232])*(.25+.75*v) if v<.8 else np.array([[255,255,255],[120,236,255],[220,140,255],[255,230,150]][int(r.integers(0,4))]); a[j*4:j*4+4,i*4:i*4+4]=c
    save('tev_top',arr(a))
def strip():
    im=grad((256,16),CYAN,VIO).convert('RGB'); a=np.array(im).astype('f4'); a=np.concatenate([a,a[:,::-1]],1); save('tev_serit',arr(a*.55+115).resize((256,16)))
if __name__=='__main__':
    for f in(pal,floor,wall,wain,ceil,rug,posters,signs,neonsign,wheel,tile,arcade,tv,door,juke,gold,ball,strip): f()
    L=sorted(os.listdir(O)); o=Image.new('RGB',(1600,1180),(90,90,90)); x=y=h=0
    for f in L:
        if not f.startswith('tev_'): continue
        i=Image.open(O+f).convert('RGBA'); i.thumbnail((390,390) if i.width>500 else (190,190)); 
        if x+i.width>1600: x=0; y+=h+6; h=0
        o.paste(i,(x,y),i); x+=i.width+6; h=max(h,i.height)
    o.save('tex_sheet.png')
