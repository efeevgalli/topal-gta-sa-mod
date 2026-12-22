# -*- coding: utf-8 -*-
"""npz/jetpack.npz -> out/jetpack.dff + .txd with the frames the game looks for: jetpack, jetball2 (right), jetball1 (left)"""
from ihrac import *
PV={'ana':('jetpack',(0,0,0)),'sag_nozul':('jetball2',(.262,-.318,-.182)),'sol_nozul':('jetball1',(-.262,-.318,-.182))}
d=np.load(H+'/npz/jetpack.npz'); parts=[str(x) for x in d['parts']]; assert set(parts)==set(PV),parts
P,N=d['P'].astype(float),d['N'].astype(float); bad=(np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0])*N.mean(1)).sum(1)<0; print('flipped',bad.sum(),'of',len(P))
FR=[]; G=[]; AT=[]
for p in('ana','sag_nozul','sol_nozul'):
    n,o=PV[p]; s=d['K']==parts.index(p); V,Nn,U,C,F=weld(P[s]-np.array(o),d['U'][s],N[s],d['G'][s]); FR.append((n,np.eye(3),np.array(o,float),-1 if not FR else 0)); G.append(geom(V,Nn,U,C,F,'tp_jetpack')); AT.append((len(FR)-1,len(G)-1)); print(p,n,'verts',len(V),'tris',len(F),V.min(0).round(3),V.max(0).round(3))
AT=[AT[1],AT[2],AT[0]]
fs=struct.pack('<I',3)+b''.join(struct.pack('<12fii',*r.ravel(),*o,p,0) for _,r,o,p in FR); fl=ck(0xE,ck(1,fs)+b''.join(ck(3,ck(0x253F2FE,n.encode())) for n,*_ in FR))
b=ck(0x10,ck(1,struct.pack('<III',3,0,0))+fl+ck(0x1A,ck(1,struct.pack('<I',3))+b''.join(G))+b''.join(ck(0x14,ck(1,struct.pack('<IIII',f,q,5,0))+ck(3,b'')) for f,q in AT)+ck(3,b'')); b+=b'\0'*(-len(b)%2048); open(H+'/out/jetpack.dff','wb').write(b)
T=[native('tp_jetpack',Image.fromarray(tone(d['tex'])),b'DXT1',True),native('jetpackicon',icon('jetpack'),b'DXT3',False)]; t=ck(0x16,ck(1,struct.pack('<HH',len(T),2))+b''.join(T)+ck(3,b'')); t+=b'\0'*(-len(t)%2048); open(H+'/out/jetpack.txd','wb').write(t); print('dff',len(b)//1024,'K txd',len(t)//1024,'K')
