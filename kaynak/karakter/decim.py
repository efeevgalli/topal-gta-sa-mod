"""blender -b --python decim.py : lighter head and arms, uv + bone weights kept"""
import bpy,bmesh,numpy as np,os
H=os.path.dirname(os.path.abspath(__file__)); d=np.load(f'{H}/bl/prep.npz'); out={}
for n,ratio in(('head',.56),('arms',.50)):
    P,F,uv,W,N=[d[f'{n}_{k}'] for k in('P','F','uv','W','N')]
    # weld position duplicates so the mesh is closed over uv seams; uv lives per corner
    key=np.round(P,6); u,i0,inv=np.unique(key,axis=0,return_index=True,return_inverse=True); inv=inv.ravel(); G=inv[F]; ok=(G[:,0]!=G[:,1])&(G[:,1]!=G[:,2])&(G[:,0]!=G[:,2]); G=G[ok]; UVC=uv[F[ok]]; UV2=d['head_EUV' if n=='head' else 'arms_UVC'][ok]; FL=d['head_ear'][ok] if n=='head' else np.zeros(len(G),bool)
    me=bpy.data.meshes.new(n); me.from_pydata(P[i0].tolist(),[],G.tolist()); l=me.uv_layers.new(name='u'); assert len(me.polygons)==len(G)
    l.data.foreach_set('uv',UVC.reshape(-1).astype('f4')); l2=me.uv_layers.new(name='e'); l2.data.foreach_set('uv',UV2.reshape(-1).astype('f4')); me.materials.append(None); me.materials.append(None); me.polygons.foreach_set('material_index',FL.astype('i4')); ob=bpy.data.objects.new(n,me); bpy.context.collection.objects.link(ob)
    for b in range(W.shape[1]):
        w=W[i0,b]
        if w.max()>1e-3:
            g=ob.vertex_groups.new(name=f'b{b}'); [g.add([int(v)],float(w[v]),'REPLACE') for v in np.flatnonzero(w>1e-4)]
    q=P[i0]; imp=np.zeros(len(q))
    if n=='head': front=np.clip((q[:,0]-.075)/.02,0,1)*np.clip((.085-np.abs(q[:,1]))/.02,0,1); imp=1-front*np.clip((q[:,2]-.55)/.01,0,1)*np.clip((.72-q[:,2])/.02,0,1)
    else: imp=np.ones(len(q))
    if n=='head': imp=imp*(1-((np.abs(q[:,1])>.068)&(q[:,2]>.605)&(q[:,2]<.715)))
    g=ob.vertex_groups.new(name='dec'); [g.add([int(v)],float(max(imp[v],.02)),'REPLACE') for v in range(len(q))]
    m=ob.modifiers.new('d','DECIMATE'); m.ratio=ratio; m.vertex_group='dec'; m.vertex_group_factor=3 if n=='head' else 0; m.use_collapse_triangulate=True
    ev=ob.evaluated_get(bpy.context.evaluated_depsgraph_get()); e=ev.to_mesh(); e.calc_loop_triangles()
    V=np.zeros(len(e.vertices)*3,'f4'); e.vertices.foreach_get('co',V); T=np.array([t.vertices[:] for t in e.loop_triangles]); L=np.array([t.loops[:] for t in e.loop_triangles]); U=np.zeros(len(e.loops)*2,'f4'); e.uv_layers[0].data.foreach_get('uv',U); U=U.reshape(-1,2); U2=np.zeros(len(e.loops)*2,'f4'); e.uv_layers[1].data.foreach_get('uv',U2); U2=U2.reshape(-1,2); mi=np.array([p.material_index for p in e.polygons]); TF=mi[np.array([t.polygon_index for t in e.loop_triangles])]
    WW=np.zeros((len(e.vertices),W.shape[1])); nm={i:int(v.name[1:]) for i,v in enumerate(ob.vertex_groups) if v.name!='dec'}
    for v in e.vertices:
        for g_ in v.groups:
            if g_.group in nm: WW[v.index,nm[g_.group]]=g_.weight
    out.update({f'{n}_V':V.reshape(-1,3),f'{n}_F':T,f'{n}_UVC':U[L],f'{n}_UV2':U2[L],f'{n}_FL':TF,f'{n}_W':WW}); print('DEC',n,len(G),'->',len(T),'verts',len(e.vertices),'min wsum',WW.sum(1).min())
np.savez(f'{H}/bl/decim.npz',**out)
