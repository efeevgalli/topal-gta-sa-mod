from ag import ask; import numpy as np
hit=lambda S,ob=1:ask(S,ob)==0
y,z=-1707.5,1014.8
xs=np.arange(2494.30,2494.90,.01); r=hit([(x,y,z,x+.01,y,z) for x in xs]); print('crossed at x',xs[r].round(2),'without objects',xs[hit([(x,y,z,x+.01,y,z) for x in xs],0)].round(2))
X=xs[r]; c=float(X.mean()) if len(X) else 2494.55; a,b=c-.06,c+.06
for nm,V,f in (('y',np.arange(-1760,-1640,.5),lambda v:(a,v,z,b,v,z)),('z at y -1707.5',np.arange(990,1060,.25),lambda v:(a,y,v,b,y,v)),('z low',np.arange(-20,990,5.),lambda v:(a,y,v,b,y,v)),('z high',np.arange(1060,1500,5.),lambda v:(a,y,v,b,y,v))):
    q=hit([f(v) for v in V]); w=V[q]; print(nm,'solid from',w.min() if len(w) else None,'to',w.max() if len(w) else None,'cells',q.sum(),'of',len(V))
for v in (-1750.,-1700.,-1660.): r=hit([(x,v,z,x+.01,v,z) for x in xs]); print('at y',v,'x',xs[r].round(2))
