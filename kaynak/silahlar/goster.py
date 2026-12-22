# -*- coding: utf-8 -*-
"""blender -b --python goster.py -- out.png cols name...   contact sheet: side view above, three-quarter view below"""
import sys,os,math; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bpy,numpy as np; from mathutils import Matrix,Vector
H=os.path.dirname(os.path.abspath(__file__)); A=sys.argv[sys.argv.index('--')+1:]; OUT,COL,NM=A[0],int(A[1]),A[2:]
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; CW,CH=1.,.86
def add(d,name,M,fit,c):
    P=d['P'].reshape(-1,3); Q=(np.c_[P,np.ones(len(P))]@np.array(M).T)[:,:3]; lo,hi=Q.min(0),Q.max(0); k=min(fit[0]/(hi[0]-lo[0]),fit[1]/(hi[2]-lo[2])); Q=(Q-(lo+hi)/2)*k; Q[:,0]+=c[0]; Q[:,2]+=c[1]
    me=bpy.data.meshes.new(name); n=len(P)//3; me.from_pydata(Q.tolist(),[],np.arange(n*3).reshape(-1,3).tolist()); u=me.uv_layers.new(); uv=d['U'].reshape(-1,2).copy(); uv[:,1]=1-uv[:,1]; u.data.foreach_set('uv',uv.ravel().astype('f4')); ob=bpy.data.objects.new(name,me); S.collection.objects.link(ob); me.materials.append(mats[name])
mats={}
for i,n in enumerate(NM):
    d=np.load(f'{H}/npz/{n}.npz'); t=d['tex']; h,w=t.shape[:2]; im=bpy.data.images.new(n,w,h); im.colorspace_settings.name='Non-Color'; a=np.ones((h,w,4),'f4'); a[...,:3]=t[::-1]/255.; im.pixels.foreach_set(a.ravel()); m=bpy.data.materials.new(n); m.use_nodes=True; T=m.node_tree; T.nodes.clear(); o=T.nodes.new('ShaderNodeOutputMaterial'); e=T.nodes.new('ShaderNodeEmission'); x=T.nodes.new('ShaderNodeTexImage'); x.image=im; T.links.new(x.outputs[0],e.inputs[0]); T.links.new(e.outputs[0],o.inputs[0]); mats[n]=m
    r,c=divmod(i,COL); cx,cz=c*CW,-r*CH; e=np.ptp(d['P'].reshape(-1,3),0); T0=Matrix.Rotation(math.radians(90),4,'Y') if e[2]>1.8*e[0] else Matrix.Identity(4); add(d,n,T0,(.92,.40),(cx,cz+.20)); add(d,n,Matrix.Rotation(math.radians(-24),4,'X')@Matrix.Rotation(math.radians(-38),4,'Z')@Matrix.Rotation(math.radians(76),4,'Z')@T0,(.80,.38),(cx,cz-.20))
R=math.ceil(len(NM)/COL); cam=bpy.data.cameras.new('c'); cam.type='ORTHO'; W_,H_=COL*CW,R*CH; cam.ortho_scale=max(W_,H_); co=bpy.data.objects.new('c',cam); S.collection.objects.link(co); co.location=((COL-1)/2*CW,-10,-(R-1)/2*CH); co.rotation_euler=(math.pi/2,0,0); S.camera=co
S.render.resolution_x=int(W_*470); S.render.resolution_y=int(H_*470); S.render.engine='CYCLES'; S.cycles.samples=6; S.cycles.use_denoising=False; S.cycles.max_bounces=0; S.cycles.transparent_max_bounces=2; S.view_settings.view_transform='Raw'; w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.42,.44,.47,1); S.render.filepath=OUT; bpy.ops.render.render(write_still=True)
