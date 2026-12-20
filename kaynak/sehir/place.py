"""where a texture really is: panels (centre, normal, width, height, uv box) of one texture on placed objects"""
import pickle,numpy as np,sys,io,contextlib; sys.path[:0]=['..','../ui']
with contextlib.redirect_stdout(io.StringIO()): import common as C
from idx import toc,rd
D=pickle.load(open('idx.pkl','rb')); E,sc,who,I=pickle.load(open('near.pkl','rb')); tc=toc(); _m={}
def model(m):
    if m not in _m:
        fr,P=C.dff(rd(m+'.dff',tc)); out=[]
        for f,g in P: M=fr[f][1] if len(P)>1 or True else np.eye(4); V=np.c_[g['V'],np.ones(len(g['V']))]@M; out.append((V[:,:3] if fr[f][2]>=0 else g['V'],g))
        _m[m]=out
    return _m[m]
def rot(q): x,y,z,w=q; w=-w; return np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])
def panels(tex,js=None,amin=.4):
    out=[]
    for m,j in (E[tex][1] if js is None else js):
        r=I[j]; R=rot(r[5:9]); t=np.array(r[2:5])
        for V,g in model(m):
            ids=[i for i,x in enumerate(g['mats']) if x[1].lower()==tex]; T=g['tri'][np.isin(g['mat'],ids)]
            if not len(T): continue
            W=V@R.T+t; n=np.cross(W[T[:,1]]-W[T[:,0]],W[T[:,2]]-W[T[:,0]]); a=np.linalg.norm(n,axis=1)/2; ok=a>1e-4; T,n,a=T[ok],n[ok],a[ok]; n=n/np.linalg.norm(n,axis=1,keepdims=True)
            key={}
            for k in range(len(T)): key.setdefault((tuple(np.round(n[k],1)+0.),round(float(W[T[k,0]]@n[k]),1)),[]).append(k)
            for ks in key.values():
                P=W[T[ks]].reshape(-1,3); u=g['uv'][T[ks]].reshape(-1,2); A=a[ks].sum(); N=(n[ks]*a[ks][:,None]).sum(0); N/=np.linalg.norm(N); h=np.cross([0,0,1],N); 
                if np.linalg.norm(h)<.2 or A<amin: continue
                h/=np.linalg.norm(h); w=np.ptp(P@h); H=np.ptp(P[:,2]); c=(P.min(0)+P.max(0))/2
                B=np.c_[P@h,P[:,2],np.ones(len(P))]; su=np.linalg.lstsq(B,u,rcond=None)[0]   # uv per metre
                out.append(dict(m=m,j=j,c=c,n=N,w=w,h=H,A=A,uv=(u.min(0),u.max(0)),asp=abs(su[1,1])/max(abs(su[0,0]),1e-6),flip=su[0,0]<0,sc=int(sc[j])))
    return sorted(out,key=lambda p:-p['sc']*1000-p['A'])
if __name__=='__main__':
    import os
    for f in sorted(os.listdir('orig')):
        n=f[:-4]
        try: L=[p for p in panels(n) if 0<p['c'][0]<3000 and -2800<p['c'][1]<-700]
        except Exception as e: print(n,'ERR',e); continue
        if not L: print(n,'- no LS panel'); continue
        print(n,len(L),' | '.join(f"{p['m']} sc{p['sc']} {p['w']:.1f}x{p['h']:.1f}m asp{p['asp']:.2f} uv{p['uv'][0].round(2).tolist()}-{p['uv'][1].round(2).tolist()} at{p['c'].round(0).astype(int).tolist()}{' MIR' if p['flip'] else ''}" for p in L[:3]))
