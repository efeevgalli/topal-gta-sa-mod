"""CJ skeleton from a clothing DFF: bone ids, joint positions (model space), parents."""
import os,struct,numpy as np
from dfflib import walk,geos
H=os.path.dirname(os.path.abspath(__file__)); O=f'{H}/skin/orig'
def hanim(b):
    best=None
    for t,o,s in walk(b,0,len(b)):
        if t==0x11E:
            v,i,n=struct.unpack_from('<III',b,o)
            if n: best=[struct.unpack_from('<III',b,o+20+12*k) for k in range(n)]
    return best
def skel(f,k=2):
    b=open(f'{O}/{f}.dff','rb').read(); ha=hanim(b); g=-1; out=None
    for t,o,s in walk(b,0,len(b)):
        if t==0x0F: g+=1; nv=struct.unpack_from('<I',b,o+12+8)[0]
        if t==0x116 and g==k:
            nb,nu=b[o],b[o+1]; q=o+4+nu+nv*20; M=np.frombuffer(b,'<f4',nb*16,q).reshape(nb,4,4).copy(); out=M
    M=out.copy(); M[:,:,3]=[0,0,0,1]; J=np.linalg.inv(M); par=[];st=[];last=-1
    for i,(bid,idx,fl) in enumerate(ha):
        par.append(last)
        if fl&2: st.append(last)
        last=i
        if fl&1: last=st.pop() if st else -1
    return [h[0] for h in ha],[h[1] for h in ha],[h[2] for h in ha],J,par
if __name__=='__main__':
    for f in('tshirt','jeans','head','cs_head'):
        ids,ix,fl,J,par=skel(f); g=geos(open(f'{O}/{f}.dff','rb').read())[0][2]; W=np.zeros((g['nv'],len(ids)))
        for c in range(4): np.add.at(W,(np.arange(g['nv']),g['bi'][:,c]),g['bw'][:,c])
        print(f,len(ids),'verts',g['nv'])
        if f in('tshirt','jeans','head'):
            for i,b in enumerate(ids):
                m=W[:,i]>.5; print('  ',i,b,'par',par[i]if par[i]<0 else ids[par[i]],J[i][3,:3].round(3),'n',int((W[:,i]>0).sum()),(g['V'][m].mean(0).round(3) if m.any() else ''))
