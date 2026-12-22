# -*- coding: utf-8 -*-
"""Map icons drawn as shapes (100 x 100 units), not enlarged from the 16 px originals."""
import numpy as np,cv2; from PIL import Image,ImageDraw
from math import cos,sin,pi
M=1024; BK=(16,8,26); W=(250,248,255); G1=(176,172,196); G2=(112,106,138); G3=(66,60,90); D=(34,24,54)
RED=(226,46,66); RDK=(160,24,48); YEL=(255,204,60); ORG=(244,146,40); GRN=(52,186,108); GDK=(28,128,76); BLU=(52,124,232); BDK=(30,78,170); CYN=(84,216,232); PNK=(255,96,168); BRN=(152,98,58); BRD=(104,62,38); SKN=(232,178,136); CRM=(255,238,206)
class I:
    def __init__(s): s.c=np.zeros((M,M,3),'f4'); s.a=np.zeros((M,M),'f4')
    def _put(s,m,c):
        m=m.astype('f4')/255; s.c=s.c*(1-m[...,None])+np.array(c,'f4')*m[...,None]; s.a=np.maximum(s.a,m)
    def _m(s): return Image.new('L',(M,M))
    def rnd(s,m,r):
        if r<=0: return np.array(m)
        g=max(r*M/100/1.8,.6); b=cv2.GaussianBlur(np.array(m).astype('f4'),(0,0),g); return np.clip((b-127.5)*g*1.8+127.5,0,255).astype('u1')
    def poly(s,pts,c,r=1.2): m=s._m(); ImageDraw.Draw(m).polygon([(x*M/100,y*M/100) for x,y in pts],fill=255); s._put(s.rnd(m,r),c); return s
    def el(s,cx,cy,rx,c,ry=None,rot=0):
        ry=rx if ry is None else ry; return s.poly([(cx+rx*cos(t)*cos(rot)-ry*sin(t)*sin(rot),cy+rx*cos(t)*sin(rot)+ry*sin(t)*cos(rot)) for t in np.linspace(0,2*pi,96)],c,0)
    def box(s,x0,y0,x1,y1,c,r=2,rot=0):
        cx,cy=(x0+x1)/2,(y0+y1)/2; P=[]
        for x,y,a in((x1-r,y1-r,0),(x0+r,y1-r,pi/2),(x0+r,y0+r,pi),(x1-r,y0+r,3*pi/2)):
            for t in np.linspace(a,a+pi/2,10): P.append((x+r*cos(t)-cx,y+r*sin(t)-cy))
        return s.poly([(cx+x*cos(rot)-y*sin(rot),cy+x*sin(rot)+y*cos(rot)) for x,y in P],c,0)
    def line(s,pts,w,c,cap=True):
        m=s._m(); d=ImageDraw.Draw(m); q=[(x*M/100,y*M/100) for x,y in pts]; d.line(q,fill=255,width=int(w*M/100),joint='curve')
        if cap:
            for x,y in q: r=w*M/200; d.ellipse([x-r,y-r,x+r,y+r],fill=255)
        s._put(np.array(m),c); return s
    def arc(s,cx,cy,r,a0,a1,w,c,cap=True): return s.line([(cx+r*cos(t),cy+r*sin(t)) for t in np.linspace(a0*pi/180,a1*pi/180,60)],w,c,cap)
    def shade(s,pts,k=.82,r=1):            # darker side of what is already there
        m=s._m(); ImageDraw.Draw(m).polygon([(x*M/100,y*M/100) for x,y in pts],fill=255); q=(s.rnd(m,r).astype('f4')/255*(s.a>.5))[...,None]; s.c=s.c*(1-q)+s.c*k*q if k<=1 else s.c*(1-q)+(255-(255-s.c)/k)*q; return s
    def out(s,n,edge=6.2,col=BK):
        ys,xs=np.where(s.a>.5); x0,x1,y0,y1=xs.min(),xs.max(),ys.min(),ys.max(); e=edge*M/100; k=min((M-2*e-14)/max(x1-x0,1),(M-2*e-14)/max(y1-y0,1)); cx,cy=(x0+x1)/2,(y0+y1)/2
        A=np.array([[k,0,M/2-cx*k],[0,k,M/2-cy*k]],'f4'); c=np.where(s.a[...,None]>.01,s.c,np.array(col,'f4')); f=lambda v:cv2.warpAffine(v,A,(M,M),flags=cv2.INTER_LINEAR); a=f(s.a); c=f(c)
        r=int(e); o=cv2.dilate((a>.5).astype('u1'),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1))).astype('f4'); o=cv2.GaussianBlur(o,(0,0),1.6); q=np.minimum(a,1)[...,None]
        rgb=np.array(col,'f4')*(1-q)+c*q; im=np.dstack([rgb*o[...,None],o*255]); im=cv2.resize(im,(n,n),interpolation=cv2.INTER_AREA); al=im[...,3:]/255; rgb=np.where(al>.004,im[...,:3]/np.maximum(al,.004),np.array(col,'f4'))
        return Image.fromarray(np.dstack([rgb,im[...,3]]).clip(0,255).round().astype('u1'))
def man(c,dk,sk,dn):
    i=I(); i.poly([(38,56),(62,56),(66,95),(53,95),(50,70),(47,95),(34,95)],dn,1.5); i.poly([(30,32),(42,28),(58,28),(70,32),(80,56),(71,60),(63,46),(63,62),(37,62),(37,46),(29,60),(20,56)],c,2); i.shade([(50,27),(82,30),(82,62),(50,64)],.84); i.el(24.5,60,5,sk); i.el(75.5,60,5,sk); i.el(50,16,11.5,sk); i.poly([(38,15),(38.5,7),(50,2),(61.5,7),(62,15)],dk,1); return i
def gun(a,b,c):
    i=I(); i.poly([(8,26),(88,26),(92,30),(92,43),(8,43)],a,1.2); i.poly([(8,26),(88,26),(92,30),(92,33),(8,33)],b,.6); i.poly([(10,43),(62,43),(62,50),(44,52),(37,88),(12,88),(20,54)],c,2); i.line([(45,52),(47,62),(58,62),(61,49)],4.5,a); i.box(82,20,88,27,a,1); i.box(12,20,20,27,a,1)
    for x in(16,21,26): i.line([(x,30),(x,40)],1.8,BK)
    return i
def house(c,k): i=I(); i.box(68,14,79,38,k,1); i.box(20,46,80,92,c,2); i.poly([(50,8),(96,50),(88,56),(50,22),(12,56),(4,50)],k,1.5); i.poly([(50,20),(82,50),(18,50)],c,.6); i.box(54,60,70,92,BK,2); i.box(29,58,45,73,CRM,1.5); i.line([(37,58),(37,73)],2,BK,False); i.line([(29,65.5),(45,65.5)],2,BK,False); return i
def dragon(c,k):                              # coiled dragon
    i=I(); i.arc(50,52,33,-60,215,13,c); i.arc(50,52,29,-40,190,4,k); i.poly([(60,8),(88,14),(94,30),(82,34),(92,42),(70,44),(56,32)],c,2); i.poly([(62,10),(70,-2),(76,14)],c,.8); i.el(76,22,3.2,BK)
    for a in range(-20,200,28): t=a*pi/180; i.poly([(50+38*cos(t-.14),52+38*sin(t-.14)),(50+49*cos(t+.05),52+49*sin(t+.05)),(50+38*cos(t+.2),52+38*sin(t+.2))],k,.5)
    i.poly([(18,26),(30,20),(24,36)],c,1); i.line([(40,58),(52,46),(62,58),(50,68)],5,c); return i
def draw(n):
    i=I()
    if n=='tshirt': i.poly([(33,12),(42,17),(58,17),(67,12),(94,30),(84,48),(74,42),(74,90),(26,90),(26,42),(16,48),(6,30)],W,2).shade([(56,10),(96,28),(84,50),(74,42),(74,91),(60,91)],.84); i.poly([(38,14),(50,30),(62,14),(56,17),(44,17)],PNK,1); i.box(26,82,74,90,PNK,0)
    elif n=='truck': i.box(34,18,95,68,G1,3).shade([(34,50),(95,50),(95,70),(34,70)],.8); i.poly([(8,42),(16,28),(34,28),(34,68),(4,68),(4,50)],PNK,2); i.poly([(13,44),(19,33),(29,33),(29,44)],CYN,1); i.box(3,64,97,73,G3,2)
    elif n=='triadsCasino': i=dragon(YEL,ORG)
    elif n=='triads': i=dragon(RED,RDK)
    elif n=='tattoo': i.poly([(50,6),(60,30),(84,16),(72,40),(96,50),(72,58),(84,84),(60,70),(50,94),(40,70),(16,84),(28,58),(4,50),(28,40),(16,16),(40,30)],(206,190,246),1.5); i.el(50,50,16,BK); i.arc(50,50,9,30,300,5,PNK)
    elif n=='spray': i.box(24,38,62,94,GRN,5).shade([(46,36),(64,36),(64,96),(46,96)],.8); i.poly([(28,38),(34,28),(52,28),(58,38)],G1,1); i.box(36,16,52,28,W,2); i.box(24,56,62,72,W,0); i.el(43,64,5,GRN); [i.el(66+d*11,22+(k-1)*(5+d*5),2.6+d*.7,CYN) for d in range(3) for k in range(3)]
    elif n=='saveGame': i.poly([(8,8),(82,8),(92,18),(92,92),(8,92)],(120,70,216),3); i.box(26,8,72,40,W,1); i.box(54,13,65,35,(120,70,216),1); i.box(20,52,80,92,CRM,2); i.line([(29,64),(71,64)],4,G2); i.line([(29,76),(71,76)],4,G2)
    elif n=='runway': i.poly([(36,6),(64,6),(82,94),(18,94)],G3,1); [i.poly([(50-w,y),(50+w,y),(50+w*1.2,y+h),(50-w*1.2,y+h)],YEL,.6) for y,w,h in((13,2.6,11),(33,3.4,15),(58,4.6,22))]; i.line([(33,12),(21,90)],3.4,W); i.line([(67,12),(79,90)],3.4,W)
    elif n=='race': i.arc(25,28,14,60,300,7,ORG); i.arc(75,28,14,-120,120,7,ORG); i.poly([(26,10),(74,10),(71,42),(58,58),(42,58),(29,42)],YEL,1.5).shade([(54,8),(76,8),(72,44),(58,60),(54,60)],.84); i.box(44,56,56,76,ORG,1); i.box(28,76,72,90,(120,70,216),3); i.poly([(50+(11 if k%2==0 else 4.8)*sin(k*pi/5),31-(11 if k%2==0 else 4.8)*cos(k*pi/5)) for k in range(10)],W,.4)
    elif n=='propertyR': i=house(RED,RDK)
    elif n=='propertyG': i=house(GRN,GDK)
    elif n=='police': i.poly([(50,6),(64,14),(88,14),(88,48),(80,72),(50,95),(20,72),(12,48),(12,14),(36,14)],BLU,2).shade([(50,4),(90,10),(90,50),(80,74),(50,97)],.78); i.poly([(50+(25 if k%2==0 else 10.8)*sin(k*pi/5),48-(25 if k%2==0 else 10.8)*cos(k*pi/5)) for k in range(10)],YEL,.8)
    elif n=='pizza': i.poly([(10,24),(50,95),(90,24),(50,14)],YEL,1.5); i.arc(50,92,76,-121,-59,12,(206,132,64)); [(i.el(x,y,r,RED),i.el(x-1.5,y-1.5,r*.45,(248,110,110))) for x,y,r in((38,38,7.5),(62,42,7.5),(49,62,6.6))]; i.el(50,31,2.6,GDK); i.el(54,77,2.2,GDK)
    elif n=='modGarage': i.line([(30,72),(66,36)],17,RED); i.el(72,30,21,RED); i.poly([(70,34),(64,16),(84,-4),(108,20),(88,38)],BK,1); m=s_cut(i,[(71,33),(66,18),(84,-2),(106,18),(86,37)]); i.el(27,75,15,RED); s_cut(i,[(27+6.2*cos(t),75+6.2*sin(t)) for t in np.linspace(0,2*pi,30)]); i.shade([(30,95),(10,75),(70,36),(76,44)],.84)
    elif n=='mafiaCasino': i.poly([(50,6),(92,28),(50,50),(8,28)],W,1.6); i.poly([(8,30),(49,51),(49,95),(10,72)],G1,1.6); i.poly([(92,30),(51,51),(51,95),(90,72)],(214,208,232),1.6); i.el(50,28,8,RED,4.4); [i.el(x,y,3.9,BK,5.2,-.25) for x,y in((20,48),(38,76),(29,62))]; [i.el(x,y,3.9,BK,5.2,.25) for x,y in((62,62),(80,54),(62,82),(80,70))]
    elif n=='LocoSyndicate': i.el(50,42,38,CYN,34); i.box(31,58,69,90,CYN,5); i.el(34,46,10.5,BK); i.el(66,46,10.5,BK); i.poly([(50,55),(56,67),(44,67)],BK,.6); [i.line([(x,77),(x,90)],3,BK) for x in(40,50,60)]; i.shade([(64,4),(92,20),(92,70),(70,92),(64,92)],.86)
    elif n=='light': [i.line([(50+27*cos(a),50+27*sin(a)),(50+41*cos(a),50+41*sin(a))],8,ORG) for a in np.arange(8)*pi/4]; i.el(50,50,19.5,YEL)
    elif n=='impound': i.poly([(4,58),(12,42),(24,40),(34,20),(70,20),(82,40),(94,44),(96,66),(4,66)],BLU,2.5).shade([(2,54),(98,54),(98,68),(2,68)],.76); i.poly([(33,39),(39,26),(50,26),(50,39)],CYN,1); i.poly([(55,26),(67,26),(74,39),(55,39)],CYN,1); [(i.el(x,68,14,D),i.el(x,68,6.4,G1)) for x in(26,75)]; i.el(92,51,3.6,YEL)
    elif n=='hostpital': i.box(8,8,92,92,W,12); i.box(39,19,61,81,RED,2); i.box(19,39,81,61,RED,2)
    elif n=='gym': i.line([(12,50),(88,50)],8,G1); [(i.box(x,22,x+12,78,RED,3),i.box(x if x<50 else x+6,22,x+6 if x<50 else x+12,78,RDK,2)) for x in(26,62)]; [i.box(x,32,x+9,68,G2,2.5) for x in(16,75)]
    elif n=='girlfriend': i.el(31,34,22,RED); i.el(69,34,22,RED); i.poly([(11,42),(89,42),(79,60),(50,92),(21,60)],RED,1.5); i.shade([(70,10),(94,30),(92,46),(50,95),(48,88),(78,56)],.78); i.el(29,28,7,(255,150,160),4.6,-.7)
    elif n[:4]=='gang': i={'Y':lambda:man(YEL,D,SKN,ORG),'P':lambda:man((172,64,210),D,BRN,(92,34,128)),'N':lambda:man(BLU,D,SKN,BDK),'G':lambda:man(GRN,D,BRN,GDK),'B':lambda:man(CYN,D,SKN,(36,128,170))}[n[4]]()
    elif n=='Flag':
        i.line([(12,8),(12,94)],7,G1); 
        for r in range(4):
            for c in range(5): w=lambda x:4*sin(x/14.); x0,x1=17+c*15,32+c*15; y=12+r*13.5; i.poly([(x0,y+w(x0)),(x1,y+w(x1)),(x1,y+13.8+w(x1)),(x0,y+13.8+w(x0))],W if (r+c)%2 else D,0)
    elif n=='enemyAttack': i.line([(12,8),(12,94)],7,G1); i.poly([(17,10),(40,16),(64,10),(93,14),(82,36),(93,60),(64,56),(40,62),(17,56)],RED,1.5).shade([(17,36),(82,36),(94,62),(17,64)],.8); i.poly([(42,22),(48,33),(60,24),(55,37),(66,42),(54,45),(56,55),(47,47),(38,54),(40,43),(30,38),(41,34)],W,.5)
    elif n=='emmetGun': i=gun(G1,W,BRN)
    elif n=='ammugun': i=gun(G2,G1,D)
    elif n=='fire': i.poly([(52,4),(62,24),(74,34),(78,22),(90,52),(86,78),(68,95),(32,95),(13,78),(11,54),(24,34),(30,46),(38,26)],RED,3); i.poly([(52,34),(66,54),(74,70),(64,90),(38,90),(27,72),(36,58),(42,64)],ORG,3); i.poly([(51,58),(61,74),(56,90),(43,90),(38,76)],YEL,2.5)
    elif n=='diner': i.poly([(18,42),(82,42),(70,93),(30,93)],PNK,2).shade([(56,40),(84,40),(72,95),(56,95)],.8); i.el(30,36,13,W); i.el(52,28,17,W); i.el(72,37,12,W); i.box(16,38,84,47,W,4); i.el(53,9,6.4,RED); i.line([(70,24),(82,4)],4.5,CYN)
    elif n=='dateFood': [i.line([(x,8),(x,30)],5,W) for x in(18,29,40)]; i.poly([(15.5,28),(42.5,28),(38,44),(33,46),(25,46),(20,44)],W,1); i.line([(29,44),(29,90)],8,W); i.poly([(66,6),(80,12),(84,34),(80,54),(66,54)],G1,2); i.line([(71,54),(71,90)],9,W)
    elif n=='dateDrink': i.poly([(6,12),(94,12),(54,56),(46,56)],W,1); i.poly([(18,19),(82,19),(50,53)],CYN,.6); i.poly([(29,31),(71,31),(50,53)],PNK,.6); i.box(46,52,54,84,W,0); i.box(26,83,74,92,W,4); i.line([(60,26),(82,2)],3.6,YEL); i.el(61,27,6.4,GRN)
    elif n=='dateDisco': i.line([(50,0),(50,14)],4,G1); i.el(50,55,40,(140,120,220)); 
    elif n=='chicken': i.poly([(26,20),(30,6),(39,14),(46,2),(52,14),(62,8),(60,24),(28,30)],RED,1.6); i.poly([(26,30),(40,18),(60,20),(70,34),(72,58),(84,94),(16,94),(28,64)],YEL,3).shade([(14,72),(88,72),(88,96),(14,96)],.88); i.poly([(66,34),(96,44),(66,54)],ORG,1.2); i.el(55,34,6.6,W); i.el(57,35,3.4,BK); i.el(66,62,6,RED,9)
    elif n=='burgerShot': i.poly([(8,42),(12,24),(28,11),(50,7),(72,11),(88,24),(92,42)],(236,160,72),3); [i.el(x,y,2.9,CRM,2) for x,y in((34,22),(50,17),(66,22),(42,31),(59,31))]; i.poly([(5,44),(95,44),(95,51),(84,58),(72,51),(60,58),(48,51),(36,58),(24,51),(14,58),(5,51)],GRN,1.6); i.box(7,57,93,70,BRD,5); i.poly([(20,56),(78,56),(66,66)],YEL,.8); i.poly([(9,73),(91,73),(88,86),(78,92),(22,92),(12,86)],(236,160,72),2.5)
    elif n=='bulldozer': i.box(20,12,58,46,YEL,3); i.box(28,19,50,40,CYN,2); i.box(12,42,76,64,ORG,3); i.box(62,22,69,44,G2,1.5); i.poly([(80,36),(92,34),(88,60),(98,84),(82,84)],G1,1.5); i.line([(70,58),(84,62)],6,G2); i.box(8,64,76,90,D,12); [i.el(x,77,7,G1) for x in(22,42,62)]
    elif n=='boatyard': i.el(50,16,11,W); s_cut(i,[(50+4.8*cos(t),16+4.8*sin(t)) for t in np.linspace(0,2*pi,30)]); i.line([(50,26),(50,86)],10,W); i.line([(30,40),(70,40)],9,W); i.arc(50,50,37,15,165,10,W); i.poly([(4,64),(10,44),(28,60)],W,1); i.poly([(96,64),(90,44),(72,60)],W,1)
    elif n=='barbers': i.line([(66,6),(42,62)],9,G1); i.line([(34,6),(58,62)],9,W); [(i.el(x,77,16,RED),s_cut(i,[(x+8*cos(t),77+8*sin(t)) for t in np.linspace(0,2*pi,40)])) for x in(31,69)]; i.el(50,45,4,D)
    elif n=='airYard': i.poly([(50,4),(57,14),(58,36),(95,58),(95,68),(58,58),(56,80),(70,90),(70,96),(50,91),(30,96),(30,90),(44,80),(42,58),(5,68),(5,58),(42,36),(43,14)],W,1.6).shade([(50,2),(60,12),(98,56),(98,70),(72,98),(50,92)],.84); i.poly([(46,17),(54,17),(53,24),(47,24)],BLU,.8)
    else: return None
    if n=='dateDisco':
        yy,xx=np.mgrid[0:M,0:M]*100./M; r=np.hypot(xx-50,yy-55)/40; q=r<.985; lat=np.arcsin(np.clip((yy-55)/40,-1,1)); lon=np.arcsin(np.clip((xx-50)/np.maximum(40*np.cos(lat),.01),-1,1)); a,b=lat/(pi/8.),lon/(pi/7.); ia,ib=np.floor(a),np.floor(b); C=np.array([(255,96,168),(84,216,232),(200,184,250),(120,86,214),(250,248,255)],'f4')[((ia*3+ib*5+ia*ib)%5).astype(int)]; gap=(a-ia<.09)|(b-ib<.09); C=np.where(gap[...,None],np.array(D,'f4'),C*(1.08-.42*np.clip(r+.25*(xx+yy-105)/80,0,1))[...,None]); i.c=np.where(q[...,None],C,i.c)
    if n=='truck': [(i.el(x,75,11,D),i.el(x,75,5,G1)) for x in(23,76)]
    return i
def s_cut(i,pts):
    m=i._m(); ImageDraw.Draw(m).polygon([(x*M/100,y*M/100) for x,y in pts],fill=255); i.a=i.a*(1-np.array(m).astype('f4')/255); return i
def icon(n,size): i=draw(n); return None if i is None else i.out(size)
NAMES='tshirt truck triadsCasino triads tattoo spray saveGame runway race propertyR propertyG police pizza modGarage mafiaCasino LocoSyndicate light impound hostpital gym girlfriend gangY gangP gangN gangG gangB Flag fire enemyAttack emmetGun diner dateFood dateDrink dateDisco chicken burgerShot bulldozer boatyard barbers ammugun airYard'.split()
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    S=Image.new('RGB',(11*150,4*180),(74,46,122)); d=ImageDraw.Draw(S)
    with ProcessPoolExecutor(8) as ex:
        for k,(n,im) in enumerate(zip(NAMES,ex.map(icon,NAMES,[128]*len(NAMES)))): x,y=k%11*150+11,k//11*180+16; S.paste(im,(x,y),im); s=im.resize((32,32),Image.LANCZOS); S.paste(s,(x+48,y+130),s); d.text((x,y-14),n,fill='white')
    S.save('ikonlar.png')
