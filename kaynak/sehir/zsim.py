"""share of an ad's surface where a coarse 16 bit depth buffer cannot tell ad and backing board apart, before and after"""
import io,contextlib,numpy as np
with contextlib.redirect_stdout(io.StringIO()):
    from place import *; from idx import rd,toc
tc=toc(); near,far=.3,1500.
def planes(b,tex):
    fr,P=C.dff(b); out=[]
    for f,g in P:
        M=fr[f][1]; V=(np.c_[g['V'],np.ones(len(g['V']))]@M)[:,:3] if fr[f][2]>=0 else g['V']
        for t,mt in zip(g['tri'],g['mat']):
            n=np.cross(V[t[1]]-V[t[0]],V[t[2]]-V[t[0]]); a=np.linalg.norm(n)/2
            if a>30 and abs(n[2])/a/2<.2 and g['mats'][mt][1].lower()==tex: out.append(V[t])
    return out
step=lambda z:z*z*(far-near)/(far*near)/65535
def hit(o,d,T):      # nearest distance along the rays
    best=np.full(len(d),np.inf)
    for P in T:
        e1,e2=P[1]-P[0],P[2]-P[0]; h=np.cross(d,e2); a=h@e1; a=np.where(abs(a)<1e-9,1e-9,a); s=o-P[0]; u=(h@s)/a; q=np.cross(s,e1); v=(d@q)/a; t=(e2@q)/a
        ok=(u>=-1e-3)&(v>=-1e-3)&(u+v<=1.001)&(t>0); best=np.where(ok&(t<best),t,best)
    return best
for hd,lod,bt in(('billbd1','lodlbd1','bboardback'),('billbd2','lodlbd2','bboardback'),('billbd3','lodlbd3','bboardback')):
    src=rd(hd+'.dff',tc); back=planes(src,bt); A=[]   # the ad stands 12 cm in front of the painted back
    for P in back:
        n=-np.cross(P[1]-P[0],P[2]-P[0]); n/=np.linalg.norm(n)
        if hd!='billbd2' or n[0]<0: A.append(P+n*.12)
    Q=np.concatenate(A); c=(Q.min(0)+Q.max(0))/2; n=-np.cross(back[0][1]-back[0][0],back[0][2]-back[0][0]); n=np.array([-1.,0,0])
    rng=np.random.default_rng(1); w=rng.random((3000,2)); w=np.where(w.sum(1,keepdims=True)>1,1-w,w); pts=np.concatenate([P[0]+w[:,:1]*(P[1]-P[0])+w[:,1:]*(P[2]-P[0]) for P in A])
    for m,tex,ds in((lod,'billblod',(110,150,200,250)),(hd,'bbback',(60,100,150))):
        old,new=planes(rd(m+'.dff',tc),tex),planes(open(f'outd/{m}.dff','rb').read(),tex); r=[]
        for D_ in ds:
            s=[]
            for T in(old,new):
                k=[]
                for an in(0,30,60):
                    an=np.radians(an); o=c+D_*np.array([-np.cos(an),np.sin(an),0])-[0,0,15]; d=pts-o; z=np.linalg.norm(d,axis=1); t=hit(o,d/z[:,None],T); k.append(((t-z)<step(z)).mean())
                s.append(round(100*float(np.mean(k))))
            r.append(f'{D_}m: {s[0]}% -> {s[1]}%')
        print(m,' | '.join(r))
