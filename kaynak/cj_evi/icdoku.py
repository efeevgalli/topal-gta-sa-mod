# -*- coding: utf-8 -*-
"""pictures of the rooms"""
import re,math; s=open('doku.py',encoding='utf8').read(); exec(s[:s.index('def siva')]); R=np.random.default_rng(5)
def wall(n,c,W=256): a=np.full((W,W,3),c,'f4'); a+=sm(R.normal(0,1,(W,W)),1.1)[...,None]*9+sm(R.normal(0,1,(W,W)),16)[...,None]*50; save(n,arr(a))
wall('cji_duvar',(222,214,204)); wall('cji_mor',(118,98,146)); wall('cji_tavan',(236,234,232),128)
def parke():
    W=512; a=np.zeros((W,W,3),'f4'); n=6; e=np.linspace(0,W,n+1).round().astype(int)
    for k in range(n):
        p=e[k+1]-e[k]; x0=int(R.integers(0,W)); ws=[W//2,W-W//2] if k%2 else [int(W*.4),W-int(W*.4)]
        for w in ws:
            g=cv2.resize(R.normal(0,1,(p,7)).astype('f4'),(w,p),interpolation=cv2.INTER_CUBIC); g2=cv2.resize(R.normal(0,1,(p*2,24)).astype('f4'),(w,p)); q=np.array([176,136,98],'f4')*(1+R.normal(0,.055))*(1+.045*g[...,None]+.03*g2[...,None]); q[:2]*=.55; q[2:4]*=1.06; q[:,:2]*=.55; a[e[k]:e[k+1],(x0+np.arange(w))%W]=q; x0+=w
    save('cji_parke',arr(a))
def hali(): W=128; a=np.full((W,W,3),(92,86,100),'f4'); a+=R.normal(0,11,(W,W,1))+sm(R.normal(0,1,(W,W)),3)[...,None]*40; save('cji_hali',arr(a))
def mermer():
    W=512; a=np.full((W,W,3),(226,224,226),'f4'); yy,xx=np.mgrid[0:W,0:W]/W; n1=sm(R.normal(0,1,(W,W)),30); n1/=n1.std(); n2=sm(R.normal(0,1,(W,W)),9); n2/=n2.std()
    for f,g,t in((1,1,.03),(2,-1,.02),(1,-2,.018)): v=np.abs(((xx*f+yy*g+.10*n1+.025*n2)%1)-.5); a-=(np.exp(-v/t)*np.clip(.6+.5*n1,0,1.2))[...,None]*(66,64,58)
    m=np.ones((W,W),'f4')
    for k in(0,256): m[k:k+3]=.70; m[:,k:k+3]=.70
    save('cji_mermer',arr(a*m[...,None])); save('cji_tezgah',arr(cv2.resize(a,(256,256),interpolation=cv2.INTER_AREA)))
def fayans():
    W=256; a=np.zeros((W,W,3),'f4')+150
    for r in range(8):
        for c in range(-1,4):
            x0=c*64+(32 if r%2 else 0); k=(228,226,232)*np.array(1+R.normal(0,.03)); xs=np.arange(x0+1,x0+63)%W; y=r*32; a[y+1:y+31,xs]=k; a[y+1:y+4,xs]*=1.08; a[y+27:y+31,xs]*=.88
    save('cji_fayans',arr(a))
def pencere():
    """512x256: two windows side by side, evening-free plain day view of the street"""
    W,H_=512,256; im=grad((W,H_),(136,186,236),(232,240,248)); im=im if isinstance(im,Image.Image) else arr(im); d=ImageDraw.Draw(im)
    for x,h,w in((20,70,46),(90,96,30),(300,84,40),(420,110,30),(470,64,40)): d.rectangle([x,200-h,x+w,H_],fill=(176,196,220))
    for x,t in((60,60),(210,92),(350,70),(480,96)):
        d.line([x,H_,x+4,200-t],fill=(120,112,104),width=5); [d.line([x+4,200-t,x+4+34*math.cos(a),200-t+16*math.sin(a)+10],fill=(74,112,66),width=6) for a in np.linspace(0,6.28,10)]
    d.rectangle([0,206,W,H_],fill=(104,140,78)); d.polygon([(120,206),(180,166),(240,206)],fill=(150,92,72)); d.rectangle([130,204,232,236],fill=(224,214,200)); im=im.filter(ImageFilter.GaussianBlur(3)); d=ImageDraw.Draw(im)
    for k in(0,256):
        d.rectangle([k,0,k+255,H_-1],outline=(30,28,34),width=15); d.rectangle([k+122,0,k+134,H_],fill=(30,28,34))
    save('cji_pencere',im)
def perde(): W=128; x=np.arange(W); a=np.full((W,W,3),(206,198,212),'f4')*(.80+.20*np.sin(x/W*2*np.pi*8))[None,:,None]; a+=R.normal(0,4,(W,W,1)); save('cji_perde',arr(a))
def kapi():
    im=Image.new('RGB',(256,512),(104,66,42)); a=np.array(im).astype('f4'); g=cv2.resize(R.normal(0,1,(9,128)).astype('f4'),(256,512),interpolation=cv2.INTER_CUBIC); a*=1+.08*g[...,None]; im=arr(a); d=ImageDraw.Draw(im); d.rectangle([0,0,255,511],outline=(30,24,28),width=9)
    for y in(130,255,380): d.rectangle([12,y,243,y+4],fill=(50,32,24))
    d.rectangle([212,240,222,320],fill=(196,198,210)); d.rectangle([206,268,228,276],fill=(150,152,166)); save('cji_kapi',im)
def kilim():
    W=512; im=Image.new('RGB',(W,W),(214,206,200)); d=ImageDraw.Draw(im); C=[(92,56,150),(66,60,78),(224,170,84),(150,196,204),(236,230,226)]
    for r_,c in((236,1),(196,4),(180,0)): pass
    for x,y,w,h,c in((0,0,230,300,1),(230,0,282,190,0),(0,300,150,212,2),(150,300,200,212,4),(350,190,162,322,3),(230,190,120,110,2)): d.rectangle([x,y,x+w,y+h],fill=C[c])
    d.ellipse([140,120,372,352],fill=(236,230,226)); d.pieslice([140,120,372,352],90,270,fill=(44,36,58)); [d.line([360+i*14,200,360+i*14,500],fill=(236,230,226),width=3) for i in range(11)]; [d.line([10,20+i*16,130,20+i*16],fill=(92,86,106),width=3) for i in range(16)]
    d.rectangle([0,0,W-1,W-1],outline=(44,36,58),width=9); a=np.array(im).astype('f4'); a*=1+R.normal(0,.06,(W,W,1)); save('cji_kilim',arr(a))
def pano():
    """1024x512: 4 posters 0..1023 x 0..383, three family pictures below at 384 (128 high)"""
    im=Image.new('RGB',(1024,512),(24,20,30)); p=Image.open('../evf/tx/tev_poster.png').convert('RGB')
    for i,(cx,cy) in enumerate(((2,0),(0,0),(0,1),(2,1))): im.paste(p.crop((cx*256,cy*512,cx*256+256,cy*512+512)).resize((256,384),Image.LANCZOS),(i*256,0))
    for i,n in enumerate(('ah_picture4','ah_picture2')): q=Image.open(f'tx/i_carlspics__{n}.png').convert('RGB').resize((112,112),Image.LANCZOS); im.paste(Image.new('RGB',(128,128),(240,236,230)),(i*128,384)); im.paste(q,(i*128+8,392))
    q=Image.new('RGB',(256,128),(20,60,30)); T(q,(16,14,240,64),'GROVE','impact.ttf',c=WH); T(q,(16,68,240,114),'STREET','impact.ttf',c=WH); im.paste(q,(256,384)); q=neon(Image.new('RGB',(512,128),(18,14,26)),'topal',(60,22,452,106),'gta',VIO,w=4); im.paste(q,(512,384)); save('cji_pano',im)
def mutf():
    """256x256: hob from above 0,0,128,128 | oven door 128,0,128,128 | microwave 0,128,128,64 | fridge screen 128,128,64,128 | books 0,192,128,64"""
    im=Image.new('RGB',(256,256),(26,26,32)); d=ImageDraw.Draw(im); [d.ellipse([x-r,y-r,x+r,y+r],outline=(210,60,60) if k==0 else (120,122,134),width=3) for k,(x,y,r) in enumerate(((36,38,24),(92,34,18),(36,94,18),(92,92,26)))]
    d.rectangle([128,0,255,127],fill=(54,54,62)); d.rectangle([140,34,243,116],fill=(16,14,18)); d.rectangle([148,42,235,108],fill=(92,54,24)); d.rectangle([140,22,243,28],fill=(200,202,212)); d.rectangle([176,6,208,17],fill=(20,40,48)); T(im,(180,7,204,16),'19:01','impact.ttf',c=(120,236,255))
    d.rectangle([0,128,127,191],fill=(48,48,56)); d.rectangle([6,136,90,184],fill=(14,14,20)); d.rectangle([98,138,120,148],fill=(20,60,70)); [d.rectangle([99+8*(i%3),154+8*(i//3),104+8*(i%3),159+8*(i//3)],fill=(170,170,180)) for i in range(9)]
    d.rectangle([128,128,191,255],fill=(20,18,30)); T(im,(134,140,186,158),'topal','gta',c='cv'); T(im,(136,170,184,186),'01','impact.ttf',c=WH)
    x=0
    while x<128: w=int(R.integers(6,13)); h=int(R.integers(40,62)); d.rectangle([x,256-h,x+w-1,255],fill=tuple(int(v) for v in R.integers(60,220,3))); x+=w
    save('cji_mutfak',im)
for f in(parke,hali,mermer,fayans,pencere,perde,kapi,kilim,pano,mutf): f()
L=['duvar','mor','parke','hali','mermer','fayans','pencere','perde','kapi','kilim','pano','mutfak']; o=Image.new('RGB',(1536,1152)); [o.paste(Image.open(f'tx/cji_{n}.png').convert('RGB').resize((380,380)),(i%4*384,i//4*384)) for i,n in enumerate(L)]; o.save('rn/icdoku.png')
def ceviz(): W=256; g=cv2.resize(R.normal(0,1,(W,8)).astype('f4'),(W,W),interpolation=cv2.INTER_CUBIC); g2=cv2.resize(R.normal(0,1,(W,30)).astype('f4'),(W,W)); save('cji_ceviz',arr(np.array([112,72,48],'f4')*(1+.09*g[...,None]+.05*g2[...,None])))
ceviz()
