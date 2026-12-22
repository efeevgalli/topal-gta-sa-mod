"""blender -b --python harf.py -- name : metal letters for the end of a mission, transparent background"""
import bpy,sys,math,os; from mathutils import Vector; H=os.path.dirname(os.path.abspath(__file__)); W=sys.argv[sys.argv.index('--')+1]
D={'mis_p':('MISSION',(980,250),'silver'),'passed':('PASSED',(1400,360),'gold'),'mis_f':('MISSION',(980,250),'steel'),'failed':('FAILED',(1400,360),'red')}
txt,(w,h),mat=D[W]
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; S.render.engine='CYCLES'; S.cycles.samples=48; S.cycles.use_denoising=True; S.render.film_transparent=True; S.render.resolution_x,S.render.resolution_y=w,h; S.view_settings.view_transform='Standard'; S.render.image_settings.color_mode='RGBA'
try:
    p=bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type='OPTIX'; p.get_devices(); [setattr(d,'use',True) for d in p.devices]; S.cycles.device='GPU'
except Exception as e: print('cpu',e)
wd=bpy.data.worlds.new('w'); S.world=wd; wd.use_nodes=True; t=wd.node_tree; bg=next(n for n in t.nodes if n.type=='BACKGROUND'); tc=t.nodes.new('ShaderNodeTexCoord'); sp=t.nodes.new('ShaderNodeSeparateXYZ'); cr=t.nodes.new('ShaderNodeValToRGB'); t.links.new(tc.outputs['Generated'],sp.inputs[0]); t.links.new(sp.outputs[2],cr.inputs[0]); t.links.new(cr.outputs[0],bg.inputs[0]); E=cr.color_ramp.elements
E[0].position=0; E[0].color=(.05,.02,.10,1); E[1].position=1; E[1].color=(1,.95,.9,1)
for q,c in((.42,(.10,.04,.22,1)),(.50,(.9,.8,1,1)),(.56,(.25,.2,.4,1)),(.75,(.5,.5,.7,1))): e=E.new(q); e.color=c
bg.inputs[1].default_value=.9
def M(n,base,metal,rough,ramp=None,emit=0):
    m=bpy.data.materials.new(n); m.use_nodes=True; T=m.node_tree; b=next(x for x in T.nodes if x.type=='BSDF_PRINCIPLED'); b.inputs['Metallic'].default_value=metal; b.inputs['Roughness'].default_value=rough; b.inputs['Base Color'].default_value=(*base,1)
    if ramp:
        c=T.nodes.new('ShaderNodeTexCoord'); s=T.nodes.new('ShaderNodeSeparateXYZ'); r=T.nodes.new('ShaderNodeValToRGB'); T.links.new(c.outputs['Generated'],s.inputs[0]); T.links.new(s.outputs[1],r.inputs[0]); e=r.color_ramp.elements; e[0].position,e[0].color=ramp[0][0],(*ramp[0][1],1); e[1].position,e[1].color=ramp[-1][0],(*ramp[-1][1],1)
        for q,k in ramp[1:-1]: z=e.new(q); z.color=(*k,1)
        T.links.new(r.outputs[0],b.inputs['Base Color'])
        if emit: T.links.new(r.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=emit
        nz=T.nodes.new('ShaderNodeTexNoise'); mp=T.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(2,60,1); T.links.new(c.outputs['Object'],mp.inputs[0]); T.links.new(mp.outputs[0],nz.inputs[0]); bu=T.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=.10; T.links.new(nz.outputs[0],bu.inputs['Height']); T.links.new(bu.outputs[0],b.inputs['Normal'])
    return m
F={'silver':([(0,(.45,.40,.75)),(.42,(.85,.85,1)),(.5,(1,1,1)),(1,(.80,.95,1))],(1,1,1),(.20,.03,.42),.12),'gold':([(0,(.95,.30,.02)),(.40,(1,.60,.06)),(.52,(1,.90,.45)),(.56,(1,.70,.14)),(1,(1,.86,.40))],(1,.86,.45),(.16,.02,.36),.14),'steel':([(0,(.16,.15,.20)),(.45,(.45,.44,.50)),(1,(.70,.68,.74))],(.75,.72,.78),(.06,.02,.05),.05),'red':([(0,(.22,.0,.01)),(.45,(.75,.03,.04)),(.55,(1,.16,.12)),(1,(.80,.05,.05))],(1,.42,.36),(.05,.01,.02),.12)}[mat]
cu=bpy.data.curves.new('t','FONT'); cu.body=txt; cu.font=bpy.data.fonts.load('C:/Windows/Fonts/impact.ttf'); cu.shear=.16; cu.extrude=.13; cu.bevel_depth=.022; cu.bevel_resolution=3; cu.space_character=1.06; cu.align_x='CENTER'; cu.align_y='CENTER'; cu.resolution_u=16
ob=bpy.data.objects.new('t',cu); S.collection.objects.link(ob); bpy.context.view_layer.objects.active=ob; ob.select_set(True); bpy.ops.object.convert(target='MESH'); me=bpy.context.object.data; ob=bpy.context.object
me.materials.clear(); [me.materials.append(m) for m in(M('f',(1,1,1),.85,.27,F[0],F[3]),M('b',F[1],1,.16),M('s',F[2],.5,.35))]
for p in me.polygons: p.material_index=0 if p.normal.z>.995 else 2 if abs(p.normal.z)<.05 else 1; p.use_smooth=p.material_index==1
ob.rotation_euler=(math.radians(-13),math.radians(9),0); bpy.context.view_layer.update(); V=[ob.matrix_world@v.co for v in me.vertices]; x0,x1,y0,y1=min(v.x for v in V),max(v.x for v in V),min(v.y for v in V),max(v.y for v in V)
def lamp(pos,c,e,s): l=bpy.data.lights.new('l','AREA'); l.energy=e; l.color=c; l.size=s; o=bpy.data.objects.new('l',l); o.location=pos; o.rotation_euler=(Vector((0,0,0))-Vector(pos)).to_track_quat('-Z','Y').to_euler(); S.collection.objects.link(o)
lamp((-1.5,3,4),(1,.96,.9),95,2.5); lamp((-4,-1.5,2),(.25,.85,1) if mat in('silver','gold') else (.5,.5,.7),85,1.5); lamp((4,-1.5,1.5),(.7,.25,1) if mat in('silver','gold') else (1,.2,.15),105,1.5)
c=bpy.data.cameras.new('c'); c.type='ORTHO'; C=bpy.data.objects.new('c',c); S.collection.objects.link(C); S.camera=C; C.location=((x0+x1)/2,(y0+y1)/2,10); a=w/h; c.ortho_scale=max((x1-x0)*1.02,(y1-y0)*1.04*a); S.render.filepath=f'{H}/{W}.png'; bpy.ops.render.render(write_still=True); print('done',W,round((x1-x0)/(y1-y0),3))
