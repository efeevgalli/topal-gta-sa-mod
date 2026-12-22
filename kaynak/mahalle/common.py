import struct,numpy as np
def kids(b,o,e):
    while o+12<=e:
        t,s,_=struct.unpack_from('<III',b,o)
        if t==0 or o+12+s>e: break
        yield t,o+12,s; o+=12+s
def dff(b):
    """-> frames[(name,world matrix)], parts[(frame index, V, N, uv, tri, mat index, materials)]"""
    cl=next((o,s) for t,o,s in kids(b,0,len(b)) if t==0x10); L=list(kids(b,cl[0],cl[0]+cl[1])); fr=[]; nm=[]; geo=[]; at=[]
    for t,o,s in L:
        if t==0x0E:
            for t2,o2,s2 in kids(b,o,o+s):
                if t2==1:
                    n,=struct.unpack_from('<I',b,o2)
                    for i in range(n): x=struct.unpack_from('<12fii',b,o2+4+56*i); M=np.eye(4); M[:3,:3]=np.array(x[:9]).reshape(3,3); M[3,:3]=x[9:12]; fr.append((M,x[12]))
                elif t2==3: nm.append(next((b[o3:o3+s3].decode('latin1').strip('\0') for t3,o3,s3 in kids(b,o2,o2+s2) if t3==0x253F2FE),''))
        elif t==0x1A:
            for t2,o2,s2 in kids(b,o,o+s):
                if t2!=0x0F: continue
                g={}
                for t3,o3,s3 in kids(b,o2,o2+s2):
                    if t3==1:
                        p=o3; fl,nt,nv,_=struct.unpack_from('<IIII',b,p); p+=16
                        if fl&8: p+=4*nv
                        nuv=(fl>>16)&255 or (2 if fl&0x80 else 1 if fl&4 else 0); g['uv']=np.frombuffer(b,'<f4',nv*2,p).reshape(-1,2) if nuv else np.zeros((nv,2)); p+=8*nv*nuv
                        tr=np.frombuffer(b,'<u2',nt*4,p).reshape(-1,4); g['tri']=np.stack([tr[:,1],tr[:,0],tr[:,3]],1).astype(int); g['mat']=tr[:,2].astype(int); p+=8*nt+16; hv,hn=struct.unpack_from('<II',b,p); p+=8; g['V']=np.frombuffer(b,'<f4',nv*3,p).reshape(-1,3); p+=12*nv; g['N']=np.frombuffer(b,'<f4',nv*3,p).reshape(-1,3) if hn else None
                    elif t3==8:
                        g['mats']=[]
                        for t4,o4,s4 in kids(b,o3,o3+s3):
                            if t4!=7: continue
                            c=None; tx=''
                            for t5,o5,s5 in kids(b,o4,o4+s4):
                                if t5==1: c=tuple(b[o5+4:o5+8])
                                elif t5==6: tx=next(b[o6:o6+s6].split(b'\0')[0].decode('latin1') for t6,o6,s6 in kids(b,o5,o5+s5) if t6==2)
                            g['mats'].append((c,tx))
                geo.append(g)
        elif t==0x14:
            o2=next(o2 for t2,o2,s2 in kids(b,o,o+s) if t2==1); at.append(struct.unpack_from('<II',b,o2))
    W=[]
    for M,p in fr: W.append(M@W[p] if p>=0 else M)
    nm+=['']*(len(W)-len(nm)); return list(zip(nm,W,[p for _,p in fr])),[(f,geo[g]) for f,g in at]
def gta3(names): raise NotImplementedError
