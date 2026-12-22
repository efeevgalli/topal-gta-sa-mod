# -*- coding: utf-8 -*-
"""the blood scenes as a short film with captions"""
import sys,subprocess; import kansahne as K; import numpy as np; from PIL import Image,ImageDraw,ImageFont; from concurrent.futures import ProcessPoolExecutor
SC=[('ak','ISPARTA',0,75),('pompa2','x',0,105),('kafa','x',0,110),('hepsi','x',0,105)]
CAP={'ak':'İZNİK ile dört isabet: duvarda ve kıyafette iz kalır','pompa2':'POMPA ile yakından: bacak kopabilir','kafa':'ŞİMŞEK ile kafadan','hepsi':'Patlama'}
def one(n): I=K.go(n,None,(960,720)); return n,I
if __name__=='__main__':
    F=ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf',30); p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','960x720','-r','30','-i','-','-c:v','libx264','-pix_fmt','yuv420p','-crf','20','-movflags','+faststart',K.N+'/rn/kan.mp4'],stdin=subprocess.PIPE)
    with ProcessPoolExecutor(4) as ex: R=dict(ex.map(one,CAP))
    for n in CAP:
        c=Image.new('RGBA',(960,60),(20,16,30,190)); ImageDraw.Draw(c).text((24,10),CAP[n],font=F,fill=(255,255,255,255))
        L=list(R[n]); L+= [L[-1]]*18
        for f in L: im=Image.fromarray(f).convert('RGBA'); im.alpha_composite(c,(0,660)); p.stdin.write(np.array(im.convert('RGB')).tobytes())
    p.stdin.close(); p.wait()
