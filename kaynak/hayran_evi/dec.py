import bpy,numpy as np,sys,os; H=os.path.dirname(os.path.abspath(__file__)); z=np.load(H+'/poz.npz'); o={}
def one(V,U,F,th,want):
    bpy.ops.wm.read_factory_settings(use_empty=True); used,F2=np.unique(F,return_inverse=True); F2=F2.reshape(-1,3); V2=V[used]; me=bpy.data.meshes.new('m'); me.from_pydata(V2.tolist(),[],F2.tolist()); u=me.uv_layers.new(name='u'); u.data.foreach_set('uv',U[F.ravel()].astype('f4').ravel()); ob=bpy.data.objects.new('o',me); bpy.context.scene.collection.objects.link(ob); bpy.context.view_layer.objects.active=ob; ob.select_set(True)
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.remove_doubles(threshold=th); bpy.ops.object.mode_set(mode='OBJECT')
    m=ob.modifiers.new('d','DECIMATE'); m.ratio=min(1,max(.15,want/len(me.polygons))); bpy.ops.object.modifier_apply(modifier='d'); me=ob.data; me.calc_loop_triangles(); nt=len(me.loop_triangles); li=np.zeros(nt*3,'i4'); me.loop_triangles.foreach_get('loops',li); vi=np.zeros(nt*3,'i4'); me.loop_triangles.foreach_get('vertices',vi); co=np.zeros(len(me.vertices)*3,'f4'); me.vertices.foreach_get('co',co); uv=np.zeros(len(me.loops)*2,'f4'); me.uv_layers[0].data.foreach_get('uv',uv); nn=np.zeros(len(me.vertices)*3,'f4'); me.vertices.foreach_get('normal',nn)
    return co.reshape(-1,3)[vi].reshape(-1,3,3),uv.reshape(-1,2)[li].reshape(-1,3,2),nn.reshape(-1,3)[vi].reshape(-1,3,3)
for n in sorted({k[:-2] for k in z.files}):
    V,U,F=z[n+'_V'],z[n+'_U'],z[n+'_F']
    if n!='heykel': r=one(V,U,F,.03,900)
    else:
        L=[]; k=0
        for c in z['heykel_R']:
            q=one(V,U,F[k:k+c],.0006,1100); L.append(q); k+=c; print('DEC part',c,len(q[0]))
        r=[np.concatenate([q[i] for q in L]) for i in range(3)]
    o[n+'_P'],o[n+'_T'],o[n+'_N']=r; print('DEC',n,len(r[0]))
np.savez(H+'/poz_lo.npz',**o)
