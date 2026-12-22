# -*- coding: utf-8 -*-
"""Writes the 144 radar tiles (512 px, mip maps, clamped edges) and fronten2.txd with the 4096 px map picture."""
import sys,os,struct; N=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[os.environ.get('TXDLIB','CALISMA')]
from txdlib import *; from PIL import Image; import numpy as np; from concurrent.futures import ProcessPoolExecutor
G='D:/SteamLibrary/steamapps/common/Grand Theft Auto San Andreas/'; Image.MAX_IMAGE_PIXELS=None
ck=lambda t,d,v=0x1803FFFF:struct.pack('<III',t,len(d),v)+d
def nat(name,im,flt):
    W,H=im.size; px=b''; n=0; w,h=W,H
    while w>=4 and h>=4: d=enc(im if (w,h)==(W,H) else im.resize((w,h),Image.BOX),b'DXT1'); px+=struct.pack('<I',len(d))+d; n+=1; w//=2; h//=2
    return ck(0x15,ck(1,struct.pack('<II',9,flt)+name.encode().ljust(32,b'\0')+b'\0'*32+struct.pack('<I4sHHBBBB',0x8200,b'DXT1',W,H,16,n,4,8)+px)+ck(3,b''))
txd=lambda b,n:ck(0x16,ck(1,struct.pack('<HH',n,2))+b+ck(3,b''))
def one(k): im=Image.open(N+'/yeni.png').crop((k%12*512,k//12*512,k%12*512+512,k//12*512+512)).convert('RGB'); n='radar%02d'%k; open(f'{N}/out/radar/{n}.txd','wb').write(txd(nat(n,im,0x3306),1)); return k
def some(ks): 
    A=Image.open(N+'/yeni.png').convert('RGB'); A.load()
    for k in ks: x,y=k%12*512,k//12*512; n='radar%02d'%k; open(f'{N}/out/radar/{n}.txd','wb').write(txd(nat(n,A.crop((x,y,x+512,y+512)),0x3306),1))
if __name__=='__main__':
    os.makedirs(N+'/out/radar',exist_ok=True); os.makedirs(N+'/out/models',exist_ok=True)
    with ProcessPoolExecutor(6) as ex: list(ex.map(some,[list(range(i,144,6)) for i in range(6)]))
    A=Image.open(N+'/yeni.png').convert('RGB').resize((4096,4096),Image.LANCZOS); b=open(G+'modloader/Topal Menu/models/fronten2.txd','rb').read(); body=b''; n=0
    for t,o,s,v in chunks(b,0,len(b)):
        if t!=0x16: continue
        for t2,o2,s2,v2 in chunks(b,o+12,o+12+s):
            if t2!=0x15: continue
            nm=b[o2+32:o2+64].split(b'\0')[0].decode(); n+=1; body+=nat('map',A,0x3306) if nm=='map' else b[o2:o2+12+s2]
    o=txd(body,n); open(N+'/out/models/fronten2.txd','wb').write(o); print(n,len(o))
    T=[t for t in textures(o)]; print([(t['name'],t['w'],t['h']) for t in T]); m=decode(o,T[-1]).convert('RGB'); print('fark',np.abs(np.asarray(m,'f4')-np.asarray(A,'f4')).mean())
