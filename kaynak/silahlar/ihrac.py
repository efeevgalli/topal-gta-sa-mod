# -*- coding: utf-8 -*-
"""npz -> out/<name>.dff + .txd in the game's layout"""
import sys,os,json,struct,numpy as np; H=os.path.dirname(os.path.abspath(__file__)); S='CALISMA'; sys.path[:0]=[S]
from txdlib import enc; from PIL import Image
V_=0x1803FFFF; ck=lambda t,d:struct.pack('<III',t,len(d),V_)+d; pad4=lambda s:s.encode()+b'\0'*(4-len(s)%4)
E=json.load(open(H+'/eski.json')); GUNS='colt45 silenced desert_eagle chromegun sawnoff shotgspa micro_uzi mp5lng tec9 ak47 m4 cuntgun sniper rocketla heatseek flame minigun chnsaw'.split()
AX=dict(colt45=(.985,.065,.158),silenced=(.985,.065,.158),desert_eagle=(.999,-.037,-.003),chromegun=(.982,-.115,.151),sawnoff=(.996,-.031,.078),shotgspa=(.982,-.105,.159),micro_uzi=(.992,-.087,.087),tec9=(.996,-.043,.072),mp5lng=(.985,-.121,.122),ak47=(.994,-.096,.053),m4=(.995,-.089,.034),cuntgun=(.982,-.115,.151),sniper=(.992,-.080,.095),rocketla=(1,0,-.007),heatseek=(1,-.004,-.007),flame=(.875,-.062,.480),minigun=(0.9314,-0.0747,0.3564),chnsaw=(.865,-.012,.501))
MEL='brassknuckle golfclub nitestick knifecur bat shovel poolcue katana gun_dildo1 gun_dildo2 gun_vibe1 gun_vibe2 flowera gun_cane'.split()
MUZ=dict(colt45=(.236,0,.064),silenced=(.376,0,.075),desert_eagle=(.366,0,.1055),chromegun=(.784,0,.106),sawnoff=(.502,0,.087),shotgspa=(.722,0,.108),micro_uzi=(.214,0,.080),tec9=(.412,0,.082),mp5lng=(.474,0,.088),ak47=(.732,0,.092),m4=(.690,0,.092),cuntgun=(.674,0,.102),sniper=(.662,0,.088),rocketla=(.52,0,.094),heatseek=(.45,0,.092),flame=(.98,0,-.092),minigun=(1.15,-.05,-.156))
SIZ=dict(colt45=(.30,.24),silenced=(.16,.11),desert_eagle=(.42,.34),chromegun=(.52,.42),sawnoff=(.60,.50),shotgspa=(.52,.42),micro_uzi=(.26,.22),tec9=(.28,.22),mp5lng=(.34,.24),ak47=(.44,.32),m4=(.40,.30),cuntgun=(.58,.40),sniper=(.95,.46),minigun=(.60,.42))
def basis(w):
    if w in GUNS:
        r0=np.array(AX[w],float); r0/=np.linalg.norm(r0); r1=np.cross((0,0,1.),r0); r1/=np.linalg.norm(r1); return np.array([r0,r1,np.cross(r0,r1)]),np.array(E[w]['grip'])
    if w in MEL:
        r2=np.array(E[w]['axis'],float); r2/=np.linalg.norm(r2); r0=np.array((1.,0,0)); r0-=r2*(r0@r2); r0/=np.linalg.norm(r0); c=np.array(E[w]['c']); g=np.array(E[w]['grip']) if w in('brassknuckle','knifecur','katana','gun_cane') else c-r2*c[2]/r2[2]
        if w=='brassknuckle': g=np.array((.062,.022,.004)); r2=np.array((0,0,1.)); r0=np.array((1.,0,0))
        g=g.copy(); g[2]=0 if w!='brassknuckle' else g[2]; g=np.array((np.clip(g[0],.060,.074),np.clip(g[1],.018,.036),g[2])); return np.array([r0,np.cross(r2,r0),r2]),g
    return np.eye(3),np.zeros(3)
def raw(w,p): R,g=basis(w); return np.asarray(p,float)@R+g
def weld(P,U,N,C):
    q=np.c_[np.round(P.reshape(-1,3),5),np.round(N.reshape(-1,3),2),np.round(U.reshape(-1,2),4),np.repeat(C,3)[:,None]] if C is not None else np.c_[P.reshape(-1,3),N.reshape(-1,3),U.reshape(-1,2)]
    _,ix,iv=np.unique(q,axis=0,return_index=True,return_inverse=True); iv=iv.ravel().reshape(-1,3); iv=iv[(iv[:,0]!=iv[:,1])&(iv[:,1]!=iv[:,2])&(iv[:,0]!=iv[:,2])]; return P.reshape(-1,3)[ix],N.reshape(-1,3)[ix],U.reshape(-1,2)[ix],(np.repeat(C,3)[ix] if C is not None else None),iv
def geom(V,N,U,C,F,tex,sph=None):
    nv,nt=len(V),len(F); assert nv<65536; c=(V.min(0)+V.max(0))/2; r=float(np.linalg.norm(V-c,axis=1).max()); t=np.zeros((nt,4),'<u2'); t[:,1],t[:,0],t[:,3]=F[:,0],F[:,1],F[:,2]; col=np.zeros((nv,4),'u1'); col[:,:3]=(C[:,None]*255).astype('u1'); col[:,3]=255
    s=struct.pack('<IIII',0x0001003E,nt,nv,1)+col.tobytes()+U.astype('<f4').tobytes()+t.tobytes()+struct.pack('<4f',*c,r)+struct.pack('<II',1,1)+V.astype('<f4').tobytes()+N.astype('<f4').tobytes()
    m=ck(7,ck(1,struct.pack('<I4BIIfff',0,255,255,255,255,0x18CD723C,1,1.,0.,1.))+ck(6,ck(1,struct.pack('<I',0x1106))+ck(2,pad4(tex))+ck(2,pad4(''))+ck(3,b''))+ck(3,b''))
    ext=ck(3,ck(0x50E,struct.pack('<III',0,1,nt*3)+struct.pack('<II',nt*3,0)+F.astype('<u4').tobytes())+ck(0x253F2FD,struct.pack('<I',0))); return ck(0xF,ck(1,s)+ck(8,ck(1,struct.pack('<Ii',1,-1))+m)+ext)
def flashgeo(w):
    L,D=SIZ[w]; P=[];U=[];N=[]
    def quad(a,b,c,d,u): 
        for t in((0,1,2),(0,2,3)): P.append([(a,b,c,d)[i] for i in t]); U.append([u[i] for i in t]); N.append([(0,0,1)]*3)
        for t in((2,1,0),(3,2,0)): P.append([(a,b,c,d)[i] for i in t]); U.append([u[i] for i in t]); N.append([(0,0,1)]*3)
    for k in range(3): t=np.pi*k/3+.3; e=np.array((0,np.cos(t),np.sin(t)))*D*.42; x0,x1=np.array((-.02,0,0)),np.array((L,0,0)); quad(x0-e,x1-e,x1+e,x0+e,((.004,.99),(.492,.99),(.492,.01),(.004,.01)))
    for x,s,a in((.012,1.,0.),(L*.30,.62,.5)): e,f=np.array((0,np.cos(a),np.sin(a)))*D*.5*s,np.array((0,-np.sin(a),np.cos(a)))*D*.5*s; o=np.array((x,0,0)); quad(o-e-f,o+e-f,o+e+f,o-e+f,((.51,.99),(.99,.99),(.99,.01),(.51,.01)))
    P,U,N=np.array(P,float),np.array(U,float),np.array(N,float); V,N,U,_,F=weld(P,U,N,None); return V,N,U,np.ones(len(V)),F
def native(name,im,cc,mip):
    lv=[]; w,h=im.size; alpha=cc!=b'DXT1'
    while 1:
        q=im.resize((w,h),Image.LANCZOS) if im.size!=(w,h) else im; lv.append(enc(q,cc))
        if not mip or min(w,h)<=4: break
        w//=2; h//=2
    f={b'DXT1':0x0200,b'DXT3':0x0300,b'DXT5':0x0300}[cc]|(0x8000 if mip else 0); st=struct.pack('<II',9,0x1106 if mip else 0x1102)+name.encode().ljust(32,b'\0')+b''.ljust(32,b'\0')+struct.pack('<I4sHHBBBB',f,cc,*im.size,16,len(lv),4,9 if alpha else 8)+b''.join(struct.pack('<I',len(x))+x for x in lv); return ck(0x15,ck(1,st)+ck(3,b''))
def tone(t): return (255*(t/255.)**.80).clip(0,255).astype('u1')
def icon(w):
    p=f'{H}/rn/ic_{w}.png'
    if not os.path.exists(p): return Image.new('RGBA',(64,64),(255,255,255,0))
    im=Image.open(p).convert('RGBA'); b=im.getbbox(); im=im.crop(b); k=62/max(im.size); im=im.resize((max(1,int(im.width*k)),max(1,int(im.height*k))),Image.LANCZOS); o=Image.new('RGBA',(64,64),(0,0,0,0)); o.paste(im,((64-im.width)//2,(64-im.height)//2),im); return o
def ship(w):
    d=np.load(f'{H}/npz/{w}.npz'); R,g=basis(w); P=raw(w,d['P'].reshape(-1,3)).reshape(-1,3,3); N=(d['N'].reshape(-1,3)@R).reshape(-1,3,3); tex='tp_'+w[:20]; parts=[str(x) for x in d['parts']]; FR=[(w,np.eye(3),np.zeros(3),-1)]; G=[];AT=[]; muz=None
    # every triangle must look outwards the way its normals say
    fn=np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]); bad=(fn*N.mean(1)).sum(1)<0
    if w in SIZ:
        muz=raw(w,MUZ[w]); FR.append(('gunflash',R,muz,0)); V,Nn,U,C,F=flashgeo(w); G.append(geom(V,Nn,U,C,F,'fl_'+w[:20])); AT.append((1,0))
    lo=[];hi=[];tot=0
    for i,p in enumerate(parts):
        s=d['K']==i; Q=P[s]; M=N[s]; fr=0
        if p=='namlu':
            R_=np.array((.873,-.070,.483)); R_/=np.linalg.norm(R_); r1=np.cross((0,0,1.),R_); r1/=np.linalg.norm(r1); o=raw(w,np.array([R_,r1,np.cross(R_,r1)])@(np.array((.829,-.001,.226))-g))      # the same place on the barrels as before the gun was tilted 8 degrees
            FR.append(('minigun2',R,o,0)); fr=len(FR)-1; Q=(Q-o)@R.T; M=M@R.T
        V,Nn,U,C,F=weld(Q,d['U'][s],M,d['G'][s]); G.append(geom(V,Nn,U,C,F,tex)); AT.append((fr,len(G)-1)); lo.append(P[s].reshape(-1,3).min(0)); hi.append(P[s].reshape(-1,3).max(0)); tot+=len(F)
    if w=='minigun': order=None
    fs=struct.pack('<I',len(FR))+b''.join(struct.pack('<12fii',*r.ravel(),*o,p,0) for _,r,o,p in FR); fl=ck(0xE,ck(1,fs)+b''.join(ck(3,ck(0x253F2FE,n.encode())) for n,*_ in FR))
    b=ck(0x10,ck(1,struct.pack('<III',len(AT),0,0))+fl+ck(0x1A,ck(1,struct.pack('<I',len(G)))+b''.join(G))+b''.join(ck(0x14,ck(1,struct.pack('<IIII',f,q,5,0))+ck(3,b'')) for f,q in AT)+ck(3,b'')); b+=b'\0'*(-len(b)%2048); open(f'{H}/out/{w}.dff','wb').write(b)
    T=[native(tex,Image.fromarray(tone(d['tex'])),b'DXT1',True)]+([native('fl_'+w[:20],Image.open(f'{H}/tx/fl_{w}.png'),b'DXT5',False)] if w in SIZ else [])+[native(w+'icon',icon(w),b'DXT3',False)]
    if w=='camera':
        from rwbak import crosshair; T.append(native('cameraCrosshair',crosshair(w),b'DXT5',False))
    if w in('sniper','cuntgun'):
        from durbun import crosshair; T.append(native({'sniper':'SNIPERcrosshair','cuntgun':'CUNTGUNcrosshair'}[w],crosshair(w),b'DXT5',False))
    t=ck(0x16,ck(1,struct.pack('<HH',len(T),2))+b''.join(T)+ck(3,b'')); t+=b'\0'*(-len(t)%2048); open(f'{H}/out/{w}.txd','wb').write(t)
    print('%-13s tris %5d flipped %4d dff %4dK txd %4dK box'%(w,tot,bad.sum(),len(b)//1024,len(t)//1024),np.min(lo,0).round(2),np.max(hi,0).round(2),'muzzle',None if w not in MUZ else raw(w,MUZ[w]).round(3))
if __name__=='__main__':
    for w in sys.argv[1:] or GUNS+MEL+'camera fire_ex spraycan grenade teargas molotov satchel bomb missile nvgoggles irgoggles gun_para'.split(): ship(w)
