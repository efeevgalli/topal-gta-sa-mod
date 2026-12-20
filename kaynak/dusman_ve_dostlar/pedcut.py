import struct,sys,numpy as np; sys.path[:0]=['..','../city']
from txdlib import textures,decode; from PIL import Image
G='D:/SteamLibrary/steamapps/common/Grand Theft Auto San Andreas/models/cutscene.img'
f=open(G,'rb'); n=struct.unpack('<4sI',f.read(8))[1]; d=f.read(32*n); C={}
for i in range(n): a,s,_,nm=struct.unpack_from('<IHH24s',d,32*i); C[nm.split(b'\0')[0].decode('latin1').lower()]=(a*2048,s*2048)
def crd(k): f.seek(C[k][0]); return f.read(C[k][1])
if __name__=='__main__':
    import os; t=[k for k in C if k.endswith('.txd')]; print(len(t)); print(' '.join(sorted(k[:-4] for k in t)))
    O={}
    for p in os.listdir('orig'): im=Image.open('orig/'+p).convert('RGB'); O[p[:-4]]=(im.size,np.array(im.resize((32,32),Image.BOX)).astype(int))
    for k in sorted(t):
        for x in textures(crd(k)):
            if x['w']*x['h']<128*128: continue
            a=np.array(decode(crd(k),x).convert('RGB').resize((32,32),Image.BOX)).astype(int); b=sorted((np.abs(a-v[1]).mean(),q) for q,v in O.items())[0]
            if b[0]<9: print(k,x['name'],x['w'],x['h'],x['cc'],'~',b[1],O[b[1]][0],round(b[0],1))
