"""Minimal RenderWare TXD reader/writer (D3D9, DXT1/DXT3)."""
import struct, io
from PIL import Image
def chunks(b,o,e):
    while o+12<=e:
        t,s,v=struct.unpack_from('<III',b,o); yield t,o,s,v; o+=12+s
def textures(b):
    for t,o,s,v in chunks(b,0,len(b)):
        if t!=0x16: continue
        for t2,o2,s2,v2 in chunks(b,o+12,o+12+s):
            if t2!=0x15: continue
            d=o2+24
            name=b[d+8:d+40].split(b'\0')[0].decode('latin1')
            fmt,d3d,w,h,dep,mips,rt,comp=struct.unpack_from('<IIHHBBBB',b,d+72)
            yield dict(name=name,w=w,h=h,mips=mips,cc=struct.pack('<I',d3d),pos=d+88)
def levels(b,t):
    o=t['pos']
    for i in range(t['mips']):
        n,=struct.unpack_from('<I',b,o); yield i,o+4,n; o+=4+n
def decode(b,t):
    _,o,n=next(levels(b,t)); cc=t['cc']
    if cc in (b'\x16\0\0\0',b'\x15\0\0\0'):
        im=Image.frombytes('RGBA',(t['w'],t['h']),bytes(b[o:o+n]),'raw','BGRA')
        if cc[0]==0x16: im.putalpha(255)
        return im
    if cc not in(b'DXT1',b'DXT3',b'DXT5'): raise ValueError((t['name'],cc))
    return Image.frombytes('RGBA',(t['w'],t['h']),bytes(b[o:o+n]),'bcn',{b'DXT1':1,b'DXT3':2,b'DXT5':3}[cc])
def enc(im,cc):
    if cc in (b'\x16\0\0\0',b'\x15\0\0\0'): return im.convert('RGBA').tobytes('raw','BGRA')
    f=io.BytesIO(); im.convert('RGBA').save(f,'DDS',pixel_format=cc.decode()); return f.getvalue()[128:]
def replace(b,t,im):
    """Same-size in-place replacement, every mip level."""
    for i,o,n in levels(b,t):
        if n==0: continue
        w,h=max(1,t['w']>>i),max(1,t['h']>>i)
        e=enc(im.resize((w,h),Image.LANCZOS) if im.size!=(w,h) else im,t['cc'])
        assert len(e)==n,(t['name'],i,len(e),n)
        b[o:o+n]=e
