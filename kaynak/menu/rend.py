"""blender -b --python rend.py -- name...  : albedo, light, normal, depth, id passes"""
import bpy,sys,os,numpy as np,math
from mathutils import Vector
H=os.path.dirname(os.path.abspath(__file__)); RX,RY=3840,2160
def scene(n):
    bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; z=np.load(f'{H}/sc/{n}.npz'); L=z['L']; c=z['cam']; mats=[]
    S.render.engine=next(e for e in('BLENDER_EEVEE','BLENDER_EEVEE_NEXT') if e in [i.identifier for i in S.render.bl_rna.properties['engine'].enum_items] or True); S.render.resolution_x,S.render.resolution_y=RX,RY; S.render.film_transparent=True; S.render.dither_intensity=0; S.view_settings.view_transform='Raw'; S.render.image_settings.file_format='PNG'; S.render.image_settings.color_mode='RGBA'
    w=bpy.data.worlds.new('w'); S.world=w; cam=bpy.data.objects.new('c',bpy.data.cameras.new('c')); S.collection.objects.link(cam); S.camera=cam; cam.location=c[:3]; d=Vector(c[3:6])-Vector(c[:3]); cam.rotation_euler=d.to_track_quat('-Z','Y').to_euler(); cam.data.sensor_width=36; cam.data.angle=math.radians(c[6]*16/9); cam.data.clip_start=.05; cam.data.clip_end=200
    sun=bpy.data.objects.new('s',bpy.data.lights.new('s','SUN')); S.collection.objects.link(sun); sun.data.energy=math.pi; sun.data.angle=.004; sun.rotation_euler=Vector(c[7:10]).to_track_quat('Z','Y').to_euler(); dist=d.length
    def material(k,rgb,tex,g,kind):
        m=bpy.data.materials.new(f'm{k}'); m.use_nodes=True; m.use_backface_culling=False; T=m.node_tree; N=T.nodes; N.clear(); out=N.new('ShaderNodeOutputMaterial'); J=T.links.new; o={}
        e=N.new('ShaderNodeEmission'); col=[v/255 for v in rgb]+[1]
        if tex is not None:
            im=bpy.data.images.new(f'i{k}',tex.shape[1],tex.shape[0],alpha=True); im.colorspace_settings.name='Non-Color'; im.pixels.foreach_set((tex[::-1].astype('f4')/255).ravel()); im.update(); t=N.new('ShaderNodeTexImage'); t.image=im; x=N.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.inputs[0].default_value=1; J(t.outputs[0],x.inputs[6]); x.inputs[7].default_value=col; J(x.outputs[2],e.inputs[0])
        else: e.inputs[0].default_value=col
        o['alb']=e; f=N.new('ShaderNodeBsdfDiffuse'); f.inputs[0].default_value=(1,1,1,1); o['lit']=f
        ge=N.new('ShaderNodeNewGeometry'); vt=N.new('ShaderNodeVectorTransform'); vt.vector_type='NORMAL'; vt.convert_from='WORLD'; vt.convert_to='CAMERA'; J(ge.outputs['Normal'],vt.inputs[0]); ma=N.new('ShaderNodeVectorMath'); ma.operation='MULTIPLY_ADD'; ma.inputs[1].default_value=(.5,)*3; ma.inputs[2].default_value=(.5,)*3; J(vt.outputs[0],ma.inputs[0]); e2=N.new('ShaderNodeEmission'); J(ma.outputs[0],e2.inputs[0]); o['nor']=e2
        cd=N.new('ShaderNodeCameraData'); mu=N.new('ShaderNodeMath'); mu.operation='MULTIPLY'; mu.inputs[1].default_value=1/(3*dist); J(cd.outputs['View Z Depth'],mu.inputs[0]); e3=N.new('ShaderNodeEmission'); J(mu.outputs[0],e3.inputs[0]); o['dep']=e3
        e4=N.new('ShaderNodeEmission'); e4.inputs[0].default_value=((g+1)/32,(k%250+1)/255,{'topal':.2,'gun':.4,'body':.6,'part':.7,'lamp':.8,'glass':.9,'ground':1.}.get(kind,.5),1); o['id']=e4; mats.append((m,out,o)); return m
    for k,(g,kind,nm,r,gg,b) in enumerate(L):
        V,F,uv=z[f'V{k}'],z[f'tri{k}'],z[f'uv{k}']; F=F[(F[:,0]!=F[:,1])&(F[:,1]!=F[:,2])&(F[:,0]!=F[:,2])]; me=bpy.data.meshes.new(nm); me.from_pydata(V.tolist(),[],F.tolist()); u=me.uv_layers.new(); u.data.foreach_set('uv',np.c_[uv[F.ravel(),0],1-uv[F.ravel(),1]].astype('f4').ravel()); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); me.materials.append(material(k,(int(r),int(gg),int(b)),z[f'x{k}'] if f'x{k}' in z else None,int(g),kind)); ob=bpy.data.objects.new(nm,me); S.collection.objects.link(ob)
        import bmesh; bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5); used=[v for v in bm.verts if not v.link_faces]; bmesh.ops.delete(bm,geom=used,context='VERTS'); bm.to_mesh(me); bm.free()
        if kind=='topal' and nm in('shirt','legs','arms','head'): s=ob.modifiers.new('s','SUBSURF'); s.levels=s.render_levels=2 if nm!='head' else 1
        elif nm.startswith('wheel') or nm=='round': s=ob.modifiers.new('s','SUBSURF'); s.levels=s.render_levels=2; t=ob.modifiers.new('e','EDGE_SPLIT'); t.split_angle=math.radians(40)
        elif kind!='topal': s=ob.modifiers.new('e','EDGE_SPLIT'); s.split_angle=math.radians(38)
        if kind=='glass': ob['glass']=1
    if c[10]:
        me=bpy.data.meshes.new('g'); q=60; me.from_pydata([(-q,-q,0),(q,-q,0),(q,q,0),(-q,q,0)],[],[(0,1,2,3)]); me.uv_layers.new(); me.materials.append(material(249,(255,255,255),None,30,'ground')); S.collection.objects.link(bpy.data.objects.new('g',me))
    glass=[o for o in bpy.data.objects if o.get('glass')]
    for p in('alb','lit','nor','dep','id'):
        for m,out,o in mats: m.node_tree.links.new(o[p].outputs[0],out.inputs[0])
        S.eevee.taa_render_samples=24 if p=='lit' else 1; S.render.filter_size=1.5 if p in('lit',) else .01; S.render.image_settings.color_depth='16' if p in('nor','dep') else '8'; S.render.filepath=f'{H}/rn/{n}_{p}.png'; bpy.ops.render.render(write_still=True)
    print('RENDERED',n)
for n in sys.argv[sys.argv.index('--')+1:]: scene(n)
