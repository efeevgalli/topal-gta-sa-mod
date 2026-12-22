# -*- coding: utf-8 -*-
"""the HUD's weapon sheet with the new weapons in full colour"""
import os,sys; S='CALISMA/hud'; N=os.path.dirname(os.path.abspath(__file__)); os.chdir(S); sys.path.insert(0,S); sys.argv=['x']
import weapfin as wf,numpy as np,cv2; from PIL import Image
def ink(im,k=9):
    im=im.crop(im.getbbox()); q=min(1000/im.width,460/im.height); im=im.resize((int(im.width*q),int(im.height*q)),Image.LANCZOS); a=np.array(im).astype('f4'); a=cv2.copyMakeBorder(a,24,24,24,24,cv2.BORDER_CONSTANT); m=a[...,3:]/255; c=255*(a[...,:3]/255.)**.78; m1=(m[...,0]>.5).astype('u1'); big=cv2.GaussianBlur(cv2.dilate(m1,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*k+1,)*2)).astype('f4'),(0,0),1.6)
    c=c*m+np.array((22,10,40.))*(1-m); o=Image.fromarray(np.dstack([c,np.maximum(big*255,a[...,3])]).clip(0,255).astype('u1')); return o.crop(o.getbbox())
OUT=Image.new('RGBA',(2048,1024)); info={}
for k,(i,n) in enumerate(wf.T.items()):
    im=wf.fromicon(n) if n=='fist' else ink(Image.open(f'{N}/rn/ic_{n}.png'))
    if n in wf.ROT: im=im.rotate(wf.ROT[n],Image.BICUBIC,expand=True); im=im.crop(im.getbbox())
    q=min(252/im.width,116/im.height)
    if n in('knifecur','gun_dildo2','gun_vibe2','gun_vibe1','gun_dildo1','flowera'): q*=.84
    s=(max(1,int(im.width*q)),max(1,int(im.height*q))); im=im.resize(s,Image.LANCZOS); x,y=k%8*256,k//8*128; OUT.paste(im,(x+254-s[0],y+(128-s[1])//2)); info[i]=(k,s[0])
OUT.save(N+'/rn/weap.png'); b=Image.new('RGB',OUT.size,(95,100,95)); b.paste(OUT,(0,0),OUT); b.crop((0,0,2048,768)).save(N+'/rn/sheet.png'); import json; json.dump(info,open(N+'/rn/weap.json','w')); print(info)
