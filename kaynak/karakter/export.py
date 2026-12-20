"""Write the Topal parts as GTA SA clothing DFF/TXD files -> out/player.img/"""
import struct,os,numpy as np
from PIL import Image,ImageFilter
from scene import O,H
from skel import hanim
from dfflib import walk,geos
d=np.load(f'{H}/bl/prep.npz'); D=np.load(f'{H}/bl/decim.npz'); ids=[int(i) for i in d['ids']]; OUT=f'{H}/out/player.img'; os.makedirs(OUT,exist_ok=True)
def ck(t,body,v=0x1803FFFF): return struct.pack('<III',t,len(body),v)+body
# ---------- meshes
def nrm(v): return v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-9)
def nearest(Q,P):
    return np.concatenate([((Q[i:i+400,None]-P[None])**2).sum(2).argmin(1) for i in range(0,len(Q),400)])
def light(n):
    V,F,U,W=D[n+'_V'].astype(float),D[n+'_F'],D[n+'_UVC'].astype(float),D[n+'_W']; N=nrm(d[n+'_N'])[nearest(V,d[n+'_P'])]
    C=np.concatenate([U.reshape(-1,2).round(5),F.reshape(-1,1)],1); u,inv=np.unique(C,axis=0,return_inverse=True); i=u[:,2].astype(int); return [V[i],N[i],u[:,:2],inv.reshape(-1,3),W[i]]
def full(n): return [d[n+'_P'].astype(float),nrm(d[n+'_N'].astype(float)),d[n+'_uv'].copy(),d[n+'_F'],d[n+'_W']]
def tiles(n):
    '''like light(), but triangles of the ear / hand use their own picture (third uv column = which one)'''
    V,F,W=D[n+'_V'].astype(float),D[n+'_F'],D[n+'_W']; N=nrm(d[n+'_N'])[nearest(V,d[n+'_P'])]
    if n=='head': U,f=D['head_UVC'].astype(float),D['head_FL']>0; U2=(D['head_UV2'].astype(float)-ST.EBOX[0])/ST.EBOX[1]
    else:
        u,s=armcoord(V); U=u[F]; wr=np.ptp(U,axis=1)>.5; q=U[wr]; U[wr]=np.where(q<.5,q+1,q); U=np.stack([np.clip((s[F]-S0)/(S1-S0),0,1),np.clip(U/XW,0,1)],2); U2=(D['arms_UV2'].astype(float)-ST.HBOX[0])/ST.HBOX[1]; f=(s[F].min(1)>WR-.004)&((U2>0)&(U2<1)).all((1,2)); print('hand triangles',f.sum(),'of',len(F))
    U2[...,1]=1-U2[...,1]; U=np.where(f[:,None,None],U2,U); C=np.concatenate([U.reshape(-1,2).round(5),np.repeat(f,3)[:,None],F.reshape(-1,1)],1); u,inv=np.unique(C,axis=0,return_inverse=True); i=u[:,3].astype(int); return [V[i],N[i],u[:,:3],inv.reshape(-1,3),W[i]]
import skintex as ST
from skel import skel
_i,_,_,_J,_=skel('tshirt'); JP={b:_J[i][3,:3].astype(float) for i,b in enumerate(_i)}
def armcoord(P):
    '''u: angle round the arm (.5 = outer side, up = thumb side), s: metres from the shoulder along the arm'''
    u=np.zeros(len(P)); s=np.zeros(len(P))
    for sd,k in((1,30),(-1,20)):
        m=P[:,1]*sd>0; a,b=JP[k+2],JP[k+4]; x=(b-a)/np.linalg.norm(b-a); o=np.array([0,sd,0.]); o-=x*(o@x); o/=np.linalg.norm(o); f=np.array([1.,0,0]); f-=x*(f@x)+o*(f@o); f/=np.linalg.norm(f); d_=P[m]-a; s[m]=d_@x; u[m]=np.arctan2(d_@f,d_@o)/(2*np.pi)+.5
    return u,s
EL=np.linalg.norm(JP[33]-JP[32]); WR=EL+np.linalg.norm(JP[34]-JP[33]); S0=EL*.50; S1=WR+.010; XW=1.15
M={n:(tiles(n) if n in('head','arms') else full(n)) for n in [str(x) for x in d['names']]}
# ---------- solid hair: each tuft is cut to the outline its texture used to draw, so nothing is transparent
def outline(al):
    '''opaque outline of one 64x128 tuft: (s,t) of the two upper rows and of the jagged lower edge'''
    h,w=al.shape; op=al>=.75; side=lambda t:(np.flatnonzero(op[int(t*h)])[0]/w,(np.flatnonzero(op[int(t*h)])[-1]+1)/w); x0,x1=side(.40); cs=np.arange(int(x0*w)+1,int(x1*w)-1); e=np.array([np.flatnonzero(op[:,c])[-1] for c in cs],float)
    keep=[0,len(cs)-1]
    while len(keep)<7:
        keep.sort(); d=np.abs(e-np.interp(np.arange(len(cs)),keep,e[keep])); i=int(d.argmax())
        if d[i]<3: break
        keep.append(i)
    keep.sort(); return [(side(.12)[0],.10),(side(.12)[1],.10),(x0,.40),(x1,.40)]+[(cs[i]/w,e[i]/h) for i in keep]
def solid(n):
    P,N,uv,F,W=M[n]; tex=d[n+'_T'].astype(float); R=[[] for _ in range(5)]; o=0; assert len(P)%10==0
    cP,cN=M['cap'][0],M['cap'][1]; j=nearest(P,cP); hgt=((P-cP[j])*cN[j]).sum(1); P=P-cN[j]*(np.maximum(hgt-.0012,0)*.5)[:,None]
    for i in range(0,len(P),10):
        k=int(uv[i:i+10,0].mean()*4); q=outline(tex[:,k*64:(k+1)*64,3]/255)
        for a,t in q:
            g=(a-.03)/.94; r=np.clip((t-.015)/.97,0,1)*4; j0=min(int(r),3); f=r-j0; c=[(i+2*j0,(1-g)*(1-f)),(i+2*j0+1,g*(1-f)),(i+2*j0+2,(1-g)*f),(i+2*j0+3,g*f)]
            R[0].append(sum(P[x]*w for x,w in c)); R[1].append(sum(N[x]*w for x,w in c)); R[2].append(((k+a)/4,t)); R[4].append(sum(W[x]*w for x,w in c))
        m=len(q)-4; R[3]+=[(o,o+1,o+3),(o,o+3,o+2)]; mid=m//2
        for x in range(m-1): R[3].append(((o+2 if x<mid else o+3),o+4+x+1,o+4+x))
        R[3].append((o+2,o+3,o+4+mid)); o+=len(q)
    return [np.array(R[0]),nrm(np.array(R[1])),np.array(R[2]),np.array(R[3]),np.array(R[4])]
M['locks']=solid('locks')
def raise_cap():
    '''lift the inner hair layer up to the tufts so no daylight shows under them'''
    P,N,uv,F,W=M['cap']; L=M['locks'][0]; k=np.round(P,5); _,iv=np.unique(k,axis=0,return_inverse=True); iv=iv.ravel(); n=iv.max()+1; c=np.bincount(iv); Q=np.stack([np.bincount(iv,P[:,i])/c for i in range(3)],1); Nn=nrm(np.stack([np.bincount(iv,N[:,i]) for i in range(3)],1))
    G=iv[F]; e=np.sort(np.concatenate([G[:,[0,1]],G[:,[1,2]],G[:,[2,0]]]),1); e=e[e[:,0]!=e[:,1]]; u,ct=np.unique(e,axis=0,return_counts=True); rim=np.zeros(n,bool); rim[u[ct==1].ravel()]=True; h=np.zeros(n)
    for i in range(n):
        d=L-Q[i]; hh=d@Nn[i]; lat=np.linalg.norm(d-np.outer(hh,Nn[i]),axis=1); m=(lat<.014)&(hh>-.004)&(hh<.02); h[i]=np.percentile(hh[m],75) if m.any() else 0
    h=np.clip(h-.0004,0,None); h[rim]=0
    for _ in range(2):
        a=np.zeros(n); b=np.zeros(n); [(np.add.at(a,u[:,x],h[u[:,y]]),np.add.at(b,u[:,x],1)) for x,y in((0,1),(1,0))]; h=np.where(rim,0,.6*h+.4*a/np.maximum(b,1))
    M['cap'][0]=(Q+Nn*h[:,None])[iv]; return h
CAPH=raise_cap()
# ---------- arm picture
def armtex(w,h):
    import armskin; base=np.array(d['arms_T'].reshape(-1,d['arms_T'].shape[-1])[0][:3],float); t=int(round(h/XW)); o=armskin.arm(w,t,base,S0,S1,EL,WR); o=np.concatenate([o,o[:h-t]],0); return Image.fromarray(np.dstack([o,np.full(o.shape[:2],255)]).astype('u1'))
def hair_round_ear(im):
    '''paint scalp hair right up to the ear (it used to leave a square patch of bare skin)'''
    a=np.array(im).astype(float); h,w=a.shape[:2]; n=max(h,w); P,uv,F,e=d['head_P'],d['head_uv'],d['head_F'],d['head_ear']; E=P[np.unique(F[e])]; E=E[E[:,1]>0]; print('ear x',E[:,0].min().round(3),E[:,0].max().round(3),'z',E[:,2].min().round(3),E[:,2].max().round(3)); xa,xb,za,zb=E[:,0].min(),E[:,0].max(),E[:,2].min(),E[:,2].max()
    T=F[~e]; A_,Mk,_=ST.raster(T,uv[T]*[w/n,h/n],P,n); A_,Mk=A_[:h,:w],Mk[:h,:w]; r=np.random.default_rng(8); ns=ST.noise(r,w,h,40,60)*.0022+ST.noise(r,w,h,14,22)*.0018; x,z=A_[...,0],A_[...,2]; g=lambda v,s:np.clip(v/s+.5,0,1)
    xm=xa+.62*(xb-xa); back=g(xm-x+ns,.004)*g(z-(za+.026)+ns*.4,.007); top=g(z-(zb-.010)+ns,.005)*g(xb+.016-x+ns,.005); m=np.maximum(back,top)*Mk*(np.abs(A_[...,1])>.035)*(z<.76); m=ST.fill(m[...,None],Mk,8)[...,0]; m=ST.blur(m,.8)[...,None]
    patch=a[int(h*.10):int(h*.28),int(w*.08):int(w*.45),:3]; rp=np.tile(np.concatenate([np.concatenate([patch,patch[:,::-1]],1),np.concatenate([patch[::-1],patch[::-1,::-1]],1)],0),(6,4,1))[:h,:w]; a[...,:3]=a[...,:3]*(1-m)+(rp*.9+np.array([4,3,2]))*m; return Image.fromarray(a.clip(0,255).astype('u1'))
BASE=np.array(d['arms_T'].reshape(-1,d['arms_T'].shape[-1])[0][:3],float)
def pick(a,b): return lambda uv:np.where(uv[:,2:3]>0,b(uv[:,:2]),a(uv[:,:2]))
# ---------- atlases
def pim(n): t=d[n+'_T']; t=np.dstack([t,np.full(t.shape[:2],255,'u1')]) if t.shape[-1]==3 else t; return Image.fromarray(t.astype('u1'))
def pad(im,k):
    """repeat the border k px outwards so filtering never picks up a neighbour"""
    return Image.fromarray(np.pad(np.array(im),((k,k),(k,k),(0,0)),'edge'))
def place(at,im,x,y,w,h,k=3): at.paste(pad(im.resize((w,h),Image.LANCZOS),k),(x-k,y-k)); return lambda uv:np.column_stack([(x+uv[:,0]*w)/at.width,(y+uv[:,1]*h)/at.height])
def flat(at,n,x,y,s=12,c=None): c=c or tuple(int(v) for v in d[n+'_T'].reshape(-1,d[n+'_T'].shape[-1])[0][:3])+(255,); at.paste(c,(x,y,x+s,y+s)); return lambda uv:np.tile([(x+s/2)/at.width,(y+s/2)/at.height],(len(uv),1))
A={}; mp={}
a=Image.new('RGBA',(1024,512),(50,34,84,255)); a.paste(pim('shirt').resize((1024,512),Image.LANCZOS),(0,0)); mp['shirt']=lambda uv:uv; mp['collar']=flat(a,'collar',4,4,16); A['shirt']=a
a=Image.new('RGBA',(512,512),(150,112,92,255)); hi=hair_round_ear(pim('head')); h_=place(a,hi,4,4,288,504,3); hp_=np.array(hi)[...,:3]; mp['eyel']=place(a,pim('eyel'),304,8,64,64); mp['eyer']=place(a,pim('eyer'),384,8,64,64); mp['mouth']=flat(a,'mouth',304,96,24)
EB=np.array([191,146,119.]); mp['head']=pick(h_,place(a,Image.fromarray(ST.ear(200,EB).astype('u1')).convert('RGBA'),304,134,200,200)); A['head']=a
a=Image.new('RGBA',(1024,512),tuple(int(v) for v in BASE)+(255,)); mp['arms']=pick(place(a,armtex(576,500),4,6,576,500),place(a,Image.fromarray(ST.hand(428,BASE).astype('u1')).convert('RGBA'),588,40,428,428)); A['arms']=a
a=Image.new('RGBA',(512,512),(38,44,72,255)); t=np.array(pim('pants')); t[...,3]=255; t=np.concatenate([t,t[:,:40]],1); w0=256; q=place(a,Image.fromarray(t),4,4,276,504); mp['pants']=lambda uv,q=q:q(np.column_stack([uv[:,0]*512/552,uv[:,1]]))
t=pim('shoel'); t=t.crop((0,0,512,256+4)); q2=place(a,t,290,8,216,216); mp['shoel']=mp['shoer']=lambda uv,q=q2:q(np.column_stack([uv[:,0],uv[:,1]*512/260])); A['legs']=a
a=Image.new('RGBA',(256,512),(26,23,20,255)); cap=np.array(pim('cap')).astype(float); lk=np.array(pim('locks')).astype(float)
for t in(cap,lk): t[...,3]=255
cp=np.pad(cap,((0,8),(0,0),(0,0)),'edge'); a.paste(Image.fromarray(cp.astype('u1'),'RGBA'),(0,0)); a.paste(Image.fromarray(lk.astype('u1'),'RGBA'),(0,320)); L=lambda h,y,n:(lambda uv:np.column_stack([uv[:,0],(y+uv[:,1]*n)/512])); mp['cap']=L(0,0,cap.shape[0]); mp['locks']=L(0,320,lk.shape[0]); A['hair']=a
assert cap.shape[1]==256 and lk.shape[1]==256
a=A['hair']; mp['glass']=flat(a,'glass',100,470,24)
# the shirt hem moves exactly like the trousers underneath it
P_,W_=M['shirt'][0],M['shirt'][4].copy(); k=np.clip((.02-P_[:,2])/.07,0,1)[:,None]; PP,PW=M['pants'][0],M['pants'][4]; dd=((P_[:,None]-PP[None])**2).sum(2); jj=np.argsort(dd,1)[:,:6]; ww=1/(np.take_along_axis(dd,jj,1)+1e-5); ww/=ww.sum(1,keepdims=True); M['shirt'][4]=W_*(1-k)+k*(PW[jj]*ww[...,None]).sum(1)
SLOT={'shirt':['shirt','collar'],'head':['head','mouth','eyel','eyer'],'legs':['pants','shoel','shoer'],'hair':['cap','locks','glass'],'arms':['arms']}
TWO={'locks','glass','lensl','lensr','mouth'}
def join(slot,mode):
    V,N,U,T,B=[],[],[],[],[]; o=0
    for n in SLOT[slot]:
        P,Nn,uv,F,W=M[n]; F=np.array(F); F=np.concatenate([F,F[:,::-1]]) if n in TWO else F; V.append(P); N.append(Nn); U.append(mp[n](uv)); T.append(F+o); o+=len(P); B+=[(n,W)]
    return np.vstack(V),np.vstack(N),np.vstack(U),np.vstack(T),B
# ---------- face weights taken from CJ's heads by position (upper/lower lip kept apart)
def cjface(f):
    b=open(f'{O}/{f}.dff','rb').read(); ha=[h[0] for h in hanim(b)]; g=geos(b)[0][2]; W=np.zeros((g['nv'],len(ha))); [np.add.at(W,(np.arange(g['nv']),g['bi'][:,c]),g['bw'][:,c]) for c in range(4)]; return g,W,ha
ZM=.6057
def face(f,P,body,smooth_F=None,raw=None):
    """weights of the facial bones for points P, blended over the plain head weights"""
    g,W,ha=cjface(f); V=g['V']; fb=[i for i,b in enumerate(ha) if b in(6,7,8) or b>=5000 or(f=='cs_head' and b in(30,40))]
    eye=[i for i in fb if ha[i] in(5018,5019)]; keep=W[:,eye].sum(1)<.5 if eye else np.ones(len(V),bool); V=V[keep]; W=W[keep]
    lo=[i for i in range(len(ha)) if ha[i] in(5015,5017,30,8)]; up=[i for i in range(len(ha)) if ha[i] in(5008,5007,5)]
    lower=W[:,lo].sum(1)>.5; mz=(V[lower&(V[:,0]>.115)&(np.abs(V[:,1])<.02)][:,2].max()+V[~lower&(V[:,0]>.115)&(np.abs(V[:,1])<.02)&(V[:,2]<.625)][:,2].min())/2
    q=P.copy(); q[:,2]=np.interp(P[:,2],[.45,.545,ZM,.678,.80],[.45,.545,mz,.679,.80]); nearm=(q[:,0]>.095)&(np.abs(q[:,1])<.031)&(np.abs(q[:,2]-mz)<.022)
    out=np.zeros((len(P),len(ha)))
    for i in range(len(P)):
        D2=(V[:,0]-q[i,0])**2*.35+(V[:,1]-q[i,1])**2+(V[:,2]-q[i,2])**2
        if nearm[i]: D2=D2+np.where(lower==(q[i,2]<mz),0,.01)
        j=np.argpartition(D2,5)[:5]; w=1/(D2[j]+2e-6); out[i]=(W[j]*w[:,None]).sum(0)/w.sum()
    m=np.zeros_like(out); m[:,fb]=out[:,fb]; return m,ha,mz
def relabel(W,src,dst):
    o=np.zeros((len(W),len(dst))); 
    for i,b in enumerate(src):
        if W[:,i].max()>0: o[:,dst.index(b)]+=W[:,i]
    return o
def weights(B,V,F,ha,cs):
    o=0; R=[]
    for n,W in B:
        P=V[o:o+len(W)]; w=relabel(W,ids,ha)
        if n in('head','mouth'):
            m,_,mz=face('cs_head' if cs else 'head',P,w); key=np.round(P,5); _,iv=np.unique(key,axis=0,return_inverse=True); iv=iv.ravel(); cnt=np.bincount(iv); fr=np.clip((P[:,0]-.02)/.03,0,1)*np.clip((P[:,2]-.535)/.015,0,1); m=m*fr[:,None]
            if n=='head':
                f=F[(F>=o).all(1)&(F<o+len(W)).all(1)]-o; e=np.unique(np.sort(np.concatenate([iv[f][:,[0,1]],iv[f][:,[1,2]],iv[f][:,[2,0]]]),1),axis=0); s=np.zeros((iv.max()+1,m.shape[1])); s[iv]=m
                for _ in range(2):
                    a=np.zeros_like(s); c=np.zeros(len(s)); [(np.add.at(a,e[:,x],s[e[:,y]]),np.add.at(c,e[:,x],1)) for x,y in((0,1),(1,0))]; s=.6*s+.4*a/np.maximum(c,1)[:,None]
                m=s[iv]
            w=w*(1-m.sum(1,keepdims=True))+m
        if n=='mouth': w[:]=0; hi=P[:,2]>P[:,2].mean(); w[hi,ha.index(5)]=1; w[~hi,ha.index(5015 if cs else 8)]=1
        if n in('eyel','eyer') and cs: w[:]=0; w[:,ha.index(5019 if P[:,1].mean()>0 else 5018)]=1
        R.append(w); o+=len(W)
    W=np.vstack(R); i=np.argsort(-W,1)[:,:4]; v=np.take_along_axis(W,i,1); v[v<.004]=0; v/=v.sum(1,keepdims=True); i[v==0]=0; return i,v
# ---------- DFF writer: frames/hierarchy come from an original clothing file, geometry is new
def geom(V,N,U,T,bi,bw,tail):
    nv,nt=len(V),len(T); c=(V.min(0)+V.max(0))/2; r=np.linalg.norm(V-c,axis=1).max(); tr=np.zeros((nt,4),'<u2'); tr[:,1],tr[:,0],tr[:,3]=T[:,0],T[:,1],T[:,2]
    s=struct.pack('<IIII',0x00010036,nt,nv,1)+U.astype('<f4').tobytes()+tr.tobytes()+struct.pack('<4f',*c,r)+struct.pack('<II',1,1)+V.astype('<f4').tobytes()+N.astype('<f4').tobytes()
    mat=ck(7,ck(1,struct.pack('<I4BIIfff',0,255,255,255,255,0,0,1.,0.,1.))+ck(3,b'')); ml=ck(8,ck(1,struct.pack('<Ii',1,-1))+mat)
    bm=ck(0x50E,struct.pack('<III',0,1,nt*3)+struct.pack('<II',nt*3,0)+T.astype('<u4').tobytes())
    used=sorted(set(bi[bw>0].tolist())); sk=ck(0x116,struct.pack('<4B',len(tail),len(used),int((bw>0).sum(1).max()),0)+bytes(used)+bi.astype('u1').tobytes()+bw.astype('<f4').tobytes()+tail.astype('<f4').tobytes()+struct.pack('<III',0,0,0))
    return ck(0xF,ck(1,s)+ml+ck(3,bm+sk+ck(0x253F2FD,struct.pack('<I',0))))
def dff(slot,tpl,cs=False):
    b=open(f'{O}/{tpl}.dff','rb').read(); ha=[h[0] for h in hanim(b)]; V,N,U,T,B=join(slot,cs); bi,bw=weights(B,V,T,ha,cs); out=b''; o=0; k=0
    while o+12<=len(b):
        t,s,v=struct.unpack_from('<III',b,o)
        if t!=0x10: break
        body=b''; p=o+12
        while p<o+12+s:
            t2,s2,v2=struct.unpack_from('<III',b,p)
            if t2==0x1A:
                for tt,oo,ss in walk(b,p,p+12+s2):
                    if tt==0x116: nb,nu=b[oo],b[oo+1]; nv=0; end=oo+ss
                    if tt==0x0F: gv=struct.unpack_from('<I',b,oo+12+8)[0]
                q=oo=None
                for tt,oo,ss in walk(b,p,p+12+s2):
                    if tt==0x116: nb,nu=b[oo],b[oo+1]; inv=np.frombuffer(b,'<f4',nb*16,oo+4+nu+gv*20).reshape(nb,16)
                assert nb==len(ha); body+=ck(0x1A,ck(1,struct.pack('<I',1))+geom(V,N,U,T,bi,bw,inv))
            else: body+=b[p:p+12+s2]
            p+=12+s2
        out+=ck(0x10,body); o+=12+s; k+=1
    assert k==3; return out+b'\0'*(-len(out)%2048),len(V),len(T)
def txd(name,im):
    w,h=im.size; a=np.array(im); alpha=a[...,3].min()<255; px=im.tobytes('raw','BGRA')
    if not alpha: pass
    nat=struct.pack('<II',9,0x1101)+name.encode().ljust(32,b'\0')+(name.encode()+b'a' if alpha else b'').ljust(32,b'\0')+struct.pack('<IIHHBBBB',0x500 if alpha else 0x600,21 if alpha else 22,w,h,32,1,4,1 if alpha else 0)+struct.pack('<I',len(px))+px
    b=ck(0x16,ck(1,struct.pack('<HH',1,2))+ck(0x15,ck(1,nat)+ck(3,b''))+ck(3,b'')); return b+b'\0'*(-len(b)%2048)
NAMES={'shirt':('chinos','chucksblack'),'head':('timber','visor'),'legs':('legspants','dustmask'),'hair':('capandband','fez'),'arms':('cappolice','cappolice')}; CSHEAD='chucks'
if __name__=='__main__':
    tot=[0,0]
    for s,(m,t) in NAMES.items():
        b,nv,nt=dff(s,'head'); open(f'{OUT}/{m}.dff','wb').write(b); x=txd('topal_'+s,A[s]); open(f'{OUT}/{t}.txd','wb').write(x); A[s].save(f'{H}/out/{s}.png'); tot[0]+=nv; tot[1]+=nt; print(s,m,'verts',nv,'tris',nt,'dff',len(b),'txd',t,A[s].size,len(x))
    b,nv,nt=dff('head','cs_head',True); open(f'{OUT}/{CSHEAD}.dff','wb').write(b); print('cs head',nv,nt,len(b),'| total',tot)
