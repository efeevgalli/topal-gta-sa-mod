# -*- coding: utf-8 -*-
"""shop signs: every shop keeps its trade, its colours and its place on the sheet; only the name and the language change"""
from kit import *
RED,BLU,GRN,BLK,YEL=(178,28,34),(28,62,140),(22,104,70),(26,24,30),(246,206,40)
class C:
    """canvas addressed in the pixels of the original texture"""
    def __init__(s,w,h,k,bg=WH,alpha=False,base_=None):
        s.k=k; s.im=base(base_,k) if base_ else Image.new('RGBA' if alpha else 'RGB',(w*k,h*k),(0,0,0,0) if alpha else tuple(bg))
    def q(s,b): return [v*s.k for v in b]
    def r(s,b,c,r=0,o=None,w=1): R(s.im,s.q(b),c,r*s.k,o,max(1,int(w*s.k))); return s
    def t(s,b,x,f='ARIALNB.TTF',c=BLK,st=None,sh=None,st2=None,**k):
        g=lambda v:v and tuple([v[0]*s.k]+list(v[1:])); h=sh and (sh[0]*s.k,sh[1]*s.k,sh[2]); T(s.im,s.q(b),x,f,c,g(st),h,st2=g(st2),**k); return s
    def d(s): return ImageDraw.Draw(s.im)
    def fig(s,n,x,y,h,**k): fig(s.im,n,x*s.k,y*s.k,h*s.k,**k); return s
    def line(s,p,c,w): s.d().line([(x*s.k,y*s.k) for x,y in p],fill=tuple(c)+((255,) if s.im.mode=='RGBA' else ()),width=int(w*s.k),joint='curve'); return s
    def poly(s,p,c): s.d().polygon([(x*s.k,y*s.k) for x,y in p],fill=tuple(c)+((255,) if s.im.mode=='RGBA' else ())); return s
    def el(s,b,c,o=None,w=1): f=lambda q:q and tuple(q)+((255,) if s.im.mode=='RGBA' else ()); s.d().ellipse(s.q(b),fill=f(c),outline=f(o),width=max(1,int(w*s.k))); return s
    def wear(s,k=1.,seed=1,box=None,**q):
        if box is None: s.im=wear(s.im,k,seed,**q)
        else: b=[int(v) for v in s.q(box)]; s.im.paste(wear(s.im.crop(b),k,seed,**q),b[:2])
        return s
def sg(n,w,h,al=False,asp=None): return tex(n,w,h,al,asp)
# ---------------- Ganton / Grove
@sg('sanpedpawn2',256,256,True)
def a():
    c=C(128,128,8,alpha=True); c.t((6,4,122,32),'EMANETÇİ','ariblk.ttf',(206,82,58),sq=2); c.t((10,38,118,62),'TOPAL','ariblk.ttf',(206,82,58),sq=1.8)
    for i,(x,y,a) in enumerate(((20,78,-16),(40,72,-5),(60,74,8))): z=Image.new('RGBA',(600,330)); R(z,(10,10,590,320),(150,178,134),20,(52,72,52),12); R(z,(50,50,550,280),(176,200,156),10,(80,104,76),8); T(z,(210,80,390,250),'$','ROCKEB.TTF',c=(52,72,52)); z=z.rotate(a,expand=True,resample=Image.BICUBIC); c.im.alpha_composite(z,(x*8-130,y*8-20))
    return spr(c.im,4)
def spr(im,seed): import graf; return graf.spray(im,.8,seed)
@sg('sanpedpawn2c',256,128,False,6)
def a(): return C(64,32,16,(58,44,18)).r((1,1,63,31),(52,38,14),0,(96,76,30),1).t((4,6,60,26),'EMANETÇİ • REHİN','impact.ttf',(236,186,44),sq=9).wear(.9,2).im
@sg('snpedsigx2',256,128,False,5.9)
def a(): return C(64,32,16,(122,116,72)).r((1,1,63,31),(132,126,80),1,(60,58,34),1).t((4,6,60,26),'EMANETÇİ','impact.ttf',(16,26,34),sq=9).wear(1,3).im
@sg('downtsign1_la',512,512)
def a():
    c=C(256,256,4,(230,232,238)); c.r((2,2,254,126),(236,238,244),3,(40,44,60),3); c.t((12,8,180,52),'TOPAL TUR','ariblk.ttf',BLK,sq=1.6); c.r((190,10,244,66),(34,74,176),3); c.r((195,22,239,54),WH,4).r((199,27,209,38),(34,74,176),1).r((212,27,222,38),(34,74,176),1).r((225,27,235,42),(34,74,176),1).r((195,45,239,48),(34,74,176)).el((200,48,212,60),WH,(34,74,176),2).el((222,48,234,60),WH,(34,74,176),2); c.t((12,56,184,82),'OTOBÜS BİLETİ','ARIALNB.TTF',(34,74,176),sq=1.4); c.t((10,90,246,104),'İSTANBUL • ANKARA • İZMİR • SAMSUN','ARIALNB.TTF',RED); c.t((10,107,246,121),'Her saat başı kalkar (inşallah)','ARIALNBI.TTF',GRN)
    c.r((0,128,256,141),RED).r((0,141,256,256),(232,228,208)); c.t((8,152,136,186),'HER ŞEY','COOPBL.TTF',RED,st=(1.5,WH),sq=1.2); c.t((10,192,132,212),'TOPAL BAZAAR','ARIALNB.TTF',BLU); c.t((144,148,250,238),'98¢','ariblk.ttf',RED,st=(2,WH),sh=(2,2,(120,90,80)),sq=1.5); c.t((8,222,140,246),'Pazarlık payı yoktur','BRUSHSCI.TTF',BLK,sq=1.2); return c.wear(1,4,(0,0,256,128)).wear(1,5,(0,128,256,256)).im
@sg('downtsign2_la',512,512)
def a():
    c=C(256,256,4,(60,46,44)); c.r((3,3,253,122),(226,132,136),4,(250,220,214),1.5); c.t((10,8,112,62),'Dayı’nın','BRUSHSCI.TTF',BLK,sq=1.3); c.t((120,10,246,56),'BÜFESİ','ROCKEB.TTF',BLK,sq=1.5)
    for i,(p,q) in enumerate((('KAŞARLI TOST','AYRAN'),('SOSİSLİ','ŞALGAM'),('GOFRET','DEMLİ ÇAY'),('SİMİT','TURŞU SUYU'))): c.t((36,64+i*14,126,76+i*14),'• '+p,'ARIALNB.TTF',BLK,al='l').t((144,64+i*14,246,76+i*14),'• '+q,'ARIALNB.TTF',BLK,al='l')
    c.r((3,132,253,156),(240,236,226),2,RED,1.5).t((10,136,246,152),'TOPAL APARTMANI','ROCKB.TTF',BLK,sq=1.5); c.r((3,158,253,253),(240,236,226),2,RED,1.5); c.t((8,164,148,186),'AKTAR','ROCKEB.TTF',RED,sq=1.6); c.t((8,188,148,200),'Nane • Ihlamur • Kekik','ARIALNB.TTF',GRN); c.t((8,202,148,214),'Çörek otu • Zencefil','ARIALNB.TTF',GRN); c.t((8,218,148,232),'Her derde deva','BRUSHSCI.TTF',BLU); c.t((8,235,148,249),'Tel: 555-3434','ARIALNB.TTF',RED); c.r((158,166,248,226),(250,248,240),3,RED,2).t((166,172,240,186),'GİRİŞ','ROCKB.TTF').t((166,188,240,206),'NO: 34','ROCKB.TTF').t((166,208,240,221),'Zil bozuk, bağır','ARIALNB.TTF'); return c.wear(1,6,(0,0,256,127)).wear(1,7,(0,129,256,256)).im
@sg('sjmlashop5',512,128,False,3.5)
def a(): c=C(128,32,8,(206,172,50)); rays(c.im,512,128,26,(226,196,70)); return c.t((4,2,124,20),'TEKEL TOPAL','SHOWG.TTF',RED,st=(1,(250,232,180)),sq=1.8).t((8,22,120,30),'BAKKAL • SOĞUK İÇECEK • KURUYEMİŞ','ARIALNB.TTF',BLK,sq=1.2).wear(1,8).im
def strip(n,s,sd): sg(n,512,128)(lambda:C(128,32,8,(90,94,98)).r((1,1,127,31),(220,222,222),2,(70,74,78),1).t((8,6,120,26),s,'BAUHS93.TTF',(34,36,40),sq=1.8).wear(1,sd).im)
strip('lasclean4','ÇAMAŞIR',9); strip('lasclean5','KURU TEMİZ',10)
@sg('snpedpost1',512,512)
def a():
    c=C(256,256,4,base_='snpedpost1'); src=np.array(c.im); h=src.shape[0]; col=src[:, 30*4:60*4].mean(1,keepdims=True); L=src.copy(); k=slice(8*4,100*4); rows=np.arange(h); per=8.05*4; ref=src[170*4:(170*4+int(per*3))].mean(1,keepdims=True); idx=((rows[k]-170*4)%(per*1)).astype(int); L[k]=ref[idx]; c.im=Image.fromarray(L.astype('u1')); m=Image.new('RGB',c.im.size); cc=C(256,256,4); cc.im=c.im.copy(); cc.t((8,14,248,48),'POSTANE','ariblk.ttf',(52,76,116),sq=1.7); cc.t((20,54,236,80),'TOPAL KARGO','ariblk.ttf',(184,56,48),sq=1.4); cc.t((30,86,226,98),'HAFTA İÇİ 09:00 - 17:00','ARIALNB.TTF',(52,76,116)); g=np.array(c.im).astype('f4').mean(2,keepdims=True); g=g/cv2.GaussianBlur(g,(0,0),18)[...,None]; mk=(np.abs(np.array(cc.im).astype(int)-np.array(c.im)).sum(2)>0)[...,None]; o=np.where(mk,np.array(cc.im)*g,np.array(c.im)); return Image.fromarray(o.clip(0,255).astype('u1'))
@sg('snpedpost1a',512,512)
def a(): c=C(128,128,8,(206,200,196)); c.r((2,2,126,118),(214,212,212),1,(150,120,104),1); c.r((6,10,122,15),(150,54,50)).r((6,18,122,22),(58,84,126)); c.t((14,26,114,50),'POSTANE','ROCKEB.TTF',(44,60,104),sq=1.6).r((30,54,98,57),(150,54,50)); [c.t((8,62+i*14,120,74+i*14),s,'ARIALNB.TTF',q) for i,(s,q) in enumerate((('PUL • HAVALE • EFT',(58,90,110)),('KOLİ • ACELE POSTA',(58,90,110)),('POSTA KUTUSU KİRALANIR',(166,58,66))))]; return c.wear(1,12).im
@sg('snpedpost1b',512,256)
def a(): c=C(256,128,4,(190,186,176)); c.r((4,6,252,118),(206,204,198),0,(120,112,100),2); c.r((24,40,232,46),(158,60,54)).r((24,52,232,60),(64,92,136)); c.t((86,20,172,68),'TOPAL','ROCKEB.TTF',(158,60,54),st=(3,(206,204,198)),sq=1.8); c.t((24,72,232,108),'KARGO SERVİSİ','ROCKEB.TTF',(64,92,136),sq=1.5); return c.wear(1,13).im
@sg('black256@ganton01_lae2',512,512,True,2.45)
def a():
    c=C(256,256,4,alpha=True); o=Image.open(f'{H}/odd_gym.png').convert('RGBA').resize((1024,1024),Image.BICUBIC); A=np.array(o.getchannel('A')); A=np.clip((A.astype('f4')-90)*2.2,0,255).astype('u1'); A[80*4:172*4,20*4:236*4]=0; z=np.zeros((1024,1024,4),'u1'); z[...,:3]=8; z[...,3]=A; c.im=Image.fromarray(z); c.r((8,80,248,172),(8,8,8),4); m=Image.new('L',c.im.size); d=C(256,256,4,(0,0,0)); d.t((20,84,236,132),'TOPAL','ROCKEB.TTF',WH,sq=2.4).t((30,136,226,166),'SPOR SALONU','ROCKEB.TTF',WH,sq=1.8); a_=np.array(c.im); a_[...,3]=np.minimum(a_[...,3],255-np.array(d.im)[...,0]); return Image.fromarray(a_)
# ---------------- Idlewood
def slice_(c,ox,oy,s):
    """a pizza slice, point down; crust on top"""
    P=lambda x,y:(ox+x*s,oy+y*s); c.poly([P(-.56,.02),P(.56,.02),P(0,1.06)],BLK); c.poly([P(-.50,.06),P(.50,.06),P(0,.98)],(240,186,74)); c.poly([P(-.60,-.02),P(-.48,-.14),P(0,-.20),P(.48,-.14),P(.60,-.02),P(.52,.12),P(0,.06),P(-.52,.12)],BLK); c.poly([P(-.56,-.01),P(-.46,-.11),P(0,-.16),P(.46,-.11),P(.56,-.01),P(.49,.08),P(0,.02),P(-.49,.08)],(206,128,58))
    for x,y in((-.24,.20),(.06,.16),(.28,.24),(-.10,.42),(.14,.46),(0,.70)): c.el([*P(x-.085,y-.085),*P(x+.085,y+.085)],(150,30,24),(100,16,14),.5)
def pizza(al):
    c=C(128,128,8,(232,228,216),al); c.el((4,4,124,140),(128,32,14));
    if al: a=np.array(c.im); a[75*8:]=0; c.im=Image.fromarray(a)
    else: c.r((0,74,128,128),(232,228,216))
    slice_(c,64,16,56)
    if al: c.t((6,79.5,121,91),'TOPAL','ariblk.ttf',BLK,sq=2.6).t((14,94,114,107.5),'PİZZA','ariblk.ttf',BLK,sq=2.6).t((6,112,121,125),'SALONU','ariblk.ttf',BLK,sq=2.6)
    else: c.t((4,78,124,100),'TOPAL','ariblk.ttf',BLK,sq=1.6).t((10,104,118,124),'PİZZA','ariblk.ttf',(150,30,24),sq=1.6)
    return c.wear(.5,14,edge=0).im
sg('pizzasign_lae',512,512)(lambda:pizza(0)); sg('pizzasign2la',512,512,True)(lambda:pizza(1))
@sg('reeces_lae',512,512)
def a(): c=C(128,128,8,base_='reeces_lae'); c.r((1,1,127,62),(226,228,236),0,(120,124,140),1); c.t((4,5,74,32),'BERBER','ROCKEB.TTF',(44,48,66),sq=1.5); c.t((4,35,74,48),'TOPAL','ariblk.ttf',(140,28,44),sq=1.9); c.t((4,50,74,59),'Saç • Sakal • Fön','ARIALNB.TTF',(44,48,66)); c.fig('face_t',103.5,61,56,crop=(.16,0,.80,.74)); return c.wear(.8,15,(0,0,128,63)).im
@sg('lastat4',512,512)
def a(): c=C(128,128,8,(226,222,224)); c.t((4,6,124,60),'Dövme','OLDENGL.TTF',(16,12,18),sq=1.6).t((4,70,124,122),'Topal','OLDENGL.TTF',(16,12,18),sq=1.6); return c.wear(.5,16,edge=0).im
@sg('comptsign3_lae',512,512)
def a():
    c=C(256,256,4,(88,126,118)); c.r((2,2,254,124),(96,136,126),0,(60,84,80),2); c.t((8,9,248,55),'TOPAL MARKET','ROCKEB.TTF',(240,240,226),sh=(1.5,1.5,(30,50,46)),sq=1.8); c.t((8,61,248,77),'ŞARKÜTERİ • BAKLİYAT • TAZE EKMEK','ARIALNB.TTF',(232,196,84)); c.t((8,82,172,99),'Veresiye yoktur, çay vardır','BRUSHSCI.TTF',(240,240,226)); c.t((178,82,248,99),'555-3434','ROCKB.TTF',(240,240,226)); c.r((2,130,254,254),(220,218,224),3,(150,60,56),2); c.t((10,138,246,172),'1 GÜNDE TESLİM','ROCKEB.TTF',(150,40,46),sq=1.5); c.t((10,178,246,208),'PERDE YIKAMA','ROCKB.TTF',(44,52,90),sq=1.4); c.t((10,216,246,242),'BATTANİYE • YORGAN • HALI','ARIALNB.TTF',(66,108,176)); return c.wear(1,17,(0,0,256,127)).wear(1,18,(0,129,256,256)).im
@sg('las69str2',512,256)
def a(): c=C(256,128,4,(226,62,160)); c.im=vgrad(1024,512,(232,84,172),(214,48,148)); c.el((66,34,206,118),(24,92,196)).el((70,38,202,114),WH); c.t((80,46,150,74),'HER ŞEY','ARIALNB.TTF',BLU); c.t((80,76,150,106),'TOPAL','ariblk.ttf',GRN,sq=1.4); c.t((150,52,196,102),'69¢','ariblk.ttf',(34,108,220),sq=1.6); return c.wear(.5,19,edge=0,streak=.4).im
@sg('sanpshop4',512,512)
def a():
    c=C(256,256,4,base_='sanpshop4'); c.r((0,0,256,66),(206,208,216)); c.t((5,6,251,60),'ÇİÇEKÇİ','ROCKEB.TTF',(176,50,58),sh=(2.5,2.5,(60,104,150)),sq=2); c.wear(1,20,(0,0,256,67),edge=.5)
    for x in(76,164): c.r((x,108,x+72,130),(72,46,56)).t((x+2,111,x+70,127),'TAZE GÜL','ROCKB.TTF',(176,160,120),sq=1.2)
    return c.im
@sg('sanpshop2',512,512)
def a(): c=C(256,256,4,base_='sanpshop2'); c.r((2,2,254,74),(184,180,196)); c.t((8,8,248,44),'Topal Züccaciye','BRUSHSCI.TTF',(140,40,96),sq=1.3); c.t((8,48,170,68),'TABAK • BARDAK • DEMLİK','ARIALNB.TTF',(50,54,110)); c.t((182,48,248,68),'No: 34','ARIALNB.TTF',(140,40,96)); return c.wear(1,21,(0,0,256,76),edge=.5).im
@sg('liqdel1',512,256)
def a(): c=C(128,64,8,(172,62,34)); c.r((3,3,125,61),(170,178,100),5).r((8,8,120,20),(196,202,122),2); c.t((8,9,120,19),'7 GÜN 24 SAAT','ARIALNB.TTF',(172,62,34)); c.t((7,24,78,56),'tekel','BAUHS93.TTF',(40,44,48),sq=1.7).t((82,24,121,56),'bayi','BAUHS93.TTF',(20,120,110),sq=1.7); return c.wear(1,22).im
@sg('sl_pornshopla1',512,512)
def a(): c=C(256,256,4,base_='sl_pornshopla1'); c.r((16,27,238,95),(206,200,176),3,(86,80,76),2); c.t((22,32,80,58),'25¢','ROCKEB.TTF',(150,34,50),sq=1.4); c.t((84,32,232,58),'ATARİ','ROCKEB.TTF',(150,34,50),sq=1.9); c.t((22,60,232,74),'TOPAL OYUN SALONU','ARIALNB.TTF',(44,54,90),sq=1.3); c.t((22,76,150,91),'HER GÜN AÇIK','ROCKB.TTF',(150,34,50)); c.t((156,76,232,91),'24 SAAT','ROCKB.TTF',(44,54,90)); c.wear(1,23,(16,27,239,96)); c.el((98,107,160,133),(40,14,24),(60,200,190),1.5).t((106,112,152,128),'AÇIK','ARIALNB.TTF',(240,70,60)); return c.im
@sg('sl_pornshopla1b',512,512)
def a():
    c=C(256,256,4,base_='sl_pornshopla1b'); c.r((62,112,172,228),(204,146,62)); [c.t((66,b,168,e),s,'ariblk.ttf',(150,28,40),sq=1.6) for s,b,e in(('BÜYÜK',116,136),('TURNUVA',139,159))]; c.t((66,163,168,180),'Katılım: 1 çay','BRUSHSCI.TTF',(60,24,30))
    c.r((84,188,150,220),(60,24,70),10).el((92,196,108,212),(90,220,240)).el((126,196,142,212),(220,90,240)).r((112,201,122,207),(240,240,240),1); return c.wear(.9,24,(62,112,173,229)).im
# ---------------- food
def rooster(c,ox,oy,s,body=(250,196,40)):
    P=lambda x,y:(ox+x*s,oy+y*s); B=lambda a,b,e,f:[*P(a,b),*P(e,f)]
    for q,w in((BLK,.045),(None,0)):
        comb=[P(*v) for v in((-.30,-.28),(-.38,-.62),(-.16,-.48),(-.04,-.78),(.10,-.50),(.30,-.66),(.26,-.26))]
        if q: [c.line(comb,q,.10*s),c.el(B(-.42,-.42,.42,.46),q),c.poly([P(.30,-.16),P(.78,.04),P(.30,.22)],q),c.el(B(.10,.10,.40,.52),q)]
        else: c.poly(comb,(222,50,28)); c.el(B(.14,.14,.36,.48),(222,50,28)); c.poly([P(.32,-.10),P(.68,.04),P(.32,.16)],(240,130,20)); c.el(B(-.37,-.37,.37,.41),body)
    for x in(-.16,.12): c.el(B(x-.11,-.22,x+.11,.0),WH,BLK,.03*s); c.el(B(x-.01,-.15,x+.07,-.05),BLK)
    c.line([P(-.30,-.11),P(.26,-.11)],BLK,.025*s)
@sg('cluckbell02_law',512,512)
def a(): c=C(128,128,8,WH); rooster(c,60,44,46); c.t((6,82,122,102),'TAVUKÇU','ariblk.ttf',(38,40,118),shear=.14,sq=1.5).t((22,105,106,123),'TOPAL','ariblk.ttf',(200,40,30),shear=.14,sq=1.5); return c.wear(.3,25,edge=0,streak=.3,sat=1).im
@sg('cluckbell01_law',512,256)
def a(): c=C(256,128,4,(112,84,94)); rooster(c,124,50,50); c.t((10,102,246,123),'TAVUKÇU TOPAL','ariblk.ttf',(38,38,96),st=(2,(236,230,226)),shear=.14,sq=1.4); return c.wear(.4,26,edge=0,streak=.3).im
@sg('clukpost1_lae2',512,512)
def a():
    c=C(256,256,4,(60,6,8)); a_=np.array(vgrad(1024,1024,(96,14,10),(34,4,6))); c.im=Image.fromarray(a_); c.r((127,0,129,256),BLK)
    c.t((8,8,120,30),'ÇIRAK','ariblk.ttf',(250,190,90),sq=1.5).t((8,32,120,54),'MENÜSÜ','ariblk.ttf',(250,190,90),sq=1.5); c.poly([(24,96),(64,64),(106,92),(106,158),(24,166)],BLK).poly([(27,98),(64,69),(103,94),(103,155),(27,162)],(226,186,96)).poly([(22,98),(64,62),(110,94),(104,100),(64,72),(28,104)],(180,130,52)); rooster(c,64,122,30)
    c.t((136,8,248,30),'YARIM EKMEK','ariblk.ttf',(250,190,90),sq=1.5).t((136,32,248,54),'TAVUK DÖNER','ariblk.ttf',(250,190,90),sq=1.5); c.el((138,96,248,170),BLK).el((141,99,245,167),(214,150,74)).el((150,104,236,134),(234,180,104)); c.poly([(146,132),(242,126),(240,144),(148,150)],(120,60,28)); [c.el((148+i*13,122+(i%2)*4,166+i*13,138+(i%2)*4),[(110,170,60),(206,60,40),(170,96,50)][i%3]) for i in range(7)]; c.poly([(146,146),(240,140),(234,160),(160,166)],(214,150,74))
    for x in(10,138): c.t((x,182,x+108,244),'1.99$','ariblk.ttf',((255,220,120),(230,120,30)),st=(2.5,(120,20,10)),sq=1.5)
    return c.wear(.5,27,sat=1).im
@sg('burgershotsign1_256',512,256)
def a():
    c=C(256,128,4,WH); c.r((2,2,254,126),(36,44,140),42).r((8,10,248,118),(190,30,36),38).r((18,20,238,108),(252,206,92),30); c.im.paste(vgrad(880,304,(255,246,210),(250,196,80)),(72,104)) ; c.t((24,40,170,90),'TOPAL','ariblk.ttf',(44,50,150),st=(3,(255,236,120)),sq=1.9)
    x,y=200,64; c.el((x-30,y-30,x+30,y+30),None,(36,44,140),3); c.poly([(x-22,y-4),(x-18,y-18),(x,y-23),(x+18,y-18),(x+22,y-4)],(214,140,60)); c.r((x-23,y-3,x+23,y+2),(90,170,60),2).r((x-22,y+2,x+22,y+9),(110,52,26),2).r((x-23,y+9,x+23,y+12),(240,200,60)).r((x-21,y+12,x+21,y+20),(214,140,60),4)
    for p in([(x,y-38),(x,y-24)],[(x,y+24),(x,y+38)],[(x-38,y),(x-25,y)],[(x+25,y),(x+38,y)]): c.line(p,(36,44,140),3)
    return c.wear(.3,28,edge=0,streak=.3,sat=1).im
@sg('burgershotmenu256',512,512)
def a():
    c=C(256,256,4,BLK); c.r((7,7,249,249),(190,40,34)).r((14,14,242,242),(52,52,170)).r((22,20,234,236),(240,204,50)); c.t((28,24,150,42),'TOPAL BURGER','ariblk.ttf',(200,40,30)); c.t((156,22,230,46),'69¢','ariblk.ttf',(200,40,30),sq=1.3); c.r((76,48,230,50),BLK)
    for i,(p,q) in enumerate((('Islak Hamburger','1.99$'),('Köfte Burger','2.49$'),('Tavuk Burger','2.19$'),('Sucuklu Tost','0.99$'),('Patates (az tuzlu)','0.69$'),('Ayran','0.34$'),('Topal Gazoz','0.50$'),('Çay (bedava)','0.00$'))): y=54+i*22; c.t((80,y,180,y+17),p,'ARIALNB.TTF',BLK,al='l',sq=1.1).t((190,y,230,y+17),q,'ARIALNB.TTF',(160,24,24),al='r',sq=1.1).r((76,y+19,230,y+20),(180,140,20))
    for i in range(4): y=54+i*45; c.poly([(28,y+16),(34,y+4),(50,y),(66,y+4),(72,y+16)],(206,130,56)); c.r((27,y+16,73,y+20),(90,170,60),1).r((28,y+20,72,y+27),(110,52,26),2).r((27,y+27,73,y+30),(206,50,36)).r((29,y+30,71,y+38),(206,130,56),3)
    return c.wear(.6,29).im
# ---------------- guns, paint, gym row, Binco
def ammu(side):
    c=C(256,128,8,(118,110,112)); c.r((6,6,250,92),(176,170,176)); [c.r((6,12+i*12,250,18+i*12),(166,74,72)) for i in range(7)]; c.r((6,6,116,92),(74,78,132)); r=np.random.default_rng(1); [star(c.im,(14+(i%8)*13)*8,(14+(i//8)*14)*8,30,5,(206,206,216),.4,-90) for i in range(48)]; c.t((20,32,236,72),'TOPAL NATION','ariblk.ttf',(24,52,78),st=(2.5,(206,204,206)),sh=(2,2,(60,56,60)),shear=.16,sq=1.8); c.r((6,98,250,122),(190,186,180)); c.t((12,101,244,119),'MAHALLENİN İLK VE TEK TERCİHİ','ARIALNBI.TTF',BLK,sq=1.2); im=wear(c.im,1,30); return im.crop((0,0,1024,1024) if side==0 else (1024,0,2048,1024))
sg('dt_ammu_sign1',512,512)(lambda:ammu(0)); sg('dt_ammu_sign2',512,512)(lambda:ammu(1))
@sg('ws_ammu-awning',512,256)
def a(): c=C(256,128,4,base_='ws_ammu-awning'); c.r((0,78,256,112),(190,184,186)); c.t((8,80,248,110),'TOPAL-NATION','ROCKEB.TTF',(18,18,22),sq=1.8); c.r((0,113,256,128),(196,188,188)).t((6,114,250,127),'MAHALLENİN İLK VE TEK TERCİHİ','ARIALNBI.TTF',(130,30,34)); return c.wear(.8,31,(0,76,256,128),edge=.2).im
def car(c,x,y,w,col=(170,24,50)):
    P=lambda a,b:(x+a*w,y+b*w); c.poly([P(0,.20),P(.10,.10),P(.34,.09),P(.46,0),P(.74,0),P(.86,.09),P(1,.12),P(1.0,.24),P(0,.25)],BLK); c.poly([P(.02,.20),P(.11,.12),P(.35,.11),P(.97,.12),P(.98,.22),P(.02,.23)],col); c.poly([P(.38,.10),P(.47,.02),P(.60,.02),P(.60,.10)],(150,190,210)); c.poly([P(.62,.10),P(.62,.02),P(.73,.02),P(.82,.10)],(150,190,210))
    for q in(.20,.80): c.el([*P(q-.075,.155),*P(q+.075,.305)],BLK); c.el([*P(q-.04,.19),*P(q+.04,.27)],(190,190,196))
@sg('laspryshpsig1',512,256)
def a(): c=C(256,128,4,(112,126,146)); c.t((10,6,246,42),'TOPAL OTO BOYA','STENCIL.TTF',(150,34,40),sq=1.6); c.poly([(3,58),(28,45),(28,50),(250,50),(250,66),(28,66),(28,71)],(36,48,84)); c.t((46,52,244,64),'TELEFON (555) 555-3434','ARIALNB.TTF',(200,206,216)); c.t((4,70,250,85),'KAPORTA • GÖÇÜK • PASTA CİLA','ARIALNB.TTF',(24,84,74),sq=1.3); c.t((3,88,96,104),'Polis sormaz,','BRUSHSCI.TTF',BLK).t((3,106,96,122),'biz de sormayız','BRUSHSCI.TTF',BLK); car(c,104,90,142); return c.wear(1,32).im
@sg('sprysig1',512,256)
def a(): c=C(256,128,4,(70,130,180)); c.r((6,8,250,122),(222,184,44)); c.r((22,20,234,92),(176,38,24),9,(60,24,14),2); c.t((32,26,224,66),'OTO PARÇA','ROCKEB.TTF',(250,240,206),st=(1.5,BLK),sh=(2,2,BLK),sq=1.7); c.t((50,70,206,88),'(555) 555-3434','ARIALNB.TTF',(250,240,206)); c.t((28,97,228,116),'ÇIKMA PARÇA BULUNUR','ARIALNB.TTF',BLK,sq=1.3); return c.wear(1,33).im
@sg('sprysig2',512,256,False,3.6)
def a(): c=C(256,128,4,(150,138,100)); c.r((1,2,76,126),(176,164,116)).r((78,2,124,126),(168,160,106)).r((126,2,210,126),(150,150,120)).r((212,2,255,126),(40,58,84)); c.t((4,10,73,60),'OTO','impact.ttf',(140,36,28),sq=1.7).t((4,66,73,100),'ELEKTRİK','impact.ttf',(140,36,28),sq=1.7).t((4,104,73,122),'AKÜ • FAR','ARIALNB.TTF',BLK); [c.t((80,8+i*38,122,40+i*38),s,'impact.ttf',(36,60,50),sq=1.6) for i,s in enumerate(('BUJİ','KAYIŞ','YAĞ'))]; [c.t((129,8+i*40,207,42+i*40),s,'impact.ttf',(140,36,28) if i%2 else BLK,sq=1.6) for i,s in enumerate(('FREN','BALATA','ŞANZIMAN'))]; c.t((216,30,252,96),'T','ROCKEB.TTF',YEL,sq=1.2); return c.wear(1,34).im
@sg('bincoslae2_128',1024,256)
def a(): c=C(256,64,4,(228,160,30)); n=noise(1024,256,6,3); a_=np.array(c.im).astype('f4'); a_+=np.clip(n,0,2)[...,None]*np.array((10,24,50)); c.im=Image.fromarray(a_.clip(0,255).astype('u1')); c.r((1,1,255,63),None,0,(120,88,30),2); c.t((20,7,236,57),'topal giyim','BAUHS93.TTF',WH,st=(3.5,BLK),sh=(1.5,1.5,BLK),sq=1.5); return c.wear(.6,35).im
@sg('bincowin',512,512)
def a(): c=C(128,128,8,base_='bincowin'); c.r((16,11,43,116),(226,172,44)); z=Image.new('RGBA',(800,210)); T(z,(10,10,790,200),'topal giyim','BAUHS93.TTF',WH,st=(14,BLK),sq=1.4); z=z.rotate(90,expand=True); c.im.paste(z,(int(29.5*8-z.width/2),int(63*8-z.height/2)),z); star(c.im,95*8,48*8,26*8,18,(232,180,44),.82); c.t((77,34,113,48),'topal','BAUHS93.TTF',WH,st=(1.3,BLK)).t((76,50,114,63),'İNDİRİM','ariblk.ttf',BLK); g=base('bincowin',8); m=(np.array(g).astype(int).min(2)>120)&(np.array(g).astype(int).ptp(2)<40) if 0 else None; return c.wear(.6,36,edge=0).im
@sg('laglaswall2',512,512)
def a(): c=C(128,128,8,(92,126,168)); z=base('laglaswall2',8); c.t((5,6,123,122),'AKTAR','ARIALNB.TTF',(206,212,224),sq=9); return c.wear(1.6,37).im
@sg('comptsign2_lae',512,512)
def a(): c=C(256,256,4,base_='comptsign2_lae'); b=c.im.crop((0,4*8,1024,4*126)).resize((1024,4*124)); c.im.paste(b,(0,4*131)); c.t((8,150,248,166),'KASAP TOPAL','ROCKEB.TTF',(176,40,44),sq=2.2); c.t((8,170,248,183),'ET • SUCUK • PASTIRMA','ROCKB.TTF',(30,84,150),sq=1.8); c.t((10,192,150,220),'Taze Kuzu','BRUSHSCI.TTF',(176,40,44),sq=1.2); c.t((10,226,150,246),'Mangallık hazırlanır','ARIALNB.TTF',BLK); c.el((170,200,242,244),(176,70,60),(90,30,26),2).el((178,208,206,230),(240,220,200)).el((186,213,196,223),(176,70,60)); return c.wear(.6,38,(0,130,256,256),edge=.3).im
# ---------------- East Los Santos and the rest of the routes
@sg('comptsign4_lae',512,512)
def a():
    c=C(256,256,4,(50,74,72)); c.r((2,2,58,254),(62,88,86)); [c.t((8,20+i*47,52,60+i*47),s,'ROCKEB.TTF',(226,228,226),sq=1.3) for i,s in enumerate('TEKEL')]; c.t((8,4,52,16),'7/24','ROCKB.TTF',(226,228,226)); c.r((66,3,252,104),(226,222,214),4,(150,120,110),1.5); c.el((76,26,156,84),(240,236,226),(170,160,150),2); c.poly([(86,66),(140,34),(150,46),(98,78)],(214,160,90)).poly([(88,62),(138,33),(142,37),(92,68)],(110,160,60)); c.t((162,10,248,38),'DÜRÜM','ROCKEB.TTF',RED,sq=1.5).t((162,42,248,70),'USTASI','ROCKEB.TTF',RED,sq=1.5).t((162,74,248,98),'TOPAL','ROCKEB.TTF',RED,sq=1.5); c.r((64,110,254,254),(184,166,20),5,(50,50,20),2); c.t((74,122,244,164),'TOPAL','ROCKB.TTF',(60,84,30),sq=1.8).t((74,174,244,240),'MARKET','ROCKEB.TTF',(190,40,22),sq=1.8); return c.wear(1,39).im
@sg('gangsign3_lae',512,512)
def a(): c=C(256,256,4,(150,160,178)); c.r((8,10,248,118),(206,214,226),8,(20,74,62),3); c.t((36,18,220,46),'TOPAL','SHOWG.TTF',(20,74,62),sq=2); c.r((10,82,246,88),(20,74,62)); c.t((16,50,240,78),'OTO CAM','ariblk.ttf',(20,74,62),sq=1.5); c.t((60,93,196,112),'555-3434','ariblk.ttf',(20,74,62)); c.r((4,132,252,252),(150,160,186),0,(40,40,50),4); c.t((14,144,242,192),'BEYAZ EŞYA','ROCKEB.TTF',(150,36,52),sq=1.8); c.r((14,200,242,203),(40,44,66)); c.t((14,212,242,236),'SATIŞ • SERVİS • ÇEKİ DÜZEN','ARIALNB.TTF',(40,44,66)); return c.wear(1,40,(0,0,256,127)).wear(1,41,(0,129,256,256)).im
@sg('gangsign4_lae',512,512)
def a():
    c=C(256,256,4,(40,56,70)); c.r((3,3,253,124),(186,152,14)); [c.t(b,s,f,(88,22,20),sq=1.5) for b,s,f in(((8,6,248,46),'TOPAL BAKKAL','ROCKEB.TTF'),((8,52,248,76),'EKMEK • SÜT • YUMURTA','ARIALNB.TTF'),((8,80,248,102),'SOĞUK GAZOZ','ROCKB.TTF'),((40,106,216,121),'34. SOKAK','ARIALNB.TTF'))]; c.r((2,130,254,232),(214,212,212)).r((0,234,256,256),(176,186,120)); [c.t((70+i*23.5,140,94+i*23.5,220),s,'FRAHV.TTF',q,sq=2) for i,(s,q) in enumerate(zip('TABELA',((176,30,70),(60,60,150),(30,130,130),(176,30,70),(60,60,150),(30,130,130))))] if 0 else c.t((66,142,190,218),'TABELA','FRAHV.TTF',((176,30,70),(60,60,150)),sq=2.4); [c.t((6,144+i*26,62,160+i*26),s,'ARIALNB.TTF',(40,44,90)) for i,s in enumerate(('Işıklı','Işıksız','Yarı ışıklı'))]; [c.t((196,144+i*26,250,160+i*26),s,'ARIALNB.TTF',(150,60,60)) for i,s in enumerate(('Neon','Branda','El yazısı'))]; return c.wear(1,42,(0,0,256,127)).wear(1,43,(0,129,256,256)).im
@sg('comptsign8_lae',512,512)
def a(): c=C(256,256,4,(176,150,90)); c.r((2,2,254,124),(222,192,120),3,(150,120,66),1.5); c.t((36,6,220,36),'TOPAL','ROCKEB.TTF',(110,124,160),sq=2); c.t((8,40,248,82),'OTO YEDEK PARÇA','ROCKEB.TTF',(184,84,28),sq=1.6); c.t((8,86,248,100),'YERLİ VE İTHAL','ROCKB.TTF',(90,100,130)); c.t((8,104,248,119),'(555) 555-3434','ROCKB.TTF',(150,60,50)); c.r((2,128,254,196),(206,176,90)); c.t((8,132,160,150),'ROT BALANS','ariblk.ttf',(40,40,70)); [(c.el((14+i*50,154,52+i*50,192),(40,40,46)),c.el((24+i*50,164,42+i*50,182),(190,190,196))) for i in range(3)]; [c.t((168,134+i*20,250,150+i*20),s,'ARIALNB.TTF',(50,50,60)) for i,s in enumerate(('AMORTİSÖR','DİREKSİYON','FREN BALATA'))]; c.r((0,197,256,256),(206,196,190)); c.t((4,200,252,226),'ŞANZIMAN','ariblk.ttf',(186,92,54),sq=1.7).t((4,229,252,253),'SERVİSİ','ariblk.ttf',(186,92,54),sq=1.7); return c.wear(1,44).im
@sg('comptsign1_lae',512,512)
def a(): c=C(256,256,4,base_='comptsign2_lae'); b=c.im.crop((0,4*8,1024,4*126)).resize((1024,4*126)); c.im.paste(b,(0,0)); c.im.paste(b,(0,4*130)); c.r((0,126,256,131),(236,224,204)); c.t((12,12,126,44),'Topal’da','BRUSHSCI.TTF',(176,44,70),sq=1.2).t((12,48,126,72),'UCUZLUK','ROCKEB.TTF',(44,110,90),sq=1.3); c.t((134,20,250,100),'99¢','ROCKEB.TTF',(186,44,40),sq=1.7); c.t((12,84,126,112),'ve üzeri','BRUSHSCI.TTF',(44,60,120)); c.t((10,138,246,166),'MUTFAK DOLABI','ROCKEB.TTF',(44,74,110),sq=1.5).t((10,170,246,194),'VE MERMER TEZGAH','ROCKEB.TTF',(44,74,110),sq=1.3).t((10,200,246,214),'Ölçü alınır • Yerinde montaj','ARIALNB.TTF',(44,74,110)).t((60,220,200,242),'555-3434','ROCKEB.TTF',(44,74,110)); return c.wear(.7,45,edge=.2).im
@sg('comptsign7_lae',512,512,True)
def a():
    c=C(256,256,4,alpha=True); c.r((8,4,254,134),(232,232,236),5,(40,84,150),3); c.t((16,14,86,58),'1 DOLAR','ROCKEB.TTF',RED,sq=1.7).t((92,12,248,60),'PAZARI','ROCKEB.TTF',RED,sq=1.9)
    for i,q in enumerate(((60,130,200),(220,90,60),(90,170,90),(230,180,40),(160,80,200),(40,160,170))): x=22+i*38; c.r((x+5,68,x+19,78),q,2,BLK,1).r((x,76,x+24,122),q,5,BLK,1.2).r((x+2,90,x+22,108),WH,1).t((x+3,93,x+21,105),'TOPAL','ariblk.ttf',BLK)
    c.r((70,180,240,196),(226,226,230),2).t((76,182,234,194),'MÜŞTERİ OTOPARKI','ARIALNB.TTF',RED)
    for i,q in enumerate(((230,230,236),(220,90,140),(236,236,236),(240,200,60),(120,70,40),(236,220,200),(60,130,200))): x=4+i*36; c.r((x+4,138,x+18,146),q,2,BLK,1).r((x,144,x+22,176),q,5,BLK,1.2)
    c.t((10,204,248,250),'OTOPARK','ROCKEB.TTF',(150,40,30),st=(1.5,(60,24,20)),sq=2); return c.wear(.8,46,edge=0).im
def let(n,s,sd): sg(n,512,256,True)(lambda:C(128,64,8,alpha=True).t((24,5,104,59) if s=='EVİ' else (4,5,124,59),s,'ROCKEB.TTF',(34,32,40),st=(2,(170,122,84)),sh=(1.5,1.5,(120,84,56)),sq=1 if s=='EVİ' else 9).wear(1,sd,edge=0).im)
let('comptfurnitsign1','TOPAL',47); let('comptfurnitsign2','MOBİLYA',48); let('comptfurnitsign3','EVİ',49)
@sg('brokesign1',512,256,True,6.6)
def a(): c=C(256,128,4,alpha=True); c.t((24,8,178,58),'ODERN','ARIALNB.TTF',(66,84,82),st=(1.5,(120,128,120)),sq=2.2); c.t((206,8,252,58),'TO','ARIALNB.TTF',(66,84,82),st=(1.5,(120,128,120)),sq=2); z=c.t((34,72,166,122),'ÇARŞ','ARIALNB.TTF',(66,84,82),st=(1.5,(120,128,120)),sq=2.2); return c.wear(1,50,edge=0).im
def plaza(n,rows,h,sd,cut=None): sg(n,512,h*4,True)(lambda:pz(rows,h,sd,cut))
def pz(rows,h,sd,cut):
    c=C(128,h,8,alpha=True); q=h/len(rows); e=[0,*(cut or [i/len(rows) for i in range(1,len(rows))]),1]
    for i,s in enumerate(rows): c.t((4,e[i]*h+h*.03,124,e[i+1]*h-h*.055),s,'ariblk.ttf',(202,54,36),st=(.5,(110,24,20)),sh=(.8,.8,(110,24,20)),shear=.12,sq=1.6)
    return c.wear(.7,sd,edge=0).im
plaza('lasplaza8',('TOPAL','ÇARŞISI'),64,51); plaza('lasplaza91',('1 SAATTE FOTO','KUAFÖR ŞÜKRAN','ÇİĞ KÖFTE'),32,52,(.285,.63)); plaza('lasplaza92',('SİMİT SARAYI','SPOR SALONU','ÇİÇEKÇİ'),32,53,(.345,.685))
@sg('sanpedmot4',512,256)
def a(): c=C(128,64,8,(140,122,64)); c.r((2,2,126,62),(150,132,72),2,(90,78,40),1.2); c.t((26,8,90,56),'OTEL','impact.ttf',(20,40,52),sq=1.9); c.t((4,10,23,28),'24','ROCKB.TTF',(124,40,24)).t((4,32,23,46),'SAAT','ROCKB.TTF',(124,40,24)); c.t((93,9,123,22),'UCUZ','ROCKB.TTF',(124,40,24)).t((93,26,123,38),'TEMİZ','ROCKB.TTF',(124,40,24)).t((93,42,123,54),'SAYILIR','ROCKB.TTF',(124,40,24)); return c.wear(1,54).im
@sg('downtsign12_la',512,512)
def a():
    c=C(256,256,4,(60,60,130)); c.r((2,2,254,126),(206,206,224)); c.r((2,2,254,34),(64,62,140)).t((20,5,236,31),'SATILIK BİNA','ariblk.ttf',WH,sq=1.4); [c.t((10,38+i*18,246,53+i*18),s,'ARIALNB.TTF',(64,62,140)) for i,s in enumerate(('7 KAT • DENİZ GÖRÜR (ÇATIDAN)','Krediye uygun, depreme bakarız','Sahibinden: Topal Emlak','Nakit alana çay ikramı'))]; c.r((2,110,254,126),(64,62,140)).t((8,112,248,125),'555-3434','ARIALNB.TTF',WH)
    c.r((0,128,256,192),(70,128,196)); c.t((5,134,96,180),'SÜPER','COOPBL.TTF',WH,sh=(2,2,(20,50,110)),sq=1.5).t((100,132,168,184),'5$','COOPBL.TTF',(206,40,80),st=(2,WH),sq=1.3).t((172,146,250,180),'MAĞAZASI','ARIALNBI.TTF',WH,sq=1.3); c.r((0,194,256,256),(60,140,190)).r((4,198,252,252),(80,160,204)); c.t((20,204,236,240),'TOPAL BURGER','ariblk.ttf',(200,44,40),st=(1.5,WH),shear=.12,sq=1.4).t((100,242,156,252),'No: 34','ARIALNB.TTF',BLK); return c.wear(1,55,(0,0,256,127)).wear(1,56,(0,128,256,256)).im
@sg('downtsign4_la',512,512)
def a(): c=C(256,256,4,(140,130,24)); c.r((12,14,244,114),(206,92,34),8,BLK,2.5); c.r((18,18,62,34),WH,6).t((22,20,58,32),'TAMİR','ARIALNB.TTF').r((194,18,238,34),WH,6).t((198,20,234,32),'SATIŞ','ARIALNB.TTF'); c.t((24,32,232,70),'ELEKTRONİK','ROCKEB.TTF',BLK,st=(1.5,(240,180,70)),arch=.18,sq=1.6); c.t((20,76,236,90),'TV • VİDEO • TEYP • UYDU','ARIALNB.TTF',WH); c.t((60,94,196,110),'TOPAL BEY','ROCKB.TTF',(250,210,90)); c.r((0,128,256,256),(206,204,206)).r((4,132,252,250),(216,214,216),0,(90,130,96),2); c.t((16,142,240,188),'TOPAL','ROCKEB.TTF',(196,84,78),sq=2.2).t((16,196,240,242),'SPOR','ROCKEB.TTF',(196,84,78),sq=2.2); return c.wear(1,57,(0,0,256,127)).wear(1,58,(0,128,256,256)).im
@sg('ja_sgcombo3',512,512)
def a(): c=C(128,128,8,(40,32,20)); f=lambda b,bg,s,q,F='ROCKEB.TTF':(c.r(b,bg,1),[c.t((b[0]+3,b[1]+3+i*(b[3]-b[1]-4)/len(s),b[2]-3,b[1]+1+(i+1)*(b[3]-b[1]-4)/len(s)),x,F,q,sq=1.6) for i,x in enumerate(s)]); f((2,2,60,41),(170,140,90),('NALBUR','555-3434'),(40,30,20)); f((64,2,126,41),(130,88,44),('TEKEL',),(110,20,20)); f((2,44,126,84),(120,116,72),('ÇAMAŞIRHANE','JETONLU YIKAMA'),(96,30,26)); f((2,87,61,127),(186,150,54),('OTOMATİK','ŞANZIMAN','UZMANI'),(160,36,24)); f((64,87,126,127),(96,80,20),('SİMİTÇİ',),(30,22,10)); return c.wear(1,59).im
@sg('ja_multisign_lae2',512,512)
def a():
    c=C(128,128,8,(40,44,40))
    def v(b,bg,s): c.r(b,bg,1); h=(b[3]-b[1]-4)/len(s); [c.t((b[0]+7,b[1]+2+i*h+.6,b[2]-7,b[1]+2+(i+1)*h-.8),x,'ROCKEB.TTF',(232,228,206),sq=1.5) for i,x in enumerate(s)]
    v((2,1,41,127),(146,74,40),'ÇAMAŞIR'); v((45,1,84,69),(52,62,110),'KREDİ'); v((45,72,84,127),(140,36,44),'NAKİT'); v((88,1,125,127),(140,128,20),'TOPALSÜPER'); return c.wear(1,60).im
@sg('gangsign1_lae',512,512)
def a(): c=C(256,256,4,(60,60,66)); c.r((2,2,254,60),(206,208,212)); c.t((70,4,250,34),'OTO CAM','ariblk.ttf',(34,52,96),shear=.12,sq=1.4); c.r((4,36,252,48),RED).t((8,37,248,47),'HER MARKA • HER MODEL • AYNI GÜN','ARIALNB.TTF',WH); c.t((8,49,130,59),'TOPAL CAM','ARIALNB.TTF').t((150,49,250,59),'555-3434','ariblk.ttf',RED); c.r((2,64,254,124),(214,166,30)); c.t((8,68,108,94),'Patinaj','BRUSHSCI.TTF',RED,sq=1.2).t((8,96,108,108),'MODİFİYE','ARIALNB.TTF').t((30,110,108,122),'555-3435','ariblk.ttf',RED); [c.t((116+46*(i%3),70+16*(i//3),158+46*(i%3),82+16*(i//3)),s,'ARIALNB.TTF') for i,s in enumerate(('Egzoz','Ses','Alarm','Jant','Neon','Cam filmi','Spoiler','Nitro','Yay'))]; c.r((2,128,56,190),(54,78,100)).poly([(12,148),(20,138),(38,138),(46,148),(29,178)],(200,220,232)); c.r((58,128,254,172),(206,200,196)).t((64,134,250,168),'KUYUMCU','ROCKEB.TTF',(120,28,28),sq=1.8).r((58,174,254,190),YEL).t((64,176,250,189),'ALTIN • GÜMÜŞ • PIRLANTA','ARIALNB.TTF'); c.r((2,194,254,254),(206,200,196)).t((8,200,248,248),'KUYUMCU','ROCKEB.TTF',(120,28,28),sq=2); return c.wear(1,61).im
@sg('discwa1_lae2',512,512)
def a(): c=C(256,256,4,base_='discwa1_lae2'); [(c.r((10,y,250,y+64),(206,144,72)),c.t((16,y+4,244,y+58),s,'SHOWG.TTF',(176,40,28),sh=(1.5,2,(90,50,20)),sq=1.9)) for y,s in((46,'İNDİRİM'),(174,'DEPOSU'))]; return c.wear(.8,62,edge=.2).im
@sg('gangsign5_lae',512,512,True)
def a(): return g5(True)
def g5(al):
    c=C(256,256,4,(128,142,160),al); w=(232,232,236); c.t((6,4,248,22),'BAKKAL   MARKET','ROCKB.TTF',BLK,sq=1.3); c.t((30,34,250,78),'Kasap','FORTE.TTF',w,st=(2,BLK),sq=1.5).t((30,82,226,124),'Topal','FORTE.TTF',w,st=(2,BLK),sq=1.5); c.r((0,128,256,190),(214,214,218),0,(60,60,64),2).t((80,131,178,147),'Topal','ROCKB.TTF',RED).t((8,149,248,170),'MARKET','ROCKEB.TTF',BLK,sq=1.9).t((8,172,248,188),'VE KASAP','ROCKEB.TTF',RED,sq=1.7); c.r((0,191,256,256),WH)
    for i,p in enumerate(('99','1.19','2.79','1.59','1.19','2.19','3.99')): x,y=(i%4)*33+1,193+(i//4)*32; c.r((x,y,x+31,y+30),[(96,150,60),(150,150,60),(130,150,50),(60,110,60),(60,120,60),(150,120,60),(190,120,120)][i]).t((x+3,y+5,x+28,y+25),p,'ariblk.ttf',(160,24,24),st=(.6,WH))
    return c.wear(.8,63,edge=0).im
for _t in('compomark_lae2','eastbeach3c_lae2'): sg('gangsign5_lae@'+_t,512,512)(lambda:g5(False))
@sg('forlease_law',512,512)
def a(): c=C(128,128,8,(206,200,196)); c.t((4,10,124,70),'KİRALIK','impact.ttf',(180,48,46),sq=2.2).t((14,80,114,110),'555-3434','impact.ttf',(180,48,46),sq=1.5); return c.wear(1.6,64).im
@sg('tacostand1_lae',512,512)
def a():
    c=C(256,256,4,base_='tacostand1_lae'); c.r((1,1,82,126),(190,190,202)); z=Image.new('RGBA',(490,320)); T(z,(10,10,480,150),'KOKOREÇ','ROCKB.TTF',c=BLK,sq=1.5); T(z,(10,170,480,310),'MİDYE','ROCKB.TTF',c=BLK,sq=1.5); z=z.rotate(-90,expand=True); c.im.paste(z,(2,6),z); c.r((0,128,256,171),(206,196,190)).t((5,134,251,166),'PAZAR GÜNÜ DE AÇIĞIZ','ROCKB.TTF',(100,30,30),sq=1.5); c.r((0,172,256,256),(206,204,208)).t((8,176,108,250),'Usta','BRUSHSCI.TTF',(130,40,50),sq=1.3).t((114,188,250,242),'TOPAL','ROCKEB.TTF',(150,40,46),sq=1.8); return c.wear(.8,65,(0,128,256,256),edge=.4).im
@sg('sanpedton5',512,256)
def a(): c=C(256,128,4,(176,180,20)); c.t((14,28,78,92),'Topal','BRUSHSCI.TTF',(170,40,60),ang=8,sq=1.2).t((88,14,248,84),'TEKEL','ROCKEB.TTF',(44,56,60),sq=2).t((60,98,236,116),'KURUYEMİŞ • GAZOZ • BUZ','ARIALNB.TTF',(176,110,110)); return c.wear(1,66).im
@sg('snpedshptst3',512,256)
def a(): return C(128,64,8,(110,112,114)).r((2,2,126,62),(118,120,122),1,(76,80,84),1.5).t((8,12,120,52),'TEKEL','ROCKEB.TTF',(116,26,34),sq=2).wear(1,67).im
@sg('sjmbarber21',512,256)
def a(): return C(128,64,8,(206,204,220)).t((4,14,124,48),'BERBER TOPAL','ariblk.ttf',(220,60,84),sh=(1.2,1.6,(110,80,110)),sq=2).wear(1,68).im
@sg('taxico1_64',256,256)
def a(): c=C(64,64,16,(40,36,20)); c.r((1,2,63,8),(200,196,130)).r((1,56,63,62),(200,196,130)).r((1,11,63,53),(116,172,220)); c.t((4,13,60,26),'TOPAL','ROCKEB.TTF',BLK,sq=1.7).t((10,27,54,38),'TAKSİ','ROCKEB.TTF',BLK,sq=1.5).t((7,41,57,51),'555-3434','ROCKB.TTF',BLK); return c.wear(.8,69).im
@sg('chillidog_sign',512,256)
def a(): c=C(128,64,8,(150,130,120)); c.r((3,3,125,61),(150,18,20),2,(90,10,12),1.5); c.t((10,8,100,32),'SOSİSLİ','ariblk.ttf',WH,sh=(1.5,2,BLK),ang=5,sq=1.5).t((20,31,76,52),'SANDVİÇ','ariblk.ttf',WH,sh=(1.2,1.6,BLK),ang=5,sq=1.4).t((76,46,120,56),'LS’NİN EN İYİSİ','ARIALNB.TTF',(226,180,40)); return c.wear(.6,70).im
SHOPS=[n for n in REG]
if __name__=='__main__': run(SHOPS,H+'/s_shops.png',cols=6,cw=320,ch=340,bgc=(150,130,160))
