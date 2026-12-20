import struct
from verify import raw,geos,walk
import export as E, numpy as np
b=open(f'{E.O}/tshirt.dff','rb').read(); g=geos(b)[0][2]; r=raw(b)[2]
for tt,oo,ss in walk(r,0,len(r)):
    if tt==0x116: nb,nu=r[oo],r[oo+1]; inv=np.frombuffer(r,'<f4',nb*16,oo+4+nu+g['nv']*20).reshape(nb,16); print('orig head',r[oo:oo+4+nu].hex(),'tail',r[oo+ss-12:oo+ss].hex())
    if tt==0x50e: print('bm orig',r[oo:oo+24].hex())
    if tt==7: print('mat orig',r[oo:oo+60].hex())
n=E.geom(g['V'],g['N'],g['uv'],g['tri'],g['bi'],g['bw'],inv)
for tt,oo,ss in walk(n,0,len(n)):
    if tt==0x116: print('mine head',n[oo:oo+4+n[oo+1]].hex(),'tail',n[oo+ss-12:oo+ss].hex())
    if tt==0x50e: print('bm mine',n[oo:oo+24].hex())
    if tt==7: print('mat mine',n[oo:oo+60].hex())
