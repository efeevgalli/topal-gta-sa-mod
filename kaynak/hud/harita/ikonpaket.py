# -*- coding: utf-8 -*-
"""hud.txd with the map icons at 128 px + mip maps"""
import struct,sys; import blips; blips.N=128; import ikon; from blips import *; from txdlib import chunks,textures,decode; from concurrent.futures import ProcessPoolExecutor
G='D:/SteamLibrary/steamapps/common/Grand Theft Auto San Andreas/'; ck=lambda t,d:struct.pack('<III',t,len(d),0x1803FFFF)+d
def nat(name,im):
    W,H=im.size; w=W; px=b''; n=0; a=np.asarray(im.convert('RGBA')).astype('f4')
    while w>=4:
        A=a[...,3:]/255; p=np.dstack([a[...,:3]*A,a[...,3]]); d=np.dstack([a[...,2],a[...,1],a[...,0],a[...,3]]).clip(0,255).round().astype('u1').tobytes(); px+=struct.pack('<I',len(d))+d; n+=1
        q=p.reshape(w//2,2,w//2,2,4).mean((1,3)); al=q[...,3:]/255; a=np.dstack([np.where(al>.002,q[...,:3]/np.maximum(al,.002),np.array(BK,'f4')),q[...,3]]); w//=2
    return ck(0x15,ck(1,struct.pack('<II',9,0x3306)+name.encode().ljust(32,b'\0')+(name+'a').encode()[:31].ljust(32,b'\0')+struct.pack('<IIHHBBBB',0x8500,21,W,H,32,n,4,1)+px)+ck(3,b''))
def one(n):
    k=n[6:]; i=ikon.icon(k,128) if k in ikon.NAMES else letter(*LET[n]) if n in LET else centre() if n=='radar_centre' else cj() if n=='radar_CJ' else waypoint() if n=='radar_waypoint' else None; return n,(i.size,i.tobytes()) if i else None
if __name__=='__main__':
    b=open(G+'modloader/Topal HUD/models/hud.txd','rb').read(); T=[t['name'] for t in textures(b)]
    with ProcessPoolExecutor(8) as ex: D={n:Image.frombytes('RGBA',*v) for n,v in ex.map(one,[n for n in T if n.startswith('radar_')]) if v}
    print('eksik:',[n for n in T if n.startswith('radar_') and n not in D]); body=b''; c=0
    for t,o,s,v in chunks(b,0,len(b)):
        if t!=0x16: continue
        for t2,o2,s2,v2 in chunks(b,o+12,o+12+s):
            if t2==0x15: nm=b[o2+32:o2+64].split(b'\0')[0].decode(); c+=1; body+=nat(nm,D[nm]) if nm in D else b[o2:o2+12+s2]
    o=ck(0x16,ck(1,struct.pack('<HH',c,2))+body+ck(3,b'')); open(sys.argv[1],'wb').write(o); print(c,len(o),[t['name'] for t in textures(o)]==T)
    m=Image.open(sys.argv[2]).convert('RGBA'); S_=Image.new('RGB',(1800,900)); 
    # look: old tiles + old icons / new tiles + new icons at the size of a 1440p screen
    B={t['name']:decode(b,t).convert('RGBA') for t in textures(b)}; bz=Image.open(sys.argv[3]).convert('RGBA'); px=2560*1.0
    for j,(src,ic) in enumerate(((bz,B),(m,D))):
        f=src.width/6144; c0=src.crop((int(4300*f),int(4100*f),int(5012*f),int(4812*f))).resize((900,900),Image.LANCZOS if src.width>3000 else Image.BICUBIC)
        for (n,x,y) in (('radar_ammugun',160,170),('radar_burgerShot',420,140),('radar_tshirt',700,200),('radar_pizza',240,420),('radar_SWEET',520,440),('radar_gym',760,520),('radar_barbers',140,690),('radar_saveGame',420,720),('radar_police',680,760),('radar_centre',560,300)): q=ic[n].resize((48,48),Image.LANCZOS); c0.alpha_composite(q,(x-24,y-24))
        S_.paste(c0.convert('RGB'),(j*900,0))
    S_.save(sys.argv[4])
