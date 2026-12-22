"""blender -b --python gor.py -- cams.json WxH scene.npz [more.npz]"""
import bpy,numpy as np,os,sys,math,json; from mathutils import Vector; H=os.path.dirname(os.path.abspath(__file__)); A=sys.argv[sys.argv.index('--')+1:]
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; S.render.engine='BLENDER_EEVEE'; S.render.resolution_x,S.render.resolution_y=[int(v) for v in A[1].split('x')]; S.view_settings.view_transform='Raw'; S.render.dither_intensity=0; S.eevee.taa_render_samples=24
w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; next(n for n in w.node_tree.nodes if n.type=='BACKGROUND').inputs[0].default_value=eval(os.environ.get('SKY','(.55,.70,.86,1)')); GAIN=float(os.environ.get('GAIN','1.35'))
AMB=float(os.environ.get("AMB",".18"))
TON=np.array(eval(os.environ.get('TON','(1,1,1)')))
for fn in A[2:]:
    z=np.load(H+'/'+fn)
    for i,f in enumerate(z['files']):
        P,U,C,M=z[f'P{i}'],z[f'U{i}'],z[f'K{i}'],z[f'M{i}']; n=len(P); me=bpy.data.meshes.new('m'); me.vertices.add(n*3); me.vertices.foreach_set('co',P.astype('f4').ravel()); me.loops.add(n*3); me.loops.foreach_set('vertex_index',np.arange(n*3)); me.polygons.add(n); me.polygons.foreach_set('loop_start',np.arange(n)*3); u=me.uv_layers.new(name='u'); q=U.reshape(-1,2).astype('f4').copy(); q[:,1]=1-q[:,1]; u.data.foreach_set('uv',q.ravel()); C=(C/255.).astype('f4').reshape(-1,4).copy(); C[:,:3]=C[:,:3] if 'raw' in z.files else np.minimum(1.15,(C[:,:3]*GAIN+AMB)*M[:3]/255.*TON); C[:,3]*=M[3]/255.; c=me.color_attributes.new('c','FLOAT_COLOR','CORNER'); c.data.foreach_set('color',C.ravel()); me.update()
        x=bpy.data.materials.new('m'); x.use_nodes=True; T=x.node_tree; T.nodes.clear(); J=T.links.new; o=T.nodes.new('ShaderNodeOutputMaterial'); e=T.nodes.new('ShaderNodeEmission'); a=T.nodes.new('ShaderNodeAttribute'); a.attribute_name='c'; al=M[4] or C[:,3].min()<.98
        if f:
            im=T.nodes.new('ShaderNodeTexImage'); im.image=bpy.data.images.load(f'{H}/{f}',check_existing=True); im.image.colorspace_settings.name='Non-Color'; im.image.alpha_mode='CHANNEL_PACKED'; v=T.nodes.new('ShaderNodeVectorMath'); v.operation='MULTIPLY'; J(im.outputs[0],v.inputs[0]); J(a.outputs['Color'],v.inputs[1]); J(v.outputs[0],e.inputs[0])
        else: J(a.outputs['Color'],e.inputs[0])
        if al:
            tr=T.nodes.new('ShaderNodeBsdfTransparent'); mx=T.nodes.new('ShaderNodeMixShader'); mu=T.nodes.new('ShaderNodeMath'); mu.operation='MULTIPLY'; J(a.outputs['Alpha'],mu.inputs[1]); mu.inputs[0].default_value=1
            if f: J(im.outputs[1],mu.inputs[0])
            J(mu.outputs[0],mx.inputs[0]); J(tr.outputs[0],mx.inputs[1]); J(e.outputs[0],mx.inputs[2]); J(mx.outputs[0],o.inputs[0]); x.surface_render_method='DITHERED'
        else: J(e.outputs[0],o.inputs[0])
        if M[4]==2:
            T.nodes.clear(); o=T.nodes.new('ShaderNodeOutputMaterial'); e=T.nodes.new('ShaderNodeEmission'); a=T.nodes.new('ShaderNodeAttribute'); a.attribute_name='c'; im=T.nodes.new('ShaderNodeTexImage'); im.image=bpy.data.images.load(f'{H}/{f}',check_existing=True); im.image.colorspace_settings.name='Non-Color'; v=T.nodes.new('ShaderNodeVectorMath'); v.operation='MULTIPLY'; J(im.outputs[0],v.inputs[0]); J(a.outputs['Color'],v.inputs[1]); J(v.outputs[0],e.inputs[0]); tr=T.nodes.new('ShaderNodeBsdfTransparent'); ad=T.nodes.new('ShaderNodeAddShader'); J(tr.outputs[0],ad.inputs[0]); J(e.outputs[0],ad.inputs[1]); J(ad.outputs[0],o.inputs[0]); x.surface_render_method='BLENDED'; x.use_backface_culling=False
        me.materials.append(x); ob=bpy.data.objects.new('m',me); S.collection.objects.link(ob)
        if os.environ.get('CULL') and fn!=A[2]: x.use_backface_culling=True
cam=bpy.data.objects.new('c',bpy.data.cameras.new('c')); S.collection.objects.link(cam); S.camera=cam; cam.data.clip_start=.05; cam.data.clip_end=600; L=json.load(open(H+'/'+A[0]))
for n,p,t,f in L: cam.location=p; cam.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler(); cam.data.angle=math.radians(f); S.render.filepath=f'{H}/rn/{n}.png'; bpy.ops.render.render(write_still=True)
