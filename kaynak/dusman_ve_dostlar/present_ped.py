# -*- coding: utf-8 -*-
import os; from view import *; from PIL import ImageFont; from concurrent.futures import ProcessPoolExecutor
PG=[('Çeteler 1: Los Santos',[('BALLILAR','Ballas',('ballas1','ballas2','ballas3')),('VAGONLAR','Vagos',('lsv1','lsv2','lsv3')),('AZ TAKAS','Aztecas',('vla1','vla2','vla3'))]),
 ('Çeteler 2: San Fierro ve mafya',[('RIFATLAR','Rifa',('sfr1','sfr2','sfr3')),('LİMAN TAYFASI','Da Nang Boys',('dnb1','dnb2','dnb3')),('BABALAR','Mafya',('vmaff1','vmaff2','vmaff3')),('BABALAR','Mafya',('vmaff4','maffa','maffb'))]),
 ('Polis, asker ve güvenlik',[('POLİS','Los Santos, San Fierro, Las Venturas',('lapd1','sfpd1','lvpd1')),('ŞERİF VE MOTORLU TİM','Kırsal, çöl, motorlu polis',('csher','dsher','lapdm1')),('ÖZEL TİM, T.B.İ., ORDU','SWAT, FBI, ordu',('swat','fbi','army')),('GÜVENLİK VE AJANLAR','Özel güvenlik, siyah takımlılar',('wmysgrd','bmymib','wmomib'))]),
 ('Hikâyenin patronları',[('BÜYÜK DUMAN, RAYDIR','Big Smoke, Ryder',('smoke','smokev','ryder2')),('KİRLİ POLİSLER','Tenpenny, Pulaski, Hernandez',('tenpen','pulaski','hern')),('PİRZOLA, JIZZY, BABA','T-Bone, Jizzy, mafya babası',('tbone','jizzy','mafboss'))])]
W,H=190,390
def one(a): return shot(*a,(W,H))
if __name__=='__main__':
    J=[(m,s,y) for _,G in PG for *_,L in G for m in L for s,y in(('orig',200),('new',200),('new',20))]
    with ProcessPoolExecutor(8) as ex: I=dict(zip(J,ex.map(one,J,chunksize=3)))
    f=lambda n,s:ImageFont.truetype('C:/Windows/Fonts/'+n,s); out='MASAUSTU/topal/'
    for i,(t,G) in enumerate(PG):
        cw=3*W+24; o=Image.new('RGB',(3*cw+16,96+len(G)*(H+72)),(24,18,34)); d=ImageDraw.Draw(o); d.text((20,18),t,font=f('ariblk.ttf',42),fill='white')
        for r,(n,s,L) in enumerate(G):
            y=92+r*(H+72); d.text((20,y),n,font=f('ariblk.ttf',25),fill=(240,196,70)); d.text((30+d.textlength(n,font=f('ariblk.ttf',25)),y+9),s,font=f('arial.ttf',19),fill=(200,194,212))
            for c,m in enumerate(L):
                x=20+c*cw
                for k,(a,b) in enumerate((('orig',200),('new',200),('new',20))): o.paste(I[(m,a,b)],(x+k*W,y+42))
                d.rectangle([x,y+42,x+62,y+64],fill=(90,84,104)); d.text((x+7,y+44),'ÖNCE',font=f('arialbd.ttf',15),fill='white'); d.rectangle([x+W,y+42,x+W+68,y+64],fill=(120,44,190)); d.text((x+W+7,y+44),'SONRA',font=f('arialbd.ttf',15),fill='white')
        o.save(out+f'topal_dusmanlar_{i+1}.png'); print(o.size)
