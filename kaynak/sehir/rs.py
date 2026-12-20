"""blender -b --python rs.py -- mode  (probe: many small pictures, final: before and after)"""
import bpy,sys,os,json,numpy as np,math; from mathutils import Vector; H=os.path.dirname(os.path.abspath(__file__)); os.chdir(H)
A=sys.argv[sys.argv.index('--')+1:]; jobs=json.load(open(A[0])); W_,H_=A[1].split('x'); modes=A[2]
def load(n):
    bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; ids=[e.identifier for e in S.render.bl_rna.properties['engine'].enum_items]; S.render.engine='BLENDER_EEVEE' if 'BLENDER_EEVEE' in ids or 1 else ids[0]
    S.render.resolution_x,S.render.resolution_y=int(W_),int(H_); S.view_settings.view_transform='Raw'; S.display_settings.display_device='sRGB'; S.render.image_settings.file_format='PNG'; S.render.dither_intensity=0; S.eevee.taa_render_samples=8 if modes=='p' else 32; z=np.load(f'sc/{n}.npz'); mats=[]
    w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; N=w.node_tree.nodes; bg=next(q for q in N if q.type=='BACKGROUND'); tc=N.new('ShaderNodeTexCoord'); sp=N.new('ShaderNodeSeparateXYZ'); rp=N.new('ShaderNodeValToRGB'); L=w.node_tree.links.new; L(tc.outputs['Generated'],sp.inputs[0]); L(sp.outputs[2],rp.inputs[0]); L(rp.outputs[0],bg.inputs[0]); e=rp.color_ramp.elements; e[0].color=(.86,.80,.72,1); e[0].position=0.; e[1].color=(.36,.56,.80,1); e[1].position=.45
    cam=bpy.data.objects.new('c',bpy.data.cameras.new('c')); S.collection.objects.link(cam); S.camera=cam; cam.data.clip_end=700; cam.data.clip_start=.1
    for i,k in enumerate(z['keys']):
        a,b,al=str(k).split('|'); v=z[f'v{i}']; nt=len(v)//3; me=bpy.data.meshes.new(f'm{i}'); me.vertices.add(len(v)); me.vertices.foreach_set('co',v.ravel()); me.loops.add(len(v)); me.loops.foreach_set('vertex_index',np.arange(len(v))); me.polygons.add(nt); me.polygons.foreach_set('loop_start',np.arange(nt)*3); 
        u=me.uv_layers.new(name='u'); uv=z[f'u{i}'].copy(); uv[:,1]=1-uv[:,1]; u.data.foreach_set('uv',uv.ravel()); ca=me.color_attributes.new('c','FLOAT_COLOR','CORNER'); ca.data.foreach_set('color',z[f'c{i}'].ravel()); me.update(); me.validate()
        m=bpy.data.materials.new(f'm{i}'); m.use_nodes=True; T=m.node_tree; T.nodes.clear(); J=T.links.new; out=T.nodes.new('ShaderNodeOutputMaterial'); em=T.nodes.new('ShaderNodeEmission'); at=T.nodes.new('ShaderNodeAttribute'); at.attribute_name='c'; tn=None; 
        lit=T.nodes.new('ShaderNodeVectorMath'); lit.operation='MULTIPLY_ADD'; lit.inputs[1].default_value=(.92,.90,.86); lit.inputs[2].default_value=(.34,.33,.33); J(at.outputs['Color'],lit.inputs[0])
        if a: tn=T.nodes.new('ShaderNodeTexImage'); mx=T.nodes.new('ShaderNodeVectorMath'); mx.operation='MULTIPLY'; J(tn.outputs[0],mx.inputs[0]); J(lit.outputs[0],mx.inputs[1]); J(mx.outputs[0],em.inputs[0])
        else: J(lit.outputs[0],em.inputs[0])
        if al=='1':
            m.surface_render_method='BLENDED' if 0 else 'DITHERED'; tr=T.nodes.new('ShaderNodeBsdfTransparent'); ms=T.nodes.new('ShaderNodeMixShader'); J(tr.outputs[0],ms.inputs[1]); J(em.outputs[0],ms.inputs[2]); mu=T.nodes.new('ShaderNodeMath'); mu.operation='MULTIPLY'; J(at.outputs['Alpha'],mu.inputs[1]); 
            if tn: J(tn.outputs[1],mu.inputs[0])
            else: mu.inputs[0].default_value=1
            J(mu.outputs[0],ms.inputs[0]); J(ms.outputs[0],out.inputs[0])
        else: J(em.outputs[0],out.inputs[0])
        me.materials.append(m); ob=bpy.data.objects.new(f'o{i}',me); S.collection.objects.link(ob); mats.append((tn,a,b)); ob['al']=int(al)
    def tex(new):
        for tn,a,b in mats:
            if tn: im=bpy.data.images.load(H+'/'+(b if new else a),check_existing=True); im.colorspace_settings.name='Non-Color'; tn.image=im
    return S,cam,tex
def look(cam,p,t,fov): cam.location=p; cam.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler(); cam.data.angle=math.radians(fov)
by={}
for j in jobs: by.setdefault(j['scene'],[]).append(j)
for sc,L in by.items():
    S,cam,tex=load(sc); dg=bpy.context.evaluated_depsgraph_get()
    if modes=='p': tex(1)
    for j in L:
        if 'p' in j: p,t=j['p'],j['t']
        else:       # find an open place to stand in front of the panel
            c,n=Vector(j['c']),Vector(j['n']).normalized(); s=Vector((-n.y,n.x,0)); best=None
            for dist in j.get('d',(1.3,1.0,1.7,.75,2.2)):
                for a in j.get('a',(25,-25,0,40,-40,55,-55)):
                    d=(n*math.cos(math.radians(a))+s*math.sin(math.radians(a))); d.z=0; d.normalize(); D=max(6,dist*j['w']); p=c+d*D; hit,loc,*_=S.ray_cast(dg,Vector((p.x,p.y,c.z+1)),Vector((0,0,-1))); g=loc.z if hit else c.z-5; p.z=max(g+j.get('eye',1.9),c.z-D*.45); score=0
                    for du in(-.45,0,.45):
                        for dv in(-.3,.3): q=c+s*(du*j['w'])+Vector((0,0,dv*j['h']))+n*.15; r=(q-p); h,loc,*_=S.ray_cast(dg,p,r.normalized(),distance=r.length-.1); score+=not h
                    if best is None or score>best[0]: best=(score,p.copy(),a,D)
                    if score==6: break
                if best[0]==6: break
            p=best[1]; t=c+Vector((0,0,j.get('dz',0))); print('SPOT',j['name'],best[0],[round(v,1) for v in p],best[2],round(best[3],1))
        look(cam,p,t,j.get('fov',62))
        for m in (('n',) if modes=='p' else ('o','n')):
            tex(m=='n'); S.render.filepath=f'{H}/rn/{j["name"]}_{m}.png'; bpy.ops.render.render(write_still=True)
