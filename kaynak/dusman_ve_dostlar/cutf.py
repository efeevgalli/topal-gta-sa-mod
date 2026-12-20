import sys,numpy as np,os; from pedcut import crd,C; from txdlib import textures,decode; from PIL import Image
S=lambda im:np.array(im.convert('RGB').resize((32,32),Image.BOX)).astype(int)
from friends import J; import pickle; M=pickle.load(open('m.pkl','rb')); O={}
for m in J: n=max(M[m],key=lambda x:x[1]*x[2])[0]; O[m]=S(Image.open(f'orig/{m}__{n}.png'))
for k in sorted(C):
    if not k.endswith('.txd'): continue
    b=crd(k)
    for x in textures(b):
        if x['w']*x['h']<128*256: continue
        a=S(decode(b,x)); d=sorted((np.abs(a-v).mean(),q) for q,v in O.items())[0]
        if d[0]<14 : print(k,x['name'],x['w'],x['h'],'~',d[1],round(d[0],1))
print([k for k in C if k.startswith('fam')])
