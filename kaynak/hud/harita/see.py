import sys; sys.path.insert(0,'CALISMA/hud'); 
import os; os.chdir('CALISMA/hud')
from hud import *
N='CALISMA/harita/'
G='D:/SteamLibrary/steamapps/common/Grand Theft Auto San Andreas/'
for i,p in enumerate(['models/fronten2.txd','modloader/Topal Menu/models/fronten2.txd']):
    b=open(G+p,'rb').read()
    for t in textures(b):
        if t['name'].lower()=='map': im=decode(b,t); im.save(N+'mapsprite%d.png'%i); print(p,im.size,im.mode)
import cv2,numpy as np
D=C.gta3(['radar%02d.txd'%i for i in range(144)])
A=Image.new('RGB',(1536,1536)); B=Image.new('RGB',(3072,3072))
for n,b in D.items():
    k=int(n[5:-4]); t=list(textures(b))[0]; im=decode(b,t).convert('RGB'); A.paste(im.resize((128,128)),(k%12*128,k//12*128))
    b=open(G+'modloader/Topal HUD/radar/'+n,'rb').read(); t=list(textures(b))[0]; im=decode(b,t).convert('RGB'); B.paste(im,(k%12*256,k//12*256))
A.save(N+'orj.png'); B.save(N+'bizim.png'); print(t['name'])
m0=Image.open(N+'mapsprite0.png').convert('RGB'); m1=Image.open(N+'mapsprite1.png').convert('RGB')
def g(i): return cv2.GaussianBlur(cv2.cvtColor(np.array(i.resize((1536,1536),Image.LANCZOS)),cv2.COLOR_RGB2GRAY).astype('f4'),(0,0),3)
ga,gb,g0,g1=g(A),g(B),g(m0),g(m1)
for nm,a,b in(('orj karo - orj resim',ga,g0),('bizim karo - orj karo',gb,ga),('bizim karo - bizim resim',gb,g1)): print(nm,cv2.phaseCorrelate(a,b),float(np.corrcoef(a.ravel(),b.ravel())[0,1]))
s=Image.new('RGB',(2000,1000)); s.paste(m1.resize((1000,1000)),(0,0)); s.paste(B.resize((1000,1000),Image.LANCZOS),(1000,0)); s.save(N+'kars.png')
