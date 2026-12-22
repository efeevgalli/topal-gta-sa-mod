# -*- coding: utf-8 -*-
"""adds Grove Street and the hidden figures to the mod folder of the fan house (run after pack.py): models 18815-18830, topalsok.txd, their collision goes into topalev.col, their lines into topalev.ide"""
import pickle; _s=open('pack.py',encoding='utf8').read(); exec(_s[:_s.index("if __name__=='__main__'")].replace("z=np.load('final.npz'); K=[str(k).split('|') for k in z['keys']]","")); from sahnel import LAMP
src=_s[_s.index('def dff('):_s.index('def txd(')]
src=src.replace("def dff(name,parts):","def dff(name,parts,fx=()):").replace("C.reshape(-1,4)],1)","C.reshape(-1,7)],1)").replace("ck(0x253F2F9,struct.pack('<I',1)+col.tobytes())","ck(0x253F2F9,struct.pack('<I',1)+np.c_[A[:,9:12].round().astype('u1'),col[:,3]].astype('u1').tobytes())+(ck(0x253F2F8,struct.pack('<I',len(fx))+b''.join(fx)) if fx else b'')"); exec(src)
B=np.array([2488.,-1669.,12.4]); z=np.load('mah_son.npz'); K=[str(k).split('|') for k in z['keys']]; J=pickle.load(open('mah.pkl','rb')); F=np.load('../figur/fig.npz')
SID={**{f'tfg_{k}':18815+k for k in range(5)},**{'tmh_'+m:18820+i for i,m in enumerate(('cop','isik','isikh','resim','tak','takh','kara','fest','festh'))}}
FLAG=dict(tmh_isikh=2097220,tmh_takh=2097220,tmh_festh=2097220,tmh_resim=68,tmh_kara=68); DIST={k:80 if k[1]=='f' else 170 for k in SID}
def lamp(p,rgb,size,rng,shad,mode):
    d=bytearray(LAMP); struct.pack_into('<4B4f2B',d,0,*[int(v) for v in rgb],200,130.,rng,size,shad,mode,0); return struct.pack('<3fII',*p,0,len(d))+bytes(d)
used=[]; cols=b''; info={}
for n,i in SID.items():
    if n[1]=='f': k=int(n[-1]); b=F[f'C{k}'].reshape(-1,3); b=np.clip(b*(255 if b.max()<=2 else 1),0,255); C=np.stack([b,b,b,np.full(b.shape,255.),b,b,b],-1); L=[('tfg_figur',F[f'P{k}'].reshape(-1,3,3),F[f'U{k}'].reshape(-1,3,2),C)]; fx=[]
    else:
        m=n[4:]; L=[]; fx=[lamp(*q) for q in J['lights'].get(m,[])]
        for j,(a,t,kd) in sorted(enumerate(K),key=lambda x:x[1][2] in'24'):
            if a==m: P=z[f'P{j}']; ok=np.linalg.norm(np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]),axis=1)>1e-7; D=z[f'D{j}'][ok]; L.append((t,P[ok]-B,z[f'U{j}'][ok],np.concatenate([D,np.full(D.shape[:2]+(1,),255.),z[f'N{j}'][ok]],2)))
    b,bd,nv,nt,tx=dff(n,L,fx); open(OUT+n+'.dff','wb').write(b); used+=[t for t in tx if t not in used]; info[n]=(nv,nt,len(b)//1024,len(fx)); cols+=col(n,i,bd,[(np.array(a)-B,np.array(c)-B,s) for a,c,s in J['cols'].get(n[4:],[])] if n[1]=='m' else ())
T=txd(used); open(OUT+'topalsok.txd','wb').write(T); p=OUT+'topalev.col'; b=open(p,'rb').read(); o=0
while b[o:o+3]==b'COL' and struct.unpack_from('<H',b,o+30)[0]<18815: o+=struct.unpack_from('<I',b,o+4)[0]+8
b=b[:o]+cols; open(p,'wb').write(b+b'\0'*(-len(b)%2048)); q=OUT+'data/maps/topal/topalev.ide'; t=[l for l in open(q).read().split('\n') if l and l!='end' and 'topalsok' not in l]
open(q,'w',newline='\r\n').write('\n'.join(t+[f'{i}, {n}, topalsok, {DIST[n]}, {FLAG.get(n,0)}' for n,i in SID.items()]+['end',''])); print(info); print('pictures',len(used),len(T)//1024,'KB, col',len(b))
R=colr.read(open(p,'rb').read()); print([(c['name'],c['id'],len(c['box']),round(c['r'],1)) for c in R]); assert len({c['id'] for c in R})==len(R)
with contextlib.redirect_stdout(io.StringIO()): import common as C_
for n in SID: fr,P=C_.dff(open(OUT+n+'.dff','rb').read()); g=P[0][1]; assert len(g['V'])==info[n][0] and len(g['tri'])==info[n][1] and fr[0][0]==n and all(x in used for _,x in g['mats'])
