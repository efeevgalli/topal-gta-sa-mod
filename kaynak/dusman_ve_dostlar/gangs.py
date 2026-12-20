# -*- coding: utf-8 -*-
from pk import *
J={}
def ped(f): J[f.__name__]=f; return f
def dark(h): h[...,2]*=.9; return h
# ---------------- BALLILAR (Ballas): purple, honeycomb, bee
HON=(238,184,52); DP=(86,30,122); LP=(128,58,172)
def ballogo(c=HON): return stack([(txt('BALLILAR','I',c,K,6,arc=.10),1.),(icon('bee',c,(52,14,78)),.62),(txt('HER YER BAL','D',W),.62)],.03)
@ped
def ballas1(p):
    M=p.r((0,62,135,332),f=p.lum>70); p.flat((0,80,135,332)); p.dye(M,p.hexa(LP,(222,168,60),.034,.005,fade=((1.22-p.z)/.3).clip(0,1)*.9),1.1)
    p.uvput(icon('bee',HON,(52,14,78)),53,159,83,193); p.dye(p.r((0,333,106,497)),(34,28,42),.8).dye(p.r((49,333,57,485)),HON,.6)
@ped
def ballas2(p):
    J_=p.r((0,0,136,266),(136,0,256,188),f=(p.lum<150)&~p.skin())
    p.dye(J_,DP,.75,hi=1.45).dye(p.r((0,326,106,512)),(30,26,38),.75)
    p.uvput(ballogo(),160,70,236,150,flip=Image.FLIP_LEFT_RIGHT).uvput(icon('bee',HON,(52,14,78)),82,112,106,136)
@ped
def ballas3(p):
    p.wipe((138,50,240,110)); J_=p.r((0,0,256,187),f=p.lum<150); p.flat((0,0,128,45),(128,0,256,45),(0,45,131,187),(131,45,256,187))
    p.dye(J_,p.hexa(LP,(232,178,56),.036,.0055,fade=((p.z-1.30)/.12).clip(0,1)*.9),.8,hi=1.4).dye(p.r((0,0,256,187),f=p.lum>=150),(238,196,90),.5)
    p.uvput(stack([(txt('BALLILAR','I',HON,K,8),1.),(txt('HER YER BAL','D',W),.7)],.04),152,112,238,146).uvput(icon('bee',HON,(52,14,78)),84,112,108,136)
    p.dye(p.r((0,262,132,512)),(46,42,54),.9)
# ---------------- VAGONLAR (Vagos): yellow, black, railway
YEL=(240,190,24); BK=(32,30,32)
def haz(p,per=.07): return p.two(YEL,BK,p.lin(p.c+p.z,per,per/2))
def tank(p): return p.r((0,0,136,262),f=p.wr<.27,soft=1.6)
def vaglogo(c=BK,c2=YEL): return stack([(icon('train',c,c2),.50),(txt('VAGONLAR','X',c,sp=4),1.)],.03)
@ped
def lsv1(p):
    p.dye(p.r((0,262,136,463)),YEL,.75,hi=1.4).dye(p.r((60,276,72,463)),BK,.7); p.dye(p.r((0,258,136,274)),haz(p),.4)
@ped
def lsv2(p):
    p.dye(tank(p),YEL,1.2); p.put(vaglogo(),'F',1.31,.20).put(vaglogo(),'B',1.33,.23); p.dye(p.r((0,320,104,512)),BK,.8).dye(p.r((46,336,55,512)),YEL,.6)
@ped
def lsv3(p):
    p.dye(tank(p),BK,1.1,lo=.5); p.dye(tank(p)*p.lin(p.z-1.11,.5,.04),YEL,1.); p.put(vaglogo(YEL,BK),'F',1.30,.19).put(vaglogo(YEL,BK),'B',1.33,.22); p.dye(p.r((0,320,104,448)),YEL,.9,hi=1.35); p.dye(p.r((0,436,104,448)),haz(p,.05),.4); p.flat((0,449,104,512)); p.dye(p.r((0,449,104,512)),p.hstr((234,232,226),BK,.16,.014,.05),.4)
# ---------------- AZ TAKAS (Aztecas): turquoise, swap arrows
TQ=(32,172,176); TD=(14,84,94)
def azlogo(c=W): return stack([(txt('AZ TAKAS','R',c,K,5,arc=.08),1.),(icon('swap',c,TD),.46),(txt('AL GÜLÜM VER GÜLÜM','D',c),.9)],.035)
@ped
def vla1(p):
    keep=p.base.copy(); p.base=60+.35*(p.lum-cv2.GaussianBlur(p.lum,(31,1),0)); p.flat((0,0,136,130),(0,130,136,262)); p.dye(p.r((0,0,136,262)),p.plaid(TQ,TD,W,.105),.8); p.base=keep; p.dye(p.r((0,322,104,512)),(34,42,50),.9)
@ped
def vla2(p):
    p.wipe((0,145,60,215)); J_=p.r((0,0,136,262),(136,55,188,235),f=p.lum<110); p.dye(J_,TQ,.55,hi=1.35); p.uvput(azlogo().transpose(Image.FLIP_LEFT_RIGHT).rotate(90,expand=True),30,160,92,244)
    p.dye(p.r((0,322,104,512)),(40,42,48),.9); cap=p.r((206,62,256,186)); p.a=p.a*(1-cap[...,None])+np.array([22,24,26])*cap[...,None]; p.uvput(txt('AZ TAKAS','O',W).rotate(90,expand=True),213,70,246,180)
@ped
def vla3(p):
    p.flat((0,0,136,118),(0,118,136,262)); M=p.r((0,0,136,262),(136,56,256,140),f=p.lum>60); p.dye(M,p.two(W,TQ,((p.z-1.15)/.004).clip(0,1).astype('f4')),1.); p.dye(M*p.lin(p.z-1.135-.25,.5,.03),TD,1.); p.put(txt('10','I',TD,W,7),'F',1.28,.15).put(stack([(txt('TAKAS','I',W,TD,6),1.),(txt('10','I',W,TD,6),.85)],.04),'B',1.31,.21).dye(p.r((0,322,102,448)),TD,.9); p.flat((0,449,104,512)); p.dye(p.r((0,449,104,512)),p.hstr((238,238,240),TQ,.17,.02,.02),.4)
# ---------------- RIFATLAR (Rifa): royal blue, moustache
RB=(40,84,190); RD=(20,34,84)
def blue(h): m=(h[...,0]>150)&(h[...,0]<215); h[...,0]=np.where(m,h[...,0]+38,h[...,0]); h[...,2]*=np.where(m,.9,1); return h
def riflogo(c=W): return stack([(txt('RIFATLAR','R',c,arc=.07),1.),(icon('mus',c),.62),(txt('USTA İŞİ','D',c),.5)],-.03)
def band(p,*R): p.hue(p.r(*R),blue)
@ped
def sfr1(p):
    band(p,(136,0,256,58)); T=p.r((0,0,136,262),f=(p.wr<.27)&(p.lum>75),soft=1.4); p.dye(T,p.hstr((236,236,232),RB,.075,.037),1.1); p.dye(p.r((0,322,102,512)),RD,.8)
@ped
def sfr2(p):
    band(p,(136,0,256,58)); V=p.r((0,0,136,262),f=(p.lum<105)&(p.wr<.3)); p.dye(V,RB,.7,hi=1.4); p.put(riflogo(),'B',1.25,.28).put(icon('mus',W),'F',1.30,.07,cx=-.115); p.dye(p.r((0,322,102,512)),(30,32,40),.8)
@ped
def sfr3(p):
    band(p,(136,0,256,58)); p.flat((0,0,136,130),(0,130,136,262),(136,58,256,118)); S=p.r((0,0,136,262),(136,58,256,118),f=(p.lum>62)); p.dye(S,p.plaid((70,116,214),RD,(236,236,240),.085),1.1); p.dye(p.r((0,322,104,512)),(40,42,54),.8)
# ---------------- LİMAN TAYFASI (Da Nang): red, sailor stripes, anchor
SR=(184,30,34); NV=(22,34,66)
def limlogo(c=W): return stack([(txt('LİMAN TAYFASI','B',c,arc=.07),1.),(icon('anchor',c),.5)],.03)
@ped
def dnb1(p):
    p.wipe((120,312,240,358)); p.flat((0,276,120,512),(120,276,256,512)); p.dye(p.r((0,276,256,512),f=~p.skin()),p.hstr((232,230,224),SR,.08,.04),1.1); p.put(icon('anchor',NV),'F',1.30,.09,cx=.085); p.dye(p.r((0,0,128,197)),NV,.7,hi=1.5)
@ped
def dnb2(p):
    p.wipe((168,262,220,292)); p.dye(p.r((0,254,256,357)),SR,.55,hi=1.4); p.put(limlogo(),'B',1.29,.31).put(icon('anchor',W),'F',1.34,.07,cx=.09); p.dye(p.r((0,357,256,512)),NV,.9)
@ped
def dnb3(p):
    keep=p.base.copy(); R=p.r((0,0,176,222))>.5; p.base=np.where(R,60+.25*(p.lum-cv2.GaussianBlur(p.lum,(0,0),6)),p.base); p.dye(p.r((0,0,178,222)),p.tile(icon('anchor',(226,180,80)),.07,SR,size=.62),.9); p.base=keep; p.dye(p.r((178,0,256,222)),NV,.8); p.dye(p.r((0,336,140,512)),(28,28,34),.8)
# ---------------- BABALAR (mafia): burgundy, black, gold crest
BU=(112,18,34); CH=(38,36,42); CG=(214,168,70)
def baba(c=CG): return stack([(icon('crest',c,(44,10,18)),.56),(txt('BABALAR','Y',c),1.)],.03)
@ped
def vmaff1(p): p.dye(p.r((0,0,136,292),(136,0,186,102),f=~p.skin()),BU,.8,hi=1.5); p.put(icon('crest',CG,(44,10,18)),'F',1.33,.085,cx=.09).put(baba(),'B',1.27,.25).dye(p.r((0,294,110,512)),CH,.8)
@ped
def vmaff2(p): B=p.r((0,0,136,294),(136,55,188,232),f=p.lum<150); p.dye(B,BU,.6,hi=1.6); p.dye(p.r((136,55,188,232)),CH,.8); p.put(baba(),'B',1.24,.27).put(icon('crest',CG,(44,10,18)),'F',1.32,.075,cx=.1).dye(p.r((0,294,110,512)),(30,28,32),.8)
@ped
def vmaff3(p): p.flat((0,0,160,68),(0,68,136,270),(136,74,256,184)); p.dye(p.r((0,0,162,270),(136,56,256,184),f=(p.lum<70)&~p.skin()),p.vstr(BU,(190,120,70),.03,.0026),.7,hi=1.6); p.dye(p.r((0,274,110,512),f=p.lum<150),CH,.9)
@ped
def vmaff4(p):
    L=p.r((0,0,130,296),(52,296,108,512),f=(p.wr>.12)); p.dye(L,CH,.8,hi=1.7); p.dye(p.r((30,96,108,296),(0,384,52,512),f=p.wr<.02),BU,1.); p.dye(p.r((130,0,256,218)),(74,66,70),.9); p.put(baba(),'B',1.27,.20,cx=-.008)
@ped
def maffa(p): p.flat((0,0,136,146),(0,146,136,318),(136,60,206,228),(0,318,106,512)); p.dye(p.r((0,0,136,318),(136,60,206,228),(0,318,106,512),f=(p.lum<75)&~p.skin()),p.vstr(CH,(150,146,150),.028,.0024),.7,hi=1.6); p.put(icon('crest',CG,(44,10,18)),'F',1.33,.055,cx=.115)
@ped
def maffb(p): p.dye(p.r((0,0,136,298),(136,60,202,226),f=p.wr<.4),BU,.9,hi=1.7); p.dye(p.r((54,140,84,298)),(224,206,168),.8); p.put(baba(),'B',1.16,.26).dye(p.r((0,298,108,512)),CH,1.)
@ped
def mafboss(p): p.flat((0,0,130,118),(0,118,130,296),(130,0,256,218)); S=p.r((0,0,130,296),(130,0,256,218),(52,400,106,512),f=(p.lum<150)&(p.wr<.1)); p.dye(S,(84,14,28),.9,hi=1.5)
