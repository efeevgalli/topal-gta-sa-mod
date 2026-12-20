# -*- coding: utf-8 -*-
import sys; from hud import *; import struct; from concurrent.futures import ProcessPoolExecutor
import importlib.util as iu; sp=iu.spec_from_file_location('pack','../ui/pack.py'); P=iu.module_from_spec(sp); sp.loader.exec_module(P)
def one(a):
    n,b=a; T=list(textures(b)); assert len(T)==1; im=remap(decode(b,T[0])).resize((256,256),Image.LANCZOS); from txdlib import enc; px=enc(im,b'DXT1'); hd=struct.pack('<I4sHHBBBB',0x200,b'DXT1',256,256,16,1,4,8); nm=T[0]['name']; nat=P.ck(0x15,P.ck(1,struct.pack('<II',9,0x1102)+nm.encode().ljust(32,b'\0')+b''.ljust(32,b'\0')+hd+struct.pack('<I',len(px))+px)+P.ck(3,b'')); open('out/radar/'+n,'wb').write(P.ck(0x16,P.ck(1,struct.pack('<HH',1,2))+nat+P.ck(3,b''))); return n,nm,im
if __name__=='__main__':
    D=C.gta3(['radar%02d.txd'%i for i in range(144)]); print(len(D)); S=Image.new('RGB',(1536,1536))
    with ProcessPoolExecutor(4) as ex:
        for n,nm,im in ex.map(one,list(D.items()),chunksize=12): k=int(n[5:-4]); assert nm.lower()==n[:-4],(n,nm); S.paste(im.resize((128,128)),(k%12*128,k//12*128))
    S.save('sheet5.png')
