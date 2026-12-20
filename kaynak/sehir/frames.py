"""billboard frames: the board behind an ad moves away from it (positions only, same file size), so it cannot flicker through"""
import io,contextlib,struct,os,numpy as np
with contextlib.redirect_stdout(io.StringIO()): from idx import toc,rd
tc=toc(); CH=lambda b,o:struct.unpack_from('<III',b,o)
def geoms(b,o,e):
    while o+12<=e:
        t,s,v=CH(b,o)
        if t==0x0F: yield o,s
        elif t in(0x10,0x1A): yield from geoms(b,o+12,o+12+s)
        o+=12+s
def edit(m,rule):
    b=bytearray(rd(m+'.dff',tc)); n0=len(b); log=[]
    for o,s in geoms(b,0,len(b)):
        p=o+24; fmt,nt,nv,nm=struct.unpack_from('<IIII',b,p); p+=16; uvs=(fmt>>16)&255 or (2 if fmt&0x80 else 1 if fmt&4 else 0)
        assert not fmt&0x1000000
        if fmt&8: p+=4*nv
        p+=8*nv*uvs; T=np.frombuffer(b,'<u2',nt*4,p).reshape(-1,4); tri=T[:,[1,0,3]].astype(int); mat=T[:,2]; p+=8*nt; sph=p; p+=24; V=np.frombuffer(b,'<f4',nv*3,p).reshape(-1,3).copy()
        ml=o+24+0; q=o+12+12+CH(b,o+12)[1]; names=[]; t,ls,_=CH(b,q); assert t==8; z=q+12; e=z+ls
        while z<e:
            t,ss,_=CH(b,z)
            if t==7:
                h=b.find(struct.pack('<I',2),z+12,z+12+ss); nmx=''; x=z+12
                while x+12<=z+12+ss:
                    t2,s2,_=CH(b,x)
                    if t2==6:
                        y=x+12; y+=12+CH(b,y)[1]; nmx=bytes(b[y+12:y+12+CH(b,y)[1]]).split(b'\0')[0].decode().lower()
                    x+=12+s2
                names.append(nmx)
            z+=12+ss
        n=np.cross(V[tri[:,1]]-V[tri[:,0]],V[tri[:,2]]-V[tri[:,0]]); a=np.linalg.norm(n,axis=1)/2; n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9
        sel=[i for i in range(nt) if a[i]>30 and abs(n[i,2])<.2 and rule(names[mat[i]],n[i],V[tri[i]])]; mv=sorted(set(tri[sel].ravel())); other=set(tri[[i for i in range(nt) if i not in sel]].ravel())
        assert not set(mv)&other,(m,'shared vertices',len(set(mv)&other))
        O=V.copy()
        for i in mv:
            side=rule('',None,V[i]); old=V[i,0]; V[i,0]=side; log.append((round(float(old),2),round(float(V[i,0]),2)))
        if m=='lodlbd2':      # both ads lean together at one end: the board stays 20% short of it
            for i in mv:
                if abs(O[i,0])<1.2: V[i,1]+=.2*(V[mv,1].max()-V[mv,1].min())*(1 if V[i,1]<0 else -1)
        if mv: b[p:p+nv*12]=V.tobytes(); r,=struct.unpack_from('<f',b,sph+12); struct.pack_into('<f',b,sph+12,r+2.7)
    assert len(b)==n0; return bytes(b),log
def single(tex,dx,front=None):      # ads stand on the -x side
    def r(t,n,v):
        if n is None: return v[0]+dx
        return t==tex and (front is None or n[0]*front>.5)
    return r
def double(tex,inset):         # ads on both sides: both boards go to the middle
    def r(t,n,v):
        if n is None: return .04*np.sign(v[0])
        return t==tex
    return r
R={'lodlbd1':single('billblod',2.6),'lodlbd3':single('billblod',2.6),'lodlbd2':double('billblod',0),'billbd1':single('bbback',.75),'billbd3':single('bbback',.75),'billbd2':double('bbback',0)}
if __name__=='__main__':
    os.makedirs('outd',exist_ok=True)
    for m,f in R.items():
        try: b,l=edit(m,f)
        except AssertionError as e: print('FAIL',m,e); continue
        open(f'outd/{m}.dff','wb').write(b); print(m,len(b),l)
