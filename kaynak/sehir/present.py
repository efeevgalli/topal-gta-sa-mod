# -*- coding: utf-8 -*-
from kit import *; import json
Q=[('grove_ganggraf04_la_1','Grove Street, çıkmaz sokak','Tagging Up Turf, Drive-Thru'),('tag_grove_1','Ganton, senin spreyin','Grove etiketi yerine Topal'),('idle_pizzasign_lae_1','Idlewood pizzacısı','Ryder'),('idle_comptsign3_lae_1','Idlewood berberi ve dövmeci','Ryder'),('gym_black256_1','Ganton spor salonu','Wrong Side of the Tracks'),('gym_bincoslae2_128_1','Binco','Nines and AK’s, Cleaning the Hood'),('cluck_cluckbell02_law_1','Cluckin’ Bell, Willowfield','Drive-Thru'),('ammu_dt_ammu_sign1_1','Ammu-Nation, Willowfield','Drive-Thru yolu'),('market_downtsign1_la_1','Ganton market sırası','Grove’un hemen arkası'),('idle_laspryshpsig1_1','Pay ’n’ Spray tabelası','Ryder, Drive-By'),('furn_mural07_la_1','East LS duvar resmi','Tagging Up Turf'),('cumps_mural06_la_1','Idlewood duvar resmi','Drive-Thru yolu'),
 ('idle_homies_1_1','Idlewood, yıpranmış reklam','Ryder, Drive-By'),('idle_eris_5_1','Idlewood, yıpranmış reklam','Ryder'),('furn_comptfurnitsign2_1','East LS mobilyacısı','End of the Line'),('furn_sunbillb03_1','East LS büyük reklam','End of the Line'),('cumps_shutter03la_1','Idlewood kepenkleri','End of the Line'),('ammu_mural03_la_1','Willowfield çarşı duvarı','Nines and AK’s'),('east_mural04_la_1','East LS kasabı','Etraf: East Los Santos'),('burger_burgershotsign1_256_2','Burger Shot, Marina','Menüsü de değişti'),('free_bobobillboard1_1','Temple yolu reklamı','Big Smoke civarı'),('down_heat_02_2','Şehir merkezi','Kovalamaca yolları'),('down_cokopops_1_1','Şehir merkezi','Kovalamaca yolları'),('furn_ads003copy_2','East LS reklamı','Gözlükçü')]
D='MASAUSTU/topal/'; w,h=480,270; BG=(24,18,34)
def page(L,fn,ttl):
    o=new(2*(2*w+30)+10,90+6*(h+52),BG); T(o,(20,16,1240,72),ttl,'ariblk.ttf',c=WH,al='l',sq=1.); d=ImageDraw.Draw(o)
    for i,(n,a,b) in enumerate(L):
        x=20+i%2*(2*w+30); y=90+i//2*(h+52)
        for k,m in enumerate('on'): o.paste(Image.open(f'rn/{n}_{m}.png').convert('RGB').resize((w-3,h),Image.LANCZOS),(x+k*w,y))
        for k,s,c in((0,'ÖNCE',(90,84,104)),(1,'SONRA',(120,44,190))): d.rectangle([x+k*w,y,x+k*w+70,y+24],fill=c); d.text((x+k*w+8,y+3),s,font=font('arialbd.ttf',15),fill=WH)
        d.text((x,y+h+8),a,font=font('arialbd.ttf',20),fill=WH); z=d.textlength(a,font=font('arialbd.ttf',20)); d.text((x+z+14,y+h+10),b,font=font('arial.ttf',18),fill=(150,200,230))
    o.save(D+fn)
page(Q[:12],'topal_sehir_onizleme_1.png','Topal şehir: görev yerleri'); page(Q[12:],'topal_sehir_onizleme_2.png','Topal şehir: reklamlar, kepenkler, duvarlar')
import bill,graf,shops
N=bill.BILL+[n for n in graf.GRAF]+[n for n in shops.SHOPS if '@' not in n or n.startswith('black')]
N=list(dict.fromkeys(N))
sheet(N,D+'topal_sehir_tum_tabelalar.png',cols=8,cw=340,ch=220,bgc=(120,108,128)); print(len(N))
