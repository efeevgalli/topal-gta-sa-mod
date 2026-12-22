"""reading the game's own archives and model files"""
import struct,sys,numpy as np
G='D:/SteamLibrary/steamapps/common/Grand Theft Auto San Andreas/'; S='CALISMA/mahalle/'
sys.path[:0]=[S]
_i={}
def img(n):
    if n not in _i:
        f=open(G+'models/'+n,'rb'); assert f.read(4)==b'VER2'; k,=struct.unpack('<I',f.read(4)); D={}
        for _ in range(k): a,s,s2,nm=struct.unpack('<IHH24s',f.read(32)); D[nm.split(b'\0')[0].decode('latin1').lower()]=(a*2048,s*2048)
        _i[n]=(f,D)
    return _i[n]
def rd(k):
    k=k.lower()
    for n in('gta_int.img','gta3.img'):
        f,D=img(n)
        if k in D: f.seek(D[k][0]); return f.read(D[k][1])
    raise KeyError(k)
def names(pat=''): return [k for n in('gta_int.img','gta3.img') for k in img(n)[1] if pat in k]
def kids(b,o,e):
    while o+12<=e:
        t,s,v=struct.unpack_from('<III',b,o)
        if t==0 or o+12+s>e: break
        yield t,o+12,s,v; o+=12+s
N={0x10:'Clump',1:'Struct',0xE:'FrameList',3:'Ext',0x1A:'GeoList',0xF:'Geometry',8:'MatList',7:'Material',6:'Texture',2:'String',0x14:'Atomic',0x253F2FE:'Name',0x50E:'BinMesh',0x253F2F9:'NightCol',0x253F2F8:'2dfx',0x253F2FD:'Breakable',0x1F:'RightToRender',0x253F2F3:'PipeSet',0x253F2FC:'Reflect',0x253F2F6:'Spec',0x120:'MatFX',0x135:'UVAnim'}
def dump(b,o=0,e=None,d=0,seen=None):
    seen={} if seen is None else seen
    for t,p,s,v in kids(b,o,len(b) if e is None else e):
        x=b[p:p+s].hex(' ',4) if t in(0x1F,0x253F2F3) or (t==1 and s<=40) else b[p:p+24].hex(' ',4) if t in(1,0x50E,0x253F2F9) else b[p:p+s] if t in(2,0x253F2FE) else ''
        if t==7: seen[7]=seen.get(7,0)+1
        if t==7 and seen[7]>2: continue
        print('  '*d+N.get(t,hex(t)),s,hex(v),x)
        if t in(0x10,0xE,3,0x1A,0xF,8,7,6,0x14) and d<9: dump(b,p,p+s,d+1,seen)
