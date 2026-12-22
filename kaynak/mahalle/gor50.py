"""blender -b --python gor.py -- cams.json WxH scene.npz [more.npz]"""
import bpy,numpy as np,os,sys,math,json; from mathutils import Vector; H=os.path.dirname(os.path.abspath(__file__)); A=sys.argv[sys.argv.index('--')+1:]
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; S.render.engine='BLENDER_EEVEE'; S.render.resolution_x,S.render.resolution_y=[int(v) for v in A[1].split('x')]; S.view_settings.view_transform='Raw'; S.render.dither_intensity=0; S.eevee.taa_render_samples=8
w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; next(n for n in w.node_tree.nodes if n.type=='BACKGROUND').inputs[0].default_value=eval(os.environ.get('SKY','(.55,.70,.86,1)')); GAIN=float(os.environ.get('GAIN','1.35'))
AMB=float(os.environ.get("AMB",".18"))
CAM={'y%02d'%a['i']:a['cams'] for a in json.load(open(H+'/'+A[0]))}
def yukle(fn):
    z=np.load(H+'/'+fn)
    for i,f in enumerate(z['files']):
        P,U,C,M=z[f'P{i}'],z[f'U{i}'],z[f'K{i}'],z[f'M{i}']; n=len(P); me=bpy.data.meshes.new('m'); me.vertices.add(n*3); me.vertices.foreach_set('co',P.astype('f4').ravel()); me.loops.add(n*3); me.loops.foreach_set('vertex_index',np.arange(n*3)); me.polygons.add(n); me.polygons.foreach_set('loop_start',np.arange(n)*3); u=me.uv_layers.new(name='u'); q=U.reshape(-1,2).astype('f4').copy(); q[:,1]=1-q[:,1]; u.data.foreach_set('uv',q.ravel()); C=(C/255.).astype('f4').reshape(-1,4).copy(); C[:,:3]=np.minimum(1.15,(C[:,:3]*GAIN+AMB)*M[:3]/255.); C[:,3]*=M[3]/255.; c=me.color_attributes.new('c','FLOAT_COLOR','CORNER'); c.data.foreach_set('color',C.ravel()); me.update()
        x=bpy.data.materials.new('m'); x.use_nodes=True; T=x.node_tree; T.nodes.clear(); J=T.links.new; o=T.nodes.new('ShaderNodeOutputMaterial'); e=T.nodes.new('ShaderNodeEmission'); a=T.nodes.new('ShaderNodeAttribute'); a.attribute_name='c'; al=M[4] or C[:,3].min()<.98
        if f:
            im=T.nodes.new('ShaderNodeTexImage'); im.image=bpy.data.images.load(f'{H}/{f}',check_existing=True); im.image.colorspace_settings.name='Non-Color'; im.image.alpha_mode='CHANNEL_PACKED'; v=T.nodes.new('ShaderNodeVectorMath'); v.operation='MULTIPLY'; J(im.outputs[0],v.inputs[0]); J(a.outputs['Color'],v.inputs[1]); J(v.outputs[0],e.inputs[0])
        else: J(a.outputs['Color'],e.inputs[0])
        if al:
            tr=T.nodes.new('ShaderNodeBsdfTransparent'); mx=T.nodes.new('ShaderNodeMixShader'); mu=T.nodes.new('ShaderNodeMath'); mu.operation='MULTIPLY'; J(a.outputs['Alpha'],mu.inputs[1]); mu.inputs[0].default_value=1
            if f: J(im.outputs[1],mu.inputs[0])
            J(mu.outputs[0],mx.inputs[0]); J(tr.outputs[0],mx.inputs[1]); J(e.outputs[0],mx.inputs[2]); J(mx.outputs[0],o.inputs[0]); x.surface_render_method='DITHERED'
        else: J(e.outputs[0],o.inputs[0])
        me.materials.append(x); ob=bpy.data.objects.new('m',me); S.collection.objects.link(ob)
        if os.environ.get('CULL') and False: x.use_backface_culling=True

import glob
for fn in A[2:]:
    for o in list(bpy.data.objects): bpy.data.objects.remove(o)
    for c in(bpy.data.meshes,bpy.data.materials,bpy.data.images):
        for b in list(c): c.remove(b)
    yukle(fn+'.npz'); cam=bpy.data.objects.new('c',bpy.data.cameras.new('c')); S.collection.objects.link(cam); S.camera=cam; cam.data.clip_start=.05; cam.data.clip_end=600
    for n,p,t,f in CAM[fn]: cam.location=p; cam.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler(); cam.data.angle=math.radians(f); S.render.filepath=f'{H}/yr/{n}.png'; bpy.ops.render.render(write_still=True)
