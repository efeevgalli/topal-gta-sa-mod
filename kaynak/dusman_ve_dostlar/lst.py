import pickle,numpy as np; from maps import maps
for m in 'fam1 fam2 fam3 sweet cesar kendl ogloc maddogg bb bbthin emmet wuzimu triada triadb triboss zero truth torino paul maccer rose dwayne jethro cat suzie'.split():
    q=maps(m); l=q['lab']; c=q['cov']; o=[]
    for k in range(l.max()+1):
        a=(l==k)&c; n=a.sum()
        if n<l.size*.002: continue
        y,x=np.nonzero(a); u,t=np.unique(q['prt'][a],return_counts=True); i=np.argsort(-t)[:3]; ny=q['nr'][...,1][a]
        o.append(f"{k}[{x.min()*256//q['w']},{y.min()*512//q['h']},{x.max()*256//q['w']},{y.max()*512//q['h']}] {'/'.join(u[i])} F{(ny>.2).mean():.1f}B{(ny<-.2).mean():.1f} z{q['pos'][...,2][a].min():.2f}-{q['pos'][...,2][a].max():.2f} m{(q['mir'][a]>.04).mean():.1f}")
    print(m,' | '.join(o))
