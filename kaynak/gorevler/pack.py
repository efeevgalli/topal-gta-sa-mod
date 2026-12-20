"""Builds loadscs / fronten1 / fronten2 / fronten_pc.txd from the pictures; untouched textures are copied byte for byte."""
import sys,os,struct; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,os.path.dirname(H)]
import numpy as np; from PIL import Image; from txdlib import *; from extra import sprite
G='D:/SteamLibrary/steamapps/common/Grand Theft Auto San Andreas/models/'; V=0x1803FFFF; ck=lambda t,d:struct.pack('<III',t,len(d),V)+d
def native(name,im,cc,seed=0):
    w,h=im.size
    if cc=='DXT1': a=np.array(im.convert('RGB')).astype('f4'); a+=np.random.default_rng(seed).normal(0,1.3,a.shape[:2])[...,None]; px=enc(Image.fromarray(a.clip(0,255).astype('u1')),b'DXT1'); hd=struct.pack('<I4sHHBBBB',0x200,b'DXT1',w,h,16,1,4,8)
    elif cc=='DXT3': px=enc(im,b'DXT3'); hd=struct.pack('<I4sHHBBBB',0x300,b'DXT3',w,h,16,1,4,9)
    elif cc=='X888': px=im.convert('RGBA').tobytes('raw','BGRA'); hd=struct.pack('<IIHHBBBB',0x600,22,w,h,32,1,4,0)
    elif cc=='A888': px=im.convert('RGBA').tobytes('raw','BGRA'); hd=struct.pack('<IIHHBBBB',0x500,21,w,h,32,1,4,1)
    return ck(0x15,ck(1,struct.pack('<II',9,0x1102)+name.encode().ljust(32,b'\0')+(name.encode()+b'a' if cc=='A888' else b'').ljust(32,b'\0')+hd+struct.pack('<I',len(px))+px)+ck(3,b''))
def build(src,new,dst):
    b=open(G+src,'rb').read(); body=b''; n=0; left=dict(new)
    for t,o,s,v in chunks(b,0,len(b)):
        if t!=0x16: continue
        for t2,o2,s2,v2 in chunks(b,o+12,o+12+s):
            if t2!=0x15: continue
            nm=b[o2+32:o2+64].split(b'\0')[0].decode('latin1'); n+=1; body+=native(nm,*left.pop(nm),seed=n) if nm in left else b[o2:o2+12+s2]
    assert not left,left; o=ck(0x16,ck(1,struct.pack('<HH',n,2))+body+ck(3,b'')); open(f'{H}/out/models/{dst}','wb').write(o)
    r=[]; 
    for t in textures(o):
        if t['name'] in new: a=np.array(decode(o,t).convert('RGB')).astype('f4'); q=np.array(new[t['name']][0].convert('RGB')).astype('f4'); r.append((t['name'],t['w'],t['h'],round(float(10*np.log10(65025/((a-q)**2).mean().clip(1e-6))),1)))
    print(dst,len(o),n,'textures;',r)
pic=lambda n,w=2048,h=1024:Image.open(f'{H}/pv/{n}.png').convert('RGB').resize((w,h),Image.LANCZOS)
if __name__=='__main__':
    N='lean ak sign face drive hood bmx nrg desk back deagle uzi cops dog'.split(); L={f'loadsc{i+1}':(pic(n),'DXT1') for i,n in enumerate(N)}; L['title_pc_US']=L['title_pc_EU']=(pic('title'),'DXT1')
    build('txd/LOADSCS.txd',L,'loadscs.txd'); build('fronten2.txd',{f'back{i}':(pic(f'back{i}'),'X888') for i in range(2,9)},'fronten2.txd')
    build('fronten1.txd',{'arrow':(sprite('fronten1.txd','arrow',2),'A888')},'fronten1.txd'); build('fronten_pc.txd',{'mouse':(sprite('fronten_pc.txd','mouse',2),'A888')},'fronten_pc.txd')
    b=open(H+'/out/models/loadscs.txd','rb').read(); T={t['name']:t for t in textures(b)}; decode(b,T['loadsc4']).convert('RGB').save(H+'/pv/dxt_face.png'); b=open(H+'/out/models/fronten2.txd','rb').read(); T={t['name']:t for t in textures(b)}; decode(b,T['back5']).convert('RGB').save(H+'/pv/dxt_back5.png')
