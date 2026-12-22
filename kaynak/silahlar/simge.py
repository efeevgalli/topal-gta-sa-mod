# -*- coding: utf-8 -*-
"""blender -b --python simge.py -- name...   side pictures with a clear background: rn/ic_<name>.png"""
import sys,os,math; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bpy,numpy as np; H=os.path.dirname(os.path.abspath(__file__))
MELEE='golfclub nitestick knifecur bat shovel poolcue katana gun_dildo1 gun_dildo2 gun_vibe1 gun_vibe2 flowera gun_cane'.split()
for n in sys.argv[sys.argv.index('--')+1:]:
    bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; d=np.load(f'{H}/npz/{n}.npz'); P=d['P'].reshape(-1,3).astype('f8'); 
    if n=='missile': P=P[:,[1,0,2]]*(1,-1,1)
    if n in('shovel','golfclub','gun_dildo2','camera','nvgoggles','irgoggles'):      # turned so that the front shows
        a=math.radians({'shovel':118,'golfclub':-62,'gun_dildo2':125,'camera':-52,'nvgoggles':150,'irgoggles':150}[n]); c,s=math.cos(a),math.sin(a); P=np.c_[P[:,0]*c-P[:,1]*s,P[:,0]*s+P[:,1]*c,P[:,2]]
    if n=='bomb': c,s=math.cos(math.radians(32)),math.sin(math.radians(32)); P=np.c_[P[:,0],P[:,1]*c-P[:,2]*-s,P[:,1]*-s+P[:,2]*c]
    if n in MELEE: P=np.c_[P[:,2],P[:,1],-P[:,0]]
    if 'goggles' not in n and n not in('camera','grenade','satchel','gun_para','jetpack'): P=P*(-1,-1,1)          # muzzle to the left like the game's own icons
    lo,hi=P.min(0),P.max(0); P-=(lo+hi)/2; me=bpy.data.meshes.new(n); k=len(P)//3; me.from_pydata(P.tolist(),[],np.arange(k*3).reshape(-1,3).tolist()); u=me.uv_layers.new(); uv=d['U'].reshape(-1,2).copy(); uv[:,1]=1-uv[:,1]; u.data.foreach_set('uv',uv.ravel().astype('f4')); ob=bpy.data.objects.new(n,me); S.collection.objects.link(ob)
    t=(d['tex']/255.)**.8; h,w=t.shape[:2]; im=bpy.data.images.new(n,w,h); im.colorspace_settings.name='Non-Color'; a=np.ones((h,w,4),'f4'); a[...,:3]=t[::-1]; im.pixels.foreach_set(a.ravel()); m=bpy.data.materials.new(n); m.use_nodes=True; T=m.node_tree; T.nodes.clear(); o=T.nodes.new('ShaderNodeOutputMaterial'); e=T.nodes.new('ShaderNodeEmission'); x=T.nodes.new('ShaderNodeTexImage'); x.image=im; T.links.new(x.outputs[0],e.inputs[0]); T.links.new(e.outputs[0],o.inputs[0]); me.materials.append(m)
    W,Z=hi[0]-lo[0],hi[2]-lo[2]; g=max(W,Z)*1.04; cam=bpy.data.cameras.new('c'); cam.type='ORTHO'; cam.ortho_scale=g; co=bpy.data.objects.new('c',cam); S.collection.objects.link(co); co.location=(0,-5,0); co.rotation_euler=(math.pi/2,0,0); S.camera=co; S.render.film_transparent=True; R=640; S.render.resolution_x=R if W>=Z else max(8,int(R*W/Z*1.04)); S.render.resolution_y=R if Z>=W else max(8,int(R*Z/W*1.04)); S.render.engine='CYCLES'; S.cycles.samples=12; S.cycles.use_denoising=False; S.cycles.max_bounces=0; S.view_settings.view_transform='Raw'; S.render.image_settings.color_mode='RGBA'; S.render.filepath=f'{H}/rn/ic_{n}.png'; bpy.ops.render.render(write_still=True)
print('ICONS OK')
