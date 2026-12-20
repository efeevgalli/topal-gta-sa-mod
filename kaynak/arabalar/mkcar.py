"""model + picture files of the liveries; every picture the car already had stays byte for byte (except the bike's SA sticker)"""
import sys,os,struct,numpy as np,cv2,io; import cars as C; from carlib import *; from txdlib import enc
ck=lambda t,d,v:struct.pack('<III',t,len(d),v)+d
PJ={'savanna':3,'blade':3,'broadway':2,'camper':1,'tornado':3,'sultan':3,'stratum':3,'elegy':3}
def native(im,name,v,alpha=False):
    cc=b'DXT5' if alpha else b'DXT1'; im=im.convert('RGBA' if alpha else 'RGB'); W,H=w,h=im.size; px=b''; n=0
    while 1:
        e=enc(im if n==0 else im.resize((w,h),Image.BOX),cc); px+=struct.pack('<I',len(e))+e; n+=1
        if min(w,h)<=4: break
        w//=2; h//=2
    nm=name.encode().ljust(32,b'\0'); assert len(nm)==32
    hd=struct.pack('<II',9,0x1106)+nm+b'\0'*32+struct.pack('<I4sHHBBBB',0x8300 if alpha else 0x8200,cc,W,H,16,n,4,9 if alpha else 8); return ck(0x15,ck(1,hd+px,v)+ck(3,b'',v),v)
def txd(b,new):
    """new: name -> (picture, alpha); same name replaces, other names are added"""
    ty,o,s,v=next(c for c in chunks(b,0,len(b)) if c[0]==0x16); inner=list(chunks(b,o+12,o+12+s)); body=b''; left=dict(new); cnt=0; ext=b''; V=v
    for t2,o2,s2,v2 in inner[1:]:
        raw=b[o2:o2+12+s2]
        if t2!=0x15: ext+=raw; continue
        nm=b[o2+32:o2+64].split(b'\0')[0].decode('latin1'); V=v2; k=next((x for x in left if x.lower()==nm.lower()),None); cnt+=1
        body+=raw if k is None else native(left[k][0],nm,v2,left.pop(k)[1])
    for k,(im,a) in left.items(): body+=native(im,k,V,a); cnt+=1
    st=inner[0]; d=b[st[1]+12:st[1]+12+st[2]]; return ck(0x16,ck(1,struct.pack('<H',cnt)+d[2:],st[3])+body+(ext or ck(3,b'',v)),v)
def same(m,b,nb,new):
    """re-read: old pictures untouched, new ones look like what was drawn"""
    A={t['name'].lower():decode(b,t).tobytes() for t in textures(b)}; B={t['name'].lower():t for t in textures(nb)}; N={k.lower():v for k,v in new.items()}; assert set(B)==set(A)|set(N),m
    for k,t in B.items():
        im=decode(nb,t)
        if k in N:
            q=N[k][0].convert('RGBA'); a=np.array(im).astype(int); z=np.array(q).astype(int); al=z[...,3:]/255; assert im.size==q.size and (np.abs(a[...,:3]-z[...,:3])*al).mean()<6,(m,k,(np.abs(a[...,:3]-z[...,:3])*al).mean())
            if N[k][1]: assert np.abs(a[...,3]-z[...,3]).mean()<6
        else: assert im.tobytes()==A[k],(m,k)
def tris(c): return np.concatenate([np.sort((g.V@R+p)[g.tri].reshape(len(g.tri),-1),1) for n,R,p,g in c.at])
def make(m):
    o=Car(m); b=o.tx
    if m=='copbike': p,ex=C.bike(); new={k:(v,True) for k,v in ex.items()}
    else:
        p=C.P(m); C.J[m](p); p.fin(); im=p.pic(); im.save(f'new/{m}.png'); new={p.tex:(im,False)}
    d=p.dff(); t=txd(b,new); same(m,b,t,new); open(f'out/{m}.dff','wb').write(d); open(f'out/{m}.txd','wb').write(t)
    # model check: same parts, same shape, corners inside the picture
    old_rd,old=C.Car.__init__.__globals__['rd'],None; G_=Car.__init__.__globals__; G_['rd']=lambda n,tc: open('out/'+n,'rb').read()
    try: q=Car(m)
    finally: G_['rd']=old_rd
    assert dump(q.tree)==d and np.array_equal(tris(q),tris(o)); assert [a[0] for a in q.at]==[a[0] for a in o.at] and all(len(x[3].tri)==len(y[3].tri) for x,y in zip(q.at,o.at))
    for g in q.geos:
        for k,M in enumerate(g.M):
            if m!='copbike' and M[2]==p.tex.lower(): u=g.uv[0][g.tri[g.mat==k]]; assert u.size==0 or (u.min()>=0 and u.max()<=1),m
        assert g.tri.max()<len(g.V)
        bm=[x for x in kid(g.node,3)[0][2] if x[0]==0x50E][0][2]; assert struct.unpack_from('<III',bm)[2]==3*len(g.tri)
    n=0
    for i in range(1,PJ.get(m,0)+1):
        f=f'{m}{i}.txd'; b1=rd(f,tc); T=list(textures(b1)); assert len(T)==1; a=np.array(decode(b1,T[0]).convert('RGB')).astype('f4'); ok=~np.isnan(p.ouv[...,0]); uv=np.nan_to_num(p.ouv); th,tw=a.shape[:2]
        z=cv2.remap(np.pad(a,((2,2),(2,2),(0,0)),'wrap'),((uv[...,0]%1)*tw-.5+2).astype('f4'),((uv[...,1]%1)*th-.5+2).astype('f4'),cv2.INTER_LINEAR); md=np.median(a.reshape(-1,3),0); body=p.cov>0
        z[body&~ok]=md; _,ix=cv2.distanceTransformWithLabels((~body).astype('u1'),cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL); r,c=np.nonzero(body); tb=np.zeros(ix.max()+1,int); tb[ix[r,c]]=np.arange(len(r)); z=z[r[tb[ix]],c[tb[ix]]]; z[-12:,-12:]=md
        im=Image.fromarray(z.clip(0,255).astype('u1')); N={T[0]['name']:(im,False)}; t1=txd(b1,N); same(f,b1,t1,N); open('out/'+f,'wb').write(t1); im.save(f'new/{m}{i}.png'); n+=1
    return m,len(t),len(d),n
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(8) as ex: R=list(ex.map(make,sys.argv[1:] or list(C.J)+['copbike']))
    print(len(R),'vehicles',sum(r[3] for r in R),'paintjobs',sum(os.path.getsize('out/'+f) for f in os.listdir('out'))//2**20,'MB',len(os.listdir('out')))
