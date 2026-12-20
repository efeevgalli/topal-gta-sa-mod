# -*- coding: utf-8 -*-
import carlib as K; from carlib import *; from PIL import ImageFont,ImageDraw; from concurrent.futures import ProcessPoolExecutor
PG=[('Dostların arabaları','dostlar',[('greenwoo','TOPAL MAHALLESİ','Sweet'),('savanna','SEZAR','Cesar'),('picador','RAYDIR','Ryder'),('glendale','BÜYÜK DUMAN','Big Smoke'),('camper','HAKİKAT','The Truth'),('topfun','SIFIR RC','Zero, Berkley minibüsü'),('stretch','ÇILGIN KÖPEK','Madd Dogg'),('towtruck','TOPAL OTO TAMİR','garaj'),('broadway','JİZZİ','Jizzy'),('sultan','EJDERLER','Triad'),('stratum','EJDERLER','Triad'),('elegy','EJDERLER','Triad')]),
 ('Çetelerin ve mafyanın arabaları','dusmanlar',[('majestic','BALLILAR','Ballas'),('tahoma','BALLILAR','Ballas'),('oceanic','VAGONLAR','Vagos'),('tornado','VAGONLAR','Vagos'),('hermes','AZ TAKAS','Aztecas'),('sabre','RIFATLAR','Rifa'),('stallion','RIFATLAR','Rifa'),('blade','RIFATLAR','Rifa'),('buccanee','LİMAN TAYFASI','Da Nang'),('manana','LİMAN TAYFASI','Da Nang'),('tampa','LİMAN TAYFASI','Da Nang'),('sentinel','BABALAR','mafya'),('admiral','BABALAR','mafya'),('feltzer','BABALAR','mafya')]),
 ('Polis, özel tim, ordu','polis',[('copcarla','POLİS','Los Santos'),('copcarsf','POLİS','San Fierro'),('copcarvg','POLİS','Las Venturas'),('copcarru','ŞERİF','kırsal'),('copbike','POLİS MOTORU','her yer'),('polmav','POLİS HELİKOPTERİ','her yer'),('enforcer','ÖZEL TİM','polis kamyonu'),('swatvan','ÖZEL TİM','su tankı aracı'),('fbiranch','T.B.İ.','FBI'),('securica','TOPAL BANK','para aracı'),('barracks','ORDU','kamyon'),('patriot','ORDU','cip')])]
S=(330,205); RD=K.rd
def one(a):
    m,k,y=a
    if k: K.rd=lambda n,t:open('out/'+n,'rb').read()
    c=Car(m); K.rd=RD; return shot(c,y,14,S)
if __name__=='__main__':
    J=[(m,k,y) for _,_,L in PG for m,_,_ in L for k,y in((0,215),(1,215),(1,35))]
    with ProcessPoolExecutor(8) as ex: I=dict(zip(J,ex.map(one,J)))
    f=lambda n,s:ImageFont.truetype('C:/Windows/Fonts/'+n,s); w,h=S; cw=3*w+30
    for t,fn,L in PG:
        o=Image.new('RGB',(2*cw+10,90+(len(L)+1)//2*(h+52)),(24,18,34)); d=ImageDraw.Draw(o); d.text((20,14),t,font=f('ariblk.ttf',42),fill='white')
        for i,(m,n,s) in enumerate(L):
            x=20+i%2*cw; y=86+i//2*(h+52); F=f('ariblk.ttf',24); d.text((x,y),n,font=F,fill=(240,196,70)); d.text((x+10+d.textlength(n,font=F),y+9),s,font=f('arial.ttf',18),fill=(200,194,212))
            for k,(a,b) in enumerate(((0,215),(1,215),(1,35))): o.paste(I[(m,a,b)],(x+k*w,y+38))
            d.rectangle([x,y+38,x+62,y+60],fill=(90,84,104)); d.text((x+7,y+40),'ÖNCE',font=f('arialbd.ttf',15),fill='white'); d.rectangle([x+w,y+38,x+w+68,y+60],fill=(120,44,190)); d.text((x+w+7,y+40),'SONRA',font=f('arialbd.ttf',15),fill='white')
        o.save(f'MASAUSTU/topal/topal_arabalar_{fn}.png'); print(o.size)
