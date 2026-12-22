import bpy,numpy as np,sys,os; H=os.path.dirname(os.path.abspath(__file__)); z=np.load(H+'/poz.npz'); o={}
def one(V,U,F,th,want):
    bpy.ops.wm.read_factory_settings(use_empty=True); used,F2=np.unique(F,return_inverse=True); F2=F2.reshape(-1,3); V2=V[used]; me=bpy.data.meshes.new('m'); me.from_pydata(V2.tolist(),[],F2.tolist()); u=me.uv_layers.new(name='u'); u.data.foreach_set('uv',U[F.ravel()].astype('f4').ravel()); ob=bpy.data.objects.new('o',me); bpy.context.scene.collection.objects.link(ob); bpy.context.view_layer.objects.active=ob; ob.select_set(True)
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.remove_doubles(threshold=th); bpy.ops.object.mode_set(mode='OBJECT')
    m=ob.modifiers.new('d','DECIMATE'); m.ratio=min(1.,max(.05,want/len(me.polygons))); bpy.ops.object.modifier_apply(modifier='d'); me=ob.data; me.calc_loop_triangles(); nt=len(me.loop_triangles); li=np.zeros(nt*3,'i4'); me.loop_triangles.foreach_get('loops',li); vi=np.zeros(nt*3,'i4'); me.loop_triangles.foreach_get('vertices',vi); co=np.zeros(len(me.vertices)*3,'f4'); me.vertices.foreach_get('co',co); uv=np.zeros(len(me.loops)*2,'f4'); me.uv_layers[0].data.foreach_get('uv',uv); nn=np.zeros(len(me.vertices)*3,'f4'); me.vertices.foreach_get('normal',nn)
    return co.reshape(-1,3)[vi].reshape(-1,3,3),uv.reshape(-1,2)[li].reshape(-1,3,2),nn.reshape(-1,3)[vi].reshape(-1,3,3)
WANT=dict(head=2700,shirt=1200,legs=800,arms=1900,hair=800); NM=[str(x) for x in z['names']]
def cap(V,F,keep):
    """the hair of the statue: one closed, smooth body instead of single locks"""
    bpy.ops.wm.read_factory_settings(use_empty=True); used,F2=np.unique(F,return_inverse=True); me=bpy.data.meshes.new('m'); me.from_pydata(V[used].tolist(),[],F2.reshape(-1,3).tolist()); ob=bpy.data.objects.new('o',me); bpy.context.scene.collection.objects.link(ob); bpy.context.view_layer.objects.active=ob; ob.select_set(True)
    m=ob.modifiers.new('s','SOLIDIFY'); m.thickness=.022; m.offset=0; m=ob.modifiers.new('r','REMESH'); m.mode='VOXEL'; m.voxel_size=.006; m=ob.modifiers.new('k','SMOOTH'); m.factor=.5; m.iterations=4; m=ob.modifiers.new('d','DECIMATE'); m.ratio=keep
    if keep>.1:
        t=bpy.data.textures.new('t','CLOUDS'); t.noise_scale=.028; t.noise_depth=1; m=ob.modifiers.new('w','DISPLACE'); m.texture=t; m.strength=.034; m.mid_level=.45; ob.modifiers.move(4,3)
    for q in('s','r','k','w','d') if keep>.1 else('s','r','k','d'): bpy.ops.object.modifier_apply(modifier=q)
    me=ob.data; me.calc_loop_triangles(); nt=len(me.loop_triangles); vi=np.zeros(nt*3,'i4'); me.loop_triangles.foreach_get('vertices',vi); co=np.zeros(len(me.vertices)*3,'f4'); me.vertices.foreach_get('co',co); nn=np.zeros(len(me.vertices)*3,'f4'); me.vertices.foreach_get('normal',nn); co=co.reshape(-1,3); lo,hi=co.min(0),co.max(0); w=(co-lo)/(hi-lo); uv=np.c_[(8+w[:,1]*240)/1024,(264+(1-w[:,2])*240)/512]; return co[vi].reshape(-1,3,3),uv[vi].reshape(-1,3,2),nn.reshape(-1,3)[vi].reshape(-1,3,3)
for n in sorted({k[:-2] for k in z.files if k.endswith('_V')}):
    V,U,F=z[n+'_V'],z[n+'_U'],z[n+'_F']; L=[]; k=0
    for s,c in zip(NM,z[n+'_R']):
        Q=F[k:k+c]; k+=c
        if s=='hair':        # the glasses are in this part too: they stay as they are
            gl=np.abs(U[Q]-[.1095,.9705]).max((1,2))<.004; H_=Q[~gl]
            if n=='heykel': a=cap(V,H_,.2)
            else:
                _,inv=np.unique(np.round(V,5),axis=0,return_inverse=True); T=inv.ravel()[H_]; lab=np.arange(inv.max()+1)
                while 1:
                    m=lab[T].min(1); new=lab.copy(); [np.minimum.at(new,T[:,q],m) for q in range(3)]
                    if (new==lab).all(): break
                    lab=new
                g=lab[T[:,0]]; u,ix,cn=np.unique(g,return_inverse=True,return_counts=True); keep=(cn>100)|(np.arange(len(u))%2==0); a=one(V,U,H_[keep[ix.ravel()]],.0002,9e9)
            b=one(V,U,Q[gl],.0002,9e9 if n=='heykel' else 420); q=[np.concatenate([a[i],b[i]]) for i in range(3)]; print('DEC glasses',gl.sum(),len(b[0]))
        else: q=one(V,U,Q,.0003,(4600 if s=='head' else 2400) if n=='heykel' else WANT[s])
        L.append(q); print('DEC part',n,s,c,len(q[0]))
    o[n+'_P'],o[n+'_T'],o[n+'_N']=[np.concatenate([q[i] for q in L]) for i in range(3)]; print('DEC',n,len(o[n+'_P']))
np.savez(H+'/poz_lo.npz',**o)
