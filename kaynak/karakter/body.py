"""Pose the new human on CJ's skeleton. Output axes: X front, Y left, Z up (game model space)."""
from head2 import *; from skel import skel
MAP={'Root':1,'pelvis':1,'spine_01':2,'spine_02':2,'spine_03':3,'neck_01':4,'head':5}
for s,k in(('l',30),('r',20)):
    MAP.update({f'clavicle_{s}':k+1,f'upperarm_{s}':k+2,f'lowerarm_{s}':k+3,f'hand_{s}':k+4,f'thumb_01_{s}':k+4,f'thumb_02_{s}':k+4,f'thumb_03_{s}':k+4}); [MAP.update({f'{f}_01_{s}':k+5,f'{f}_02_{s}':k+6,f'{f}_03_{s}':k+6}) for f in('index','middle','ring','pinky')]
for s,k in(('l',40),('r',50)): MAP.update({f'thigh_{s}':k+1,f'calf_{s}':k+2,f'foot_{s}':k+3,f'ball_{s}':k+4})
def rotab(a,b):
    a=a/np.linalg.norm(a); b=b/np.linalg.norm(b); v=np.cross(a,b); c=a@b; K=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]); return np.eye(3)+K+K@K/(1+c)
def axang(u,t): u=u/np.linalg.norm(u); K=np.array([[0,-u[2],u[1]],[u[2],0,-u[0]],[-u[1],u[0],0]]); return np.eye(3)+np.sin(t)*K+(1-np.cos(t))*K@K
G=lambda P:np.stack([-P[...,1],P[...,0],P[...,2]],-1)
KZ=([0,.965,1.08,1.22,1.441,1.50,1.58,1.644,2],None)
def hand(s,k,R,wr,W_,hd,ix,tail,Jp,T,palm=.80,wide=.93):
    """Rebuild the hand on the game's own finger joints: same length as CJ's, fingers slightly curled, thumb along the palm."""
    tl=G(tail); sd=1 if s=='l' else -1; un=lambda v:v/np.linalg.norm(v); ax=un(Jp[k+5]-W_); st=lambda u,a,b:b*np.eye(3)+(a-b)*np.outer(u,u)
    Hm=st(ax,palm,wide)@R; T[ix['hand_'+s]]=np.column_stack([Hm,W_-Hm@wr]); D0=un(Jp[k+6]-Jp[k+5])
    def chain(names,dirs,lens,wd,dp=0):
        p=Hm@(hd[ix[names[0]]]-wr)+W_+dp
        for n,u,l in zip(names,dirs,lens):
            i=ix[n]; b=tl[i]-hd[i]; M=st(u,l,wd)@rotab(R@b,u)@R; T[i]=np.column_stack([M,p-M@hd[i]]); p=p+M@b
        return p
    B0=Jp[k+5]; kn=np.array([Hm@(hd[ix[f'{f}_01_{s}']]-wr)+W_ for f in('pinky','ring','middle','index')]); dy=sd*B0[1]+.1*(kn[:,0]-B0[0])-.001-sd*kn[:,1]; dy[3]*=.5; L0=(kn[2]-W_)@ax; print(s,'knuckle shift mm',(dy*1e3).round(1))
    for f in('index','middle','ring','pinky'):
        nm_=[f'{f}_0{j}_{s}' for j in(1,2,3)]; dp=np.array([0,sd*dy[('pinky','ring','middle','index').index(f)],0]); p0=Hm@(hd[ix[nm_[0]]]-wr)+W_+dp; q_=R@(tl[ix[nm_[0]]]-hd[ix[nm_[0]]]); B1=Jp[k+6]; x1=p0[0]+np.clip(q_[0],-.006,.006)
        t1=np.array([x1,sd*(sd*B1[1]+.1*(x1-B1[0])-.002),B1[2]+{'index':.002,'middle':-.003,'ring':0,'pinky':.003}[f]]); d1=un(t1-p0); l1=np.linalg.norm(t1-p0)/np.linalg.norm(q_)     # second knuckle exactly on the game's second finger joint
        d2=un(D0); inw=np.array([0,-sd,0.]); inw=un(inw-d2*(inw@d2)); rot=lambda t:un(d2*np.cos(np.radians(t))+inw*np.sin(np.radians(t))+np.array([d1[0]*.5,0,0])); c={'index':(14,36),'middle':(14,38),'ring':(12,36),'pinky':(8,28)}[f]
        chain(nm_,[d1]+[rot(t) for t in c],(l1,.95,.90),.94,dp)
    nm_=[f'thumb_0{j}_{s}' for j in(1,2,3)]; p0=Hm@(hd[ix[nm_[0]]]-wr)+W_; tg=np.array([.101,sd*.481,-.143]); u=un(tg-p0); L_=sum(np.linalg.norm(tl[ix[n]]-hd[ix[n]]) for n in nm_); q=np.linalg.norm(tg-p0)/L_; chain(nm_,[un(u+[.22,0,.06]),u,un(u+[-.22,-sd*.06,-.04])],(q,q,q),.92)
    def warp(P):                                         # flatten the palm arch so every knuckle sits on the game's finger joint
        t=np.clip(((P-W_)@ax)/L0/.95,0,1); Q=P.copy(); Q[:,1]+=sd*np.interp(P[:,0],kn[:,0],dy)*t*t*(3-2*t); return Q
    return warp
def pose(d):
    r=np.load(f'{H}/bl/rig.npz'); nm=[str(n) for n in r['names']]; W=r['W'].astype(float); W/=np.maximum(W.sum(1,keepdims=True),1e-9); V=G(d['V'].astype(float)); hd=G(r['head']); ix={n:i for i,n in enumerate(nm)}
    ids,_,_,J,_=skel('tshirt'); Jp={b:J[i][3,:3].astype(float) for i,b in enumerate(ids)}; E=d['V'][d['g_joint-l-eye']].mean(0)[2]; off=.678-E
    zmap=lambda z:np.interp(z,[0,.965,1.10,1.25,1.441,1.50,1.58,1.644,3],[-.965,0,.130,.275,.449,.500,.573,1.644+off,3+off])
    trunk=V.copy(); trunk[:,2]=zmap(V[:,2]); nose=V[d['g_body']&(V[:,2]>1.6)][:,0].max(); fx=np.interp(V[:,2],[.9,1.1,1.45,1.60,1.66],[0,.0,-.004,.145-nose,.145-nose]); trunk[:,0]+=fx
    X=np.zeros_like(V); done=np.zeros(len(V)); T=np.zeros((len(nm),3,4)); info={}
    def seg(bone,a,b,A,B,twist=None,pin=None):
        """affine taking bone a->b to A->B, stretched along the bone only"""
        R=rotab(b-a,B-A); u=(b-a)/np.linalg.norm(b-a); k=np.linalg.norm(B-A)/np.linalg.norm(b-a); M=R@(np.eye(3)+(k-1)*np.outer(u,u)); return M,A-M@a
    for i,n in enumerate(nm): T[i]=np.hstack([np.eye(3),np.zeros((3,1))])
    tw={}
    for s,k in(('l',30),('r',20)):
        sh,el,wr=hd[ix['upperarm_'+s]],hd[ix['lowerarm_'+s]],hd[ix['hand_'+s]]; mid=hd[ix['middle_01_'+s]]; S_,E_,W_,F_=Jp[k+2],Jp[k+3],Jp[k+4],Jp[k+5]
        T[ix['upperarm_'+s]]=np.column_stack(seg('',sh,el,S_,E_)); M,t=seg('',el,wr,E_,W_); T[ix['lowerarm_'+s]]=np.column_stack([M,t])
        # hand: keep size, fingers along the bone, thumb to the front
        h=mid-wr; H_=F_-W_; R=rotab(h,H_); th=R@(hd[ix['thumb_02_'+s]]-wr); u=H_/np.linalg.norm(H_); p=th-u*(th@u); q=np.array([1,0,0.])-u*u[0]; an=np.arctan2(np.cross(p,q)@u,p@q); R=axang(u,an)@R
        p2=M@(hd[ix['thumb_02_'+s]]-wr); uu=(W_-E_)/np.linalg.norm(W_-E_); p2-=uu*(p2@uu); q2=R@(hd[ix['thumb_02_'+s]]-wr); q2-=uu*(q2@uu); tw[s]=(np.arctan2(np.cross(p2,q2)@uu,p2@q2),uu,E_,W_)
        for n in nm:
            if n.endswith('_'+s) and n.split('_')[0] in('hand','thumb','index','middle','ring','pinky'): T[ix[n]]=np.column_stack([R,W_-R@wr])
        info[s]=hand(s,k,R,wr,W_,hd,ix,np.array(r['tail']),Jp,T)
    print('forearm twist',{s:round(float(np.degrees(tw[s][0])),1) for s in tw})
    for s,k in(('l',40),('r',50)):
        a,b,c,e=[hd[ix[n+s]] for n in('thigh_','calf_','foot_','ball_')]; A,B,C,E_=[Jp[k+j] for j in(1,2,3,4)]
        T[ix['thigh_'+s]]=np.column_stack(seg('',a,b,A,B)); T[ix['calf_'+s]]=np.column_stack(seg('',b,c,B,C)); foot=np.column_stack([np.eye(3),C-c]); foot[2,3]=-1.044-V[d['g_body']][:,2].min(); T[ix['foot_'+s]]=T[ix['ball_'+s]]=foot
    tr={i for i,n in enumerate(nm) if n in('Root','pelvis','spine_01','spine_02','spine_03','neck_01','head') or n.startswith('clavicle')}
    for i,n in enumerate(nm):
        if i in tr: q=trunk
        else:
            q=V@T[i][:,:3].T+T[i][:,3]
            if n.startswith('hand_'): q=info[n[-1]](q)
            if n.startswith('lowerarm'):
                an,uu,E_,W_=tw[n[-1]]; s_=np.clip(((q-E_)@uu)/np.linalg.norm(W_-E_),0,1); c=q-E_; th=an*s_; q=E_+c*np.cos(th)[:,None]+np.cross(uu,c)*np.sin(th)[:,None]+np.outer((c@uu)*(1-np.cos(th)),uu)
        X+=W[:,i:i+1]*q
    WI=np.zeros((len(V),len(ids)))
    for i,n in enumerate(nm): WI[:,ids.index(MAP[n])]+=W[:,i]
    return X,WI,ids,Jp
if __name__=='__main__':
    d=dict(np.load(f'{H}/bl/human_final.npz')); X,WI,ids,Jp=pose(d); np.savez(f'{H}/bl/posed.npz',X=X,W=WI,ids=np.array(ids)); b=d['g_body']; print('size',X[b].min(0).round(3),X[b].max(0).round(3))
    f=d['F'][b[d['F']].all(1)]; tg=d['F'][d['g_helper-tights'][d['F']].all(1)]; print('tights tris',len(tg))
    def P(X,f,c,t=None):
        N=normals(X,f); m=np.unique(f); N=-N if (N[m]*(X[m]-X[m].mean(0))).sum(1).mean()<0 else N; return (X[:,[1,0,2]],N[:,[1,0,2]],np.zeros((len(X),2)),f,clay.flat(c))
    cjp=[part(geo(n),Image.new('RGBA',(4,4),(150,150,160,255))) for n in('head','tshirt','hands','jeans','sneaker')]
    c=(0,0,-.13); a=sheet([P(X,f,(200,152,124))],[(0,c,390),(40,c,390),(90,c,390),(180,c,390)],(450,760),None,None,None); q=sheet([P(X,tg,(120,110,170)),],[(0,c,390)],(450,760),None,None,None); r=sheet(cjp,[(0,c,390)],(450,760),None,None,None)
    o=Image.new('RGB',(2700,760)); o.paste(a,(0,0)); o.paste(q,(1800,0)); o.paste(r,(2250,0)); o.save(f'{H}/skin/body.png')
