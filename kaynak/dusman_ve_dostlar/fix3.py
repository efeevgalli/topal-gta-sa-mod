def ed(p,L):
    s=open(p,encoding='utf-8').read()
    for a,b in L: assert s.count(a)==1,(p,s.count(a),a); s=s.replace(a,b)
    open(p,'w',encoding='utf-8').write(s)
ed('maps.py',[("N=normals(V,g['tri']) if np.median(np.linalg.norm(N,axis=1))<.5 else N","N=normals(V,g['tri']) if np.isnan(N).any() or np.median(np.linalg.norm(N,axis=1))<.5 else N")])
ed('view.py',[("N=g['N'] if g['N'] is not None else","N=g['N'] if g['N'] is not None and not np.isnan(g['N']).any() else")])
ed('law.py',[("B=p.r((0,255,188,490),f=p.lum<110)","B=p.r((0,255,188,490),f=(p.lum<110)&~p.part('Rhand','Lhand','head')&~((p.wr>.33)&(p.lum>25)))"),("cx-28,280,cx+28,322)","cx-23,306,cx+23,340)")])
ed('gangs.py',[("40,152,94,206)","51,158,85,196)")])
