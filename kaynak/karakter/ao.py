"""blender -b --python ao.py : short-range ambient occlusion per body vertex (ears and hands)"""
import bpy,numpy as np,os
from mathutils.bvhtree import BVHTree
from mathutils import Vector
H=os.path.dirname(os.path.abspath(__file__)); d=np.load(f'{H}/bl/aoin.npz'); V,F,N,I=d['V'],d['F'],d['N'],d['I']; t=BVHTree.FromPolygons([Vector(v) for v in V],[tuple(int(i) for i in f) for f in F]); r=np.random.default_rng(1); D=r.normal(size=(160,3)); D/=np.linalg.norm(D,axis=1,keepdims=True); o=np.ones(len(V))
for i in I:
    n=N[i]; p=Vector(V[i]+n*.0007); a=b=0
    for k in D:
        c=k@n
        if c<=.05: continue
        h=t.ray_cast(p,Vector(k),float(d['R'][i])); b+=c
        if h[0] is not None: a+=c*(1-.5*h[3]/d['R'][i])
    o[i]=1-a/b
np.savez(f'{H}/bl/ao.npz',ao=o); print('AO',len(I),o[I].min(),o[I].mean())
