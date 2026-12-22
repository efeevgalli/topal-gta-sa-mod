# -*- coding: utf-8 -*-
"""prints of one weapon: two pictures, one per side, so that writing reads right on both"""
import json,sys; from PIL import Image,ImageDraw,ImageFont
F=dict(i='impact.ttf',b='ariblk.ttf',a='arialbd.ttf',s='timesbd.ttf'); d=json.load(open(f'dec/{sys.argv[1]}.json',encoding='utf8')); x0,x1,z0,z1=d['box']; K=min(2048/(x1-x0),2048/(z1-z0),9000); W,H=max(8,int((x1-x0)*K)),max(8,int((z1-z0)*K))
for side in('sag','sol'):                                   # sag: seen from -Y, forward is to the right
    im=Image.new('RGBA',(W,H),(0,0,0,0)); X=lambda x:(x-x0)*K if side=='sag' else (x1-x)*K; Z=lambda z:(z1-z)*K; g=1 if side=='sag' else -1
    for it in d['items']:
        k=it[0]
        if k=='T':
            if side=='sag': continue
            k='t'
        if k=='t':
            _,s,f,h,x,z,c,*r=it; r=r[0] if r else 0; fo=ImageFont.truetype(F[f],max(8,int(h*K*1.3))); b=fo.getbbox(s); t=Image.new('RGBA',(b[2]-b[0]+8,b[3]-b[1]+8),(*c,0)); ImageDraw.Draw(t).text((4-b[0],4-b[1]),s,font=fo,fill=(*c,255)); q=h*K/(b[3]-b[1]); t=t.resize((max(1,int(t.width*q)),max(1,int(t.height*q))),Image.LANCZOS)
            if r: t=t.rotate(r*g,Image.BICUBIC,expand=True)
            im.alpha_composite(t,(max(0,int(X(x)-t.width/2)),max(0,int(Z(z)-t.height/2)))) if t.width<=im.width and t.height<=im.height else None
        elif k=='r':                                     # a picture: file, height, x, z
            _,f,h,x,z=it; t=Image.open(f'tx/{f}.png').convert('RGBA'); t=t.crop(t.getbbox()); t=t.resize((max(1,int(t.width*h*K/t.height)),max(1,int(h*K))),Image.LANCZOS); im.alpha_composite(t,(int(X(x)-t.width/2),int(Z(z)-t.height/2)))
        elif k=='l': _,P,w,c=it; ImageDraw.Draw(im).line([(X(a),Z(b)) for a,b in P],fill=(*c,255),width=max(1,int(w*K)),joint='curve')
        elif k=='p': _,P,c=it; ImageDraw.Draw(im).polygon([(X(a),Z(b)) for a,b in P],fill=(*c,255))
        elif k=='o': _,x,z,r,c=it[:5]; ImageDraw.Draw(im).ellipse((X(x)-r*K,Z(z)-r*K,X(x)+r*K,Z(z)+r*K),fill=(*c,255) if len(it)<6 else None,outline=(*c,255) if len(it)>5 else None,width=int(it[5]*K) if len(it)>5 else 1)
    im.save(f'dec/{sys.argv[1]}_{side}.png')
