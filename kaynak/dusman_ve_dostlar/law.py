# -*- coding: utf-8 -*-
from pk import *
J={}
def ped(f): J[f.__name__]=f; return f
NAV=(34,42,84); SIL=(214,218,222); LAC=(30,30,36); STAR=(230,190,80)
def cop(p,shirt,pants,word,ink,sub='',band=None,stripe=None,star=STAR,tie=None,sl=None,vt=110):
    """uniform of the three city forces and the two sheriffs: the same cut, so the same boxes"""
    S=p.r((0,0,143,288),f=~((p.r((48,116,92,178))>.5)&(p.lum>vt)|p.part('head'))); E=p.r((143,64,256,158),f=~p.part('head')); keep=p.base.copy(); p.base=p.lum; p.dye(S,shirt,.8,hi=1.5,amb=20).dye(E,sl or shirt,.8,hi=1.5,amb=20)
    p.dye(p.r((0,311,115,475),f=~p.part('head')),pants,.8,hi=1.5,amb=20)
    if stripe: p.dye(p.r((44,311,52,475)),stripe,.5)
    if band:
        T=p.part('spine','chest','pelvis','belly')*S; p.dye(T*p.lin(p.z-1.135-.25,.5,.045),band,.7); p.dye(T*p.lin(p.z-1.135-.25,.5,.012),ink,.7)
    p.put(stack([(txt(word,'B',ink),1.)]+([(txt(sub,'D',ink),.8)] if sub else []),.05),'B',1.37,.27)
    p.put(badge(word,'',bg=LAC,c=W),'F',1.315,.075,cx=-.085); B=icon('star',star,LAC); p.put(B,'R',1.40,.075,nmin=.05).put(B,'L',1.40,.075,nmin=.05); return p
@ped
def lapd1(p): cop(p,NAV,(26,30,54),'POLİS',W,'TOPAL CITY',SIL,(120,150,210)); p.uvput(icon('star',STAR,LAC),57,476,97,512)
@ped
def sfpd1(p): cop(p,(120,158,206),(28,34,62),'POLİS',(24,32,70),'TOPAL CITY',None,(120,158,206))
@ped
def lvpd1(p): cop(p,(214,214,212),(32,32,38),'POLİS',(24,24,30),'TOPAL CITY',None,STAR,vt=196)
@ped
def csher(p): cop(p,(160,130,82),(74,50,32),'ŞERİF',(60,36,20),'KIRSAL BÖLGE',None,(160,130,82))
@ped
def dsher(p): cop(p,(96,102,62),(170,150,108),'ŞERİF',(238,222,170),'ÇÖL BÖLGESİ',None,(96,102,62),vt=196)
@ped
def lapdm1(p):
    J_=p.r((0,0,140,285),f=p.lum<110); L=p.r((140,50,200,195)); p.dye(J_,(44,66,140),.6,hi=1.7).dye(L,SIL,.6,hi=1.5); p.dye(p.r((0,0,140,285),f=p.lum<110)*p.lin(p.z-1.12-.25,.5,.05),SIL,.6,hi=1.4); p.put(stack([(txt('POLİS','B',W),1.),(txt('MOTORLU TİM','D',W),.8)],.05),'B',1.34,.27).put(badge('POLİS',bg=LAC),'F',1.33,.075,cx=-.1)
    p.dye(p.r((0,312,44,412),(60,312,106,412)),(34,40,66),.7); p.dye(p.r((108,374,256,386)),(44,66,160),.5); p.uvput(icon('star',STAR,LAC),183,206,256,274)
CU=[(40,42,50),(66,70,80),(98,102,112),(134,138,146)]
@ped
def swat(p):
    p.wipe((32,76,112,116),(32,188,112,222)); p.flat((0,288,96,400),(0,440,96,512),(136,96,184,206)); p.dye(p.r((0,0,136,285)),(46,50,60),.8,hi=1.6); p.dye(p.r((0,288,96,400),(0,440,96,512),(136,96,184,206)),p.camo(CU,.012,.10),.6,hi=1.5)
    p.put(stack([(txt('ÖZEL TİM','I',W,LAC,4),1.),(txt('POLİS','I',STAR,LAC,4),.6)],.05),'B',1.36,.19,cx=.008,M=p.r((0,0,136,285))).put(badge('ÖZEL TİM',bg=(16,18,22),br=SIL),'F',1.37,.185)
@ped
def fbi(p):
    p.wipe((32,50,98,112),(186,112,236,156)); p.dye(p.r((0,0,140,310),f=~((p.r((52,124,90,176))>.5)&(p.lum>95))),LAC,.8,hi=1.7).dye(p.r((140,56,256,252)),LAC,.8,hi=1.7).dye(p.r((0,310,110,476)),(58,54,50),.8)
    p.put(stack([(txt('T.B.İ.','B',STAR),1.),(txt('TOPAL BÜRO İSTİHBARAT','D',W),1.)],.05),'B',1.33,.28); p.uvput(txt('TBİ','B',STAR),198,122,226,142).uvput(badge('TBİ',bg=(236,234,224),c=LAC),211,291,253,307); p.put(txt('TBİ','B',STAR),'F',1.31,.07,cx=-.095)
CA=[(58,62,40),(96,94,58),(140,126,82),(176,160,114)]
@ped
def army(p):
    p.flat((0,0,136,130),(0,130,136,285),(136,65,184,196),(0,288,98,470),(108,362,232,440)); f=(p.sat>14)&(p.lum>28); C=p.camo(CA,.012,.12,9); keep=p.base.copy(); p.base=cv2.GaussianBlur(p.lum,(0,0),7); p.dye(p.r((0,0,136,285),f=f,soft=1),C,.35).dye(p.r((136,65,184,196),(0,288,98,470)),C,.35); H=p.r((108,362,232,440),f=(p.wr<.45)&(p.lum<115)&(p.r((150,400,256,440))<.5)|(p.r((108,362,232,398))>.5)); p.dye(H,C,.35); p.base=keep
    p.put(badge('ORDU',bg=(40,42,28),c=(226,214,166)),'F',1.34,.10,cx=-.02).put(badge('ORDU','TOPAL',bg=(40,42,28),c=(226,214,166)),'B',1.40,.16)
@ped
def wmysgrd(p):
    S=p.r((0,0,143,288),f=~((p.r((48,116,92,178))>.5)&(p.lum>170)&(p.sat<60)|p.part('head'))); p.dye(S,(34,34,38),.8,hi=1.7).dye(p.r((143,58,256,158)),(236,186,30),.8,hi=1.4).dye(p.r((0,311,112,475)),(48,48,54),.8).dye(p.r((46,311,53,475)),(236,186,30),.5); p.dye(S*p.part('spine','chest','pelvis')*p.lin(p.z-1.135-.25,.5,.035),(236,186,30),.6)
    p.put(stack([(txt('GÜVENLİK','B',(240,192,40)),1.),(txt('7/24 NÖBETTE','D',W),.75)],.05),'B',1.36,.29).put(badge('GÜVENLİK',bg=(240,192,40),c=LAC),'F',1.315,.085,cx=-.085)
def mib(p):
    p.flat((0,0,140,120),(0,120,140,335),(8,338,100,512),(176,185,240,330)); p.dye(p.r((0,0,140,335),(8,338,100,512),(176,185,240,330),f=(p.lum<90)&(p.q['lab']!=6)),p.vstr((44,42,54),(92,84,120),.026,.002),.7,hi=1.6); p.dye(p.r((56,138,100,250),f=(p.lum<62)&(p.q['lab']==6)&p.q['cov']),(112,44,170),.6,hi=1.5); p.put(icon('crest',(176,130,220),(30,16,46)),'F',1.33,.045,cx=.11)
@ped
def bmymib(p): mib(p)
@ped
def wmomib(p): mib(p)
# ---------------- bosses
def green(p): return (p.o[...,1]>p.o[...,0]*1.12)&(p.o[...,1]>p.o[...,2]*1.12)
SG=(34,92,48)
def smk(p): return p.tile(icon('cloud',(170,206,176),(22,66,36)),.135,SG,size=.62,al=.85)
@ped
def smoke(p): p.flat((48,0,95,100),(0,195,88,495),(88,195,184,495)); p.dye(p.r((48,0,100,102),(0,192,184,495),f=green(p)),smk(p),1.,hi=1.5); p.put(badge('BÜYÜK DUMAN',bg=(20,58,32),br=(170,206,176),f='C',w=900,h=230),'B',1.38,.36)
@ped
def smokev(p):
    p.flat((48,0,95,100),(0,388,92,495),(92,388,184,495)); p.dye(p.r((48,0,100,102),(0,192,184,495),f=green(p)),smk(p),1.,hi=1.5); p.dye(p.r((0,192,184,392),f=~green(p)&(p.lum>30)),(52,52,58),.9,hi=1.6)
    p.put(stack([(txt('DUMAN','B',W),1.)]),'F',1.36,.26).put(stack([(icon('cloud',(226,230,226),K),.5),(txt('BÜYÜK DUMAN','B',W),1.)],.03),'B',1.32,.34)
RG=(28,70,44)
def ryd(p,cap=1):
    S=p.r((0,0,128,137)); B=p.r((0,255,188,490),f=(p.lum<110)&~p.part('Rhand','Lhand','head')&~((p.wr>.33)&(p.lum>25))); p.dye(S,(206,200,182),.75,hi=1.4).dye(B,RG,.7,hi=1.5); c=(240,232,206); p.uvput(stack([(txt('RAYDIR','C',c,K,6,arc=.09),1.),(icon('skull',c,RG),.42),(txt('HIZLI VE KISA','D',c),.86)],.03),103,318,173,398).uvput(txt('R','R',c,K,6),58,322,70,342)
    if cap: p.wipe((130,16,208,70)); p.dye(p.r((128,0,216,92),f=(p.lum<60)&(p.wr<.45)),(26,58,38),.6,hi=1.5); p.uvput(txt('RAYDIR','O',W),133,22,203,62)
@ped
def ryder(p): ryd(p)
@ped
def ryder2(p): ryd(p)
@ped
def ryder3(p): ryd(p,0)
def ekip(p,sub):
    S=p.r((0,196,176,412),f=((p.lum<90)&(p.wr<.5)|(p.lum<40))&~p.part('head')); A=p.r((94,408,146,512),(238,219,248,227),f=p.lum<70); p.dye(S,NAV,.7,hi=1.6).dye(A,NAV,.7,hi=1.6).dye(p.r((178,264,256,512)),(26,30,54),.7,hi=1.6); p.dye(p.r((212,264,218,512)),(120,150,210),.5)
    cx=dict(tenpen=132,pulaski=124,hern=126)[p.m]; (p.put(stack([(txt('POLİS','B',W),1.),(txt(sub,'D',W),.86)],.05),'B',1.37,.27) if p.m=='pulaski' else p).put(badge(sub if len(sub)<9 else 'AMİR',bg=LAC),'F',1.315,.075,cx=-.085)
@ped
def tenpen(p): ekip(p,'BAŞKOMİSER')
@ped
def pulaski(p): ekip(p,'KOMİSER')
@ped
def hern(p): ekip(p,'MEMUR')
@ped
def tbone(p):
    p.flat((10,15,82,145),(160,268,236,442)); keep=p.base.copy(); p.base=cv2.GaussianBlur(p.lum,(1,0+61),0)*0+70+.25*(p.lum-cv2.GaussianBlur(p.lum,(0,0),8)); p.dye(p.r((8,12,84,147),(160,268,238,444),f=(p.wr<.3)),p.hstr((150,26,30),(30,26,28),.10,.05),.7); p.base=keep; p.put(txt('PİRZOLA','I',W,K,6),'B',1.35,.28).dye(p.r((108,0,178,178)),(52,48,50),.9)
@ped
def jizzy(p):
    f=(p.o[...,2]>p.o[...,1]*1.35)&(p.wr<.25); p.flat((0,0,94,192),(94,0,188,182),(206,0,256,212),(148,222,256,512)); p.dye(p.r((0,0,256,218),(138,196,256,512),f=(p.o[...,2]>p.o[...,1]*1.25)&(p.wr<.28)&(p.o[...,0]>p.o[...,1]*1.02),soft=1.6),p.leo((206,152,74),(40,24,18),(150,94,40)),.8,hi=1.4); 
