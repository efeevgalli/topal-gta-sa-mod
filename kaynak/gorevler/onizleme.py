# -*- coding: utf-8 -*-
from PIL import Image,ImageDraw,ImageFont; import glob
O='KULLANICI/Desktop/topal/'; F=lambda s:ImageFont.truetype('C:/Windows/Fonts/bahnschrift.ttf',s); BG=(20,14,32)
def raw(k,w,i): f=sorted(glob.glob(f'sonp/{k}_{w}_*.raw'))[i]; return Image.frombytes('RGB',(w,900),open(f,'rb').read())
# 1 the end of a mission
S=Image.new('RGB',(2400,1640),BG); d=ImageDraw.Draw(S); d.text((30,18),'Mission Passed ve Mission Failed',font=F(44),fill='white')
for r,(k,t) in enumerate((('ps','Görev geçilince'),('f','Görev kaybedilince'))):
    y=90+r*770; d.text((30,y),t+' (16:9)',font=F(28),fill=(190,180,215))
    for j,i in enumerate((1,4,6)): S.paste(raw(k,1600,i).crop((200,170,1400,845)).resize((500,281),Image.LANCZOS),(30+j*510,y+440))
    S.paste(raw(k,1600,8).crop((100,130,1500,718)).resize((900,378),Image.LANCZOS),(30,y+45)); d.text((950,y+60),'Yakından',font=F(28),fill=(190,180,215)); S.paste(raw(k,1200,8).resize((827,620),Image.LANCZOS).crop((0,0,827,620)),(1560,y+101)); d.text((1560,y+60),'4:3 ekranda',font=F(28),fill=(190,180,215)); S.paste(raw(k,1600,7).crop((560,200,1300,600)).resize((580,313),Image.LANCZOS),(950,y+110)) 
S.save(O+'gorev_sonu_ekrani.png')
# 2 Grove Street
S=Image.new('RGB',(2000,1740),BG); d=ImageDraw.Draw(S); d.text((24,16),'Grove Street hikâyeyle değişiyor',font=F(42),fill='white')
def q(n,i): im=Image.open(f'../mahalle/rn/{n}.png').convert('RGB'); return im.crop((i%2*960,i//2*600,i%2*960+960,i//2*600+600)).resize((640,400),Image.LANCZOS)
for i,(n,k,t) in enumerate((('s0',2,'1. Başta: boş, çöplü, ışıklar kapalı'),('s2',2,'2. İlk görevler: ışıklar ve logo'),('s3',0,'3. Bölge savaşları: mahalle takı'),('s5',2,'4. San Fierro dönemi: Ballas geri geldi'),('s3',1,'5. Dönüş: mahalle toparlanıyor'),('s6',1,'6. Final sonrası: gece şenliği'),('s6',0,'Şenlikte giriş'),('c7',0,'Şenlik sahnesi'),('c7',1,'Kebap tezgâhı'),('c6',0,'Sahne, gündüz'),('c7',3,'Oturma yeri'),('s3',2,'Meydan, 3. aşama'))):
    x,y=20+i%3*660,80+i//3*414; S.paste(q(n,k).resize((640,400)).crop((0,0,640,366)),(x,y+36)); d.text((x+4,y+4),t,font=F(24),fill=(215,205,240))
S.save(O+'grove_street_asamalari.png')
# 3 figures
S=Image.new('RGB',(1800,1500),BG); d=ImageDraw.Draw(S); d.text((24,16),'50 gizli figür, raf ve Altın Sultan',font=F(42),fill='white'); im=Image.open('../figur/f1.png').convert('RGB'); S.paste(im.resize((1140,608),Image.LANCZOS),(20,80)); im=Image.open('../evy/rn/a.png').convert('RGB'); S.paste(im.resize((610,366),Image.LANCZOS),(1175,80)); d.text((1175,456),'Hayran evindeki yeni raf: buldukça dolar',font=F(24),fill=(215,205,240))
S.paste(Image.frombytes('RGB',(1200,900),open('sonp/d1200_0.raw','rb').read()).crop((330,20,870,180)).resize((610,181),Image.LANCZOS),(1175,500)); im=Image.open('../sultan/altin_v.png').convert('RGB'); S.paste(im.resize((1140,598),Image.LANCZOS),(20,710)); d.text((24,1316),'Hepsini bulunca açılan Altın Sultan',font=F(24),fill=(215,205,240))
S.paste(Image.frombytes('RGB',(1200,900),open('sonp/d1200_3.raw','rb').read()).crop((60,690,1140,870)).resize((610,102),Image.LANCZOS),(1175,710)); S.paste(Image.frombytes('RGB',(1200,900),open('sonp/d1200_2.raw','rb').read()).crop((330,20,870,100)).resize((610,90),Image.LANCZOS),(1175,860)); d.text((1175,960),'Hızlı kayıt (F6) bildirimi',font=F(24),fill=(215,205,240)); S.crop((0,0,1800,1360)).save(O+'figurler_ve_altin_sultan.png')
