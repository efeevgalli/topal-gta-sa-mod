import re,struct,collections
from dump import tc,rd; from dfflib import geos; import pickle
b=open('D:/SteamLibrary/steamapps/common/Grand Theft Auto San Andreas/data/script/main.scm','rb').read()
# 023C load_special_character slot name ; strings: 09 + 8 chars, or 0E + len
C=collections.Counter(); pos=collections.defaultdict(list)
for m in re.finditer(rb'\x3C\x02\x04[\x01-\x0A](\x09(.{8})|\x0E(.)(.{1,20}))',b,re.S):
    s=m.group(2) or m.group(4)[:m.group(3)[0]]; s=s.split(b'\0')[0]
    if re.fullmatch(rb'[A-Za-z0-9_]{2,12}',s): C[s.decode().lower()]+=1
print(sorted(C.items(),key=lambda x:-x[1]))
M=pickle.load(open('m.pkl','rb'))
from view import order
for m in pickle.load(open('friends.pkl','rb')):
    g=geos(rd(m+'.dff',tc))[0][0]; 
    import numpy as np; u,c=np.unique(g['mat'],return_counts=True)
    if len(u)>1: print(m,dict(zip(u.tolist(),c.tolist())),order(m))
for m in C:
    if m+'.dff' in tc and m not in M: print('missing',m)
