# -*- coding: utf-8 -*-
"""friends of the story: Topal Mahallesi (Grove), Ejderler (Triads) and the named characters"""
from pk import *
J={}
def ped(f): J[f.__name__]=f; return f
GR=(38,124,62); GD=(16,54,30); CR=(238,230,206); LAC=(28,28,34)
def L(p,*ids,f=None,soft=1.2):
    """mask: whole cloth pieces by their number (see flab*.png)"""
    M=(np.isin(p.q['lab'],ids)&p.q['near']).astype('f4')
    if f is not None: M*=cv2.GaussianBlur(np.asarray(f).astype('f4'),(0,0),soft)
    return M
def calm(p,s=7,k=.3):
    """forget the old weave or print, keep the folds"""
    b=cv2.GaussianBlur(p.lum,(0,0),s); p.base=b+k*(p.lum-b); return p
def ic(k,c=W,c2=K,n=400):
    S=2; N=n*S; im=Image.new('RGBA',(N,N),(0,0,0,0)); d=ImageDraw.Draw(im); C=c+(255,); B=c2+(255,); q=lambda P:[(x*N/100,y*N/100) for x,y in P]; e=lambda x0,y0,x1,y1,f:d.ellipse([v*N/100 for v in(x0,y0,x1,y1)],fill=f); r=lambda x0,y0,x1,y1,f,R=0:d.rounded_rectangle([v*N/100 for v in(x0,y0,x1,y1)],R*N/100,fill=f)
    if k=='paw':
        for cx,cy,a,b,t in((16,44,11,15,-18),(37,22,12,17,-6),(63,22,12,17,6),(84,44,11,15,18)):
            g=Image.new('RGBA',(N,N),(0,0,0,0)); ImageDraw.Draw(g).ellipse([v*N/100 for v in(cx-a,cy-b,cx+a,cy+b)],fill=C); im.alpha_composite(g.rotate(-t,Image.BICUBIC,center=(cx*N/100,cy*N/100)))
        d=ImageDraw.Draw(im); e(28,44,72,84,C); e(20,62,50,94,C); e(50,62,80,94,C); r(34,62,66,90,C,6)
    elif k=='ejder':
        e(1,1,99,99,C); e(6,6,94,94,B); e(9,9,91,91,C); e(11,11,89,89,B); ft=ImageFont.truetype(FD+'msyhbd.ttc',int(.56*N)); b=ft.getbbox('龍'); d.text(((N-b[2]-b[0])/2,(N-b[3]-b[1])/2),'龍',font=ft,fill=C)
    elif k=='bear':
        e(6,8,38,40,C); e(62,8,94,40,C); e(14,16,30,32,B); e(70,16,86,32,B); e(8,14,92,94,C); e(29,40,39,50,B); e(61,40,71,50,B); e(32,54,68,84,B); e(35,57,65,81,C); e(43,58,57,67,B); d.arc([.40*N,.62*N,.60*N,.76*N],20,160,fill=B,width=N//50)
    elif k=='gear':
        for i in range(8):
            a=i*np.pi/4; u=np.array([np.cos(a),np.sin(a)]); v=np.array([-u[1],u[0]]); d.polygon(q([tuple(50+30*u+10*v-50+50),tuple(50+49*u+7*v),tuple(50+49*u-7*v),tuple(50+30*u-10*v)]),fill=C)
        e(12,12,88,88,C); e(32,32,68,68,B); e(38,38,62,62,C)
    elif k=='peace':
        e(2,2,98,98,C); e(12,12,88,88,(0,0,0,0)); r(45,6,55,94,C); [d.line(q([(50,50),(50+s*30,80)]),fill=C,width=N//10) for s in(-1,1)]
    elif k=='plak':
        e(2,2,98,98,C); e(5,5,95,95,B); [d.ellipse([v*N/100 for v in(x,x,100-x,100-x)],outline=C,width=N//220) for x in(12,18,24)]; e(32,32,68,68,C); e(46,46,54,54,B)
    elif k=='smile':
        e(2,2,98,98,C); e(30,24,41,48,B); e(59,24,70,48,B); d.arc([.20*N,.26*N,.80*N,.82*N],10,170,fill=B,width=N//18)
    elif k=='dog':
        d.polygon(q([(10,8),(34,20),(24,56),(6,44)]),fill=C); d.polygon(q([(90,8),(66,20),(76,56),(94,44)]),fill=C); d.polygon(q([(24,18),(76,18),(82,52),(66,84),(50,96),(34,84),(18,52)]),fill=C)
        for s in(-1,1): d.polygon(q([(50+s*8,48),(50+s*28,36),(50+s*24,52)]),fill=B); d.polygon(q([(50+s*20,60),(50+s*32,58),(50+s*18,80),(50+s*20,70)]),fill=B)
        d.polygon(q([(40,64),(60,64),(50,76)]),fill=B); d.line(q([(50,76),(50,86)]),fill=B,width=N//40); d.polygon(q([(47,18),(53,18),(50,44)]),fill=B)
    return im.resize((n,n),Image.LANCZOS)
# ---------------- TOPAL MAHALLESİ (Grove Street)
def mah(c=CR): return stack([(txt('TOPAL','I',c,GD,7,arc=.08),1.),(ic('paw',c),.42),(txt('MAHALLESİ','D',c),.86)],.035)
@ped
def fam1(p): p.dye(np.maximum(L(p,0),p.r((137,17,201,236),f=(p.lum<140)&~p.skin()&((p.o[...,1]>p.o[...,0]*1.25)&(p.sat>20)))*(1-L(p,5,7,8))),GR,1.); p.put(stack([(txt('TOPAL','I',CR,GD,7,arc=.08),1.),(ic('paw',CR),.5)],.03),'F',1.34,.25).put(mah(),'B',1.33,.26,cx=-.02).dye(p.r((0,309,105,512)),(40,40,46),.9)
@ped
def fam2(p):
    calm(p,9,.2); p.flat((128,0,256,45),(131,45,256,187)); f=(p.lum<120)&~p.skin(); p.dye(p.r((0,0,256,187),f=f),p.plaid(GR,GD,(232,220,170),.085),.7); p.dye(L(p,0),(52,48,44),.9)
@ped
def fam3(p):
    p.wipe((19,101,116,136),(86,146,114,182),(172,30,226,78)); M=L(p,0,f=(p.o[...,1]>p.o[...,0]*1.12)&(p.lum>50)); p.dye(M,GR,.9); p.put(stack([(txt('TOPAL','I',CR,GD,7),1.),(txt('1','I',CR,GD,7),.22)],.04),'F',1.27,.20).put(stack([(txt('TOPAL','I',CR,GD,7),1.),(txt('1','I',CR,GD,7),.36)],.04),'B',1.31,.23)
    cap=p.r((0,214,116,252)); p.a=p.a*(1-cap[...,None])+np.array([24,60,34])*cap[...,None]; p.uvput(txt('TOPAL','O',W),18,219,98,246); p.dye(L(p,1),LAC,.9)
@ped
def sweet(p):
    calm(p,5,.6); p.dye(L(p,0,8,10),GR,.8,hi=1.5); p.dye(L(p,8,10),CR,.8,hi=1.3); p.dye(L(p,0)*np.maximum(p.r((30,384,140,393)),p.r((30,402,140,411))),CR,.6); p.uvput(ic('paw',CR,GD),71,268,101,338); p.dye(p.r((144,373,176,505)),GR,.8,hi=1.4); p.dye(p.r((0,424,35,512)),GR,.2); p.uvput(ic('paw',CR).rotate(90),4,448,29,492)
# ---------------- family and crew
TQ=(30,160,166); TD=(12,72,84)
@ped
def cesar(p):
    f=(p.wr<.27)&(p.lum>90); T=L(p,0,f=f,soft=1.4); p.dye(T,TQ,1.2); p.dye(T*p.lin(p.z-1.165-.25,.5,.035),(240,196,60),.8); p.put(stack([(txt('SEZAR','R',W,TD,7,arc=.07),1.),(icon('swap',W,TD),.40)],.03),'B',1.32,.23).put(icon('swap',W,TD),'F',1.30,.085); p.dye(L(p,2),(38,44,56),.8)
@ped
def kendl(p):
    p.wipe((12,338,66,446),(62,460,84,490),(96,296,168,432)); V=(150,72,178); VD=(58,24,78); J_=np.maximum(L(p,0,f=~p.skin()),p.r((0,0,128,136))); p.dye(J_,V,.45,hi=1.5); p.dye(J_*p.lin(p.z-.80-.25,.5,.025)*(p.z<1.1),W,.4); p.put(txt('1','I',W,VD,8),'F',1.22,.075).put(stack([(txt('KANDİL','I',W,VD,6),1.),(txt('1','I',W,VD,8),.34)],.05),'B',1.24,.22); p.dye(L(p,3,f=p.lum>60),(232,214,236),.9)
@ped
def ogloc(p):
    G=(222,172,50); P=(92,36,128); p.dye(L(p,1,f=~((p.o[...,2]>p.o[...,0])&(p.lum>60))),P,.8,hi=1.5); p.dye(p.r((214,286,222,512)),G,.5); p.dye(L(p,8,3,f=~p.skin()&(p.o[...,2]>p.o[...,0]*.95)),G,.7,hi=1.4)
@ped
def maddogg(p):
    G=(226,178,64); p.wipe((52,290,86,324) if 0 else (162,288,228,326)); p.dye(L(p,1,3),LAC,.8,hi=1.7).dye(L(p,4),(184,138,40),.8,hi=1.5); q=stack([(txt('ÇILGIN KÖPEK','I',G,arc=.07),1.),(ic('dog',G,LAC),.55)],.03); p.put(q,'F',1.34,.25).put(stack([(ic('dog',G,LAC),.66),(txt('ÇILGIN KÖPEK','I',G),1.),(txt('HAVLAR DA ISIRIR DA','D',W),1.)],.035),'B',1.33,.28); p.dye(L(p,2),(44,48,62),.9)
def ayi(p):
    calm(p,9,.2); O=(206,112,36); D=(84,44,22); M=np.maximum(L(p,2,3,4,5,11),p.r((34,8,96,79))); p.flat((34,8,96,79)); p.dye(M,p.plaid(O,D,(244,220,160),.11),.7); p.put(stack([(ic('bear',(250,232,190),D),.66),(txt('KOCA AYI','C',(250,232,190),D,10),1.)],.03),'B',1.30,.30 if p.m=='bb' else .27)
@ped
def bb(p): ayi(p)
@ped
def bbthin(p): ayi(p)
@ped
def emmet(p):
    M=np.maximum(L(p,0,2,4,13,15,14),p.r((0,2,128,136))); f=(cv2.GaussianBlur(p.lum,(0,0),3)<150); p.dye(M*cv2.GaussianBlur(f.astype('f4'),(0,0),1.2),(186,124,40),.8,hi=1.5); p.put(stack([(txt('EMMİ','B',(50,28,14)),.8),(ic('gear',(50,28,14),(186,124,40)),.34),(txt('HIRDAVAT','B',(50,28,14)),1.)],.035),'B',1.31,.25,cx=-.02); p.dye(L(p,7),(32,48,84),.8,hi=1.5)
# ---------------- EJDERLER (Triads)
RD=(142,22,28); G=(224,176,70)
def ejd(c=G,b=RD,t='EJDERLER'): return stack([(ic('ejder',c,b),.66),(txt(t,'Y',c),1.)],.035)
@ped
def wuzimu(p): dot=p.r((45.5,470,49.5,477)); p.dye(L(p,0,3,f=~p.skin())*(1-dot),RD,.6,hi=1.6).dye(L(p,5,f=(p.lum<70)),LAC,.6); p.put(ejd(t='VUZİ'),'B',1.32,.24).put(ic('ejder',G,RD),'F',1.35,.065,cx=.095)
@ped
def suzie(p): JD=(22,92,72); dot=p.r((45.5,470,49.5,477)); p.dye(np.maximum(L(p,0),p.r((0,0,139,94)))*(1-dot)*cv2.GaussianBlur((~p.skin()&(p.lum<90)).astype('f4'),(0,0),1.2),JD,.6,hi=1.6); p.put(ejd(b=JD,t='SUZİ'),'B',1.32,.24).put(ic('ejder',G,JD),'F',1.35,.065,cx=.095)
@ped
def triada(p): p.dye(L(p,0,f=~p.skin()),LAC,.6,hi=1.6).dye(L(p,3),RD,.6,hi=1.6); p.put(ejd(b=LAC),'B',1.31,.26).put(ic('ejder',G,LAC),'F',1.34,.065,cx=.095)
@ped
def triadb(p): p.dye(L(p,0,f=~p.skin()),RD,.6,hi=1.6).dye(L(p,3),LAC,.6,hi=1.6); p.put(ejd(),'B',1.31,.26).put(ic('ejder',G,RD),'F',1.34,.065,cx=.095)
@ped
def triboss(p): p.flat((96,1,254,62),(203,267,250,335)); C=(222,214,196); p.dye(L(p,3,4,5,7,f=(p.lum<95)),p.vstr(C,(176,136,60),.03,.0026),.8,hi=1.4); p.dye(L(p,2),RD,.6,hi=1.6); p.dye(L(p,1),(52,46,42),.8)
# ---------------- friends on the way
@ped
def zero(p):
    O=(226,112,34); p.wipe((208,18,238,44),(38,66,58,112)); tee=L(p,7,f=(p.sat<22)&(p.lum<90)); o=cv2.GaussianBlur(p.o,(0,0),5); V=np.maximum(L(p,1,6,12,f=o[...,0]<o[...,1]*1.15),L(p,4,5,7,f=(o[...,1]>o[...,2]*1.12)&(o[...,0]<o[...,1]*1.1),soft=2)); p.dye(V,O,.9,hi=1.5); p.put(stack([(txt('SIFIR','I',W,LAC,8),1.),(txt('KUMANDA BENDE','D',LAC),1.)],.05),'B',1.36,.20,cx=-.03); p.dye(L(p,9),(70,34,110),.8,hi=1.5); p.put(txt('0','I',(250,220,70)),'F',1.27,.055); p.dye(L(p,2),(52,46,74),.8)
@ped
def truth(p):
    calm(p,9,.25); p.flat((11,6,94,96)); c=np.where(np.abs(p.ny)>.25,p.x,p.c); a=np.arctan2(p.z-1.30,c+1e-6); r=np.hypot(c,p.z-1.30); t=((a/(2*np.pi)*2+r*4.2+.05*np.sin(r*70))%1)*6; C=np.array([(206,44,60),(236,134,40),(244,208,64),(62,160,84),(44,110,188),(134,62,164),(206,44,60)],'f4'); i=np.floor(t).astype(int).clip(0,5); fr=(t-i)[...,None]; fr=fr*fr*(3-2*fr); T=(C[i]*(1-fr)+C[i+1]*fr).astype('f4')
    M=np.maximum(L(p,0,2,3),p.r((8,2,98,100))*(1-L(p,7,9,11))); p.dye(M,T,.8); p.put(stack([(ic('peace',W),.62),(txt('HAKİKAT','B',W,(40,20,60),9),1.)],.035),'B',1.36,.29); p.dye(L(p,1),(88,62,44),.9)
@ped
def torino(p):
    N=(40,42,50); p.dye(L(p,1,2,4,f=(p.lum<70)&~p.skin()&(p.wr<.35)),N,.7,hi=1.6); p.dye(L(p,1,7,f=(p.wr>.35)&(p.lum<110)&(p.sat>30)),(228,178,50),.8,hi=1.5); p.put(stack([(txt('GİZLİ','B',W),1.),(txt('AJAN','B',W),.8),(txt('LÜTFEN TANIMAYIN','D',G),1.)],.05),'B',1.34,.27); p.dye(L(p,3),(66,60,56),.8)
@ped
def rose(p):
    P=(226,140,160); Q=(52,168,170); calm(p,3,.45); p.dye(L(p,2,3,4,12,f=(cv2.GaussianBlur(p.lum,(0,0),2)<75)&~((p.o[...,0]>60)&p.skin())),P,.6,hi=1.4); p.dye(L(p,9,10,13,f=p.lum<80),Q,.7,hi=1.5); p.put(stack([(txt('İTİRAZIM VAR!','B',(92,24,58)),1.),(txt('AV. ROZENBERG','D',(92,24,58)),.8)],.05),'B',1.34,.29); p.dye(L(p,1),(232,226,214),.9,hi=1.25)
@ped
def paul(p):
    f=(p.o[...,2]>p.o[...,0]*1.07)&(p.lum<190); p.dye(L(p,2,f=f),(58,20,30),.9,hi=1.5); p.dye(L(p,3,9),(58,20,30),.9,hi=1.5); p.put(stack([(ic('plak',G,LAC),.58),(txt('KENT PAUL','B',G),1.),(txt('PLAK VE PALAVRA','D',W),.95)],.035),'B',1.30,.26)
@ped
def maccer(p):
    P=(104,50,160); Y=(240,206,50); p.wipe((6,66,92,90),(160,366,254,398),(72,220,102,264)); p.dye(L(p,1,2),P,.9).dye(L(p,4),Y,.9); T=L(p,1,2); p.dye(T*p.lin(p.z-1.14-.25,.5,.035),Y,.5); p.put(stack([(ic('smile',Y,P),.46),(txt('MAKIR','I',W,LAC,6),1.)],.04),'B',1.34,.25).put(ic('smile',Y,P),'F',1.33,.07,cx=.085); p.dye(L(p,5,f=~p.skin()),Y,.8)
def usta(p,name,body,back,legs,arm):
    O=(216,96,24); p.wipe((58,40,87,60)); f=~p.skin()&(p.o[...,2]>p.o[...,0]*1.05); p.dye(L(p,body,back,legs,arm,f=f),O,.9,hi=1.5); p.dye(L(p,body,back)*p.lin(p.z-1.075-.25,.5,.03)*(p.z<1.3),LAC,.6); p.put(stack([(ic('gear',LAC,O),.36),(txt('TOPAL','B',W),1.),(txt('OTO TAMİR','B',LAC),1.)],.04),'B',1.35,.26); p.put(badge(name,bg=(240,234,220),c=LAC,f='D',h=190),'F',1.425,.105,cx=.095)
@ped
def dwayne(p): usta(p,'DUVEYN',1,2,3,6)
@ped
def jethro(p):
    usta(p,'CETRO',3,2,0,5); p.dye(p.r((8,192,108,318),f=(p.o[...,2]>p.o[...,0]*1.15)&(p.lum<150)),(216,96,24),.4,hi=1.4); p.dye(p.r((98,228,150,350),f=(p.o[...,0]>p.o[...,1]*2.2)&(p.lum>40)),(36,36,42),.4,hi=1.5)
@ped
def cat(p):
    R_=(150,20,34); f=(p.lum<60)&(p.wr<.32); p.dye(L(p,1,2,f=f,soft=1.5),R_,.55,hi=1.8); p.put(txt('KATALİNA','I',W),'B',1.19,.16,cx=-.02); p.dye(L(p,0,f=~p.skin()),(34,30,36),.7,hi=1.7)
