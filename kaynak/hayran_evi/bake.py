"""light of the room, worked out once and stored in the corner colours"""
import bpy,numpy as np,os,math; H=os.path.dirname(os.path.abspath(__file__)); z=np.load(H+'/room.npz'); K=[k.split('|') for k in z['keys']]
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; S.render.engine='CYCLES'; S.cycles.samples=160; S.cycles.device='CPU'; S.cycles.max_bounces=5; S.cycles.sample_clamp_indirect=3
w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; next(n for n in w.node_tree.nodes if n.type=='BACKGROUND').inputs[0].default_value=(0,0,0,1)
T={}
def mat(tx,em):
    if (tx,em) in T: return T[tx,em]
    m=bpy.data.materials.new('m'); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); o=t.nodes.new('ShaderNodeOutputMaterial'); im=t.nodes.new('ShaderNodeTexImage'); im.image=bpy.data.images.load(f'{H}/tx/{tx}.png',check_existing=True)
    if em: s=t.nodes.new('ShaderNodeEmission'); s.inputs[1].default_value=em; t.links.new(im.outputs[0],s.inputs[0])
    else: s=t.nodes.new('ShaderNodeBsdfDiffuse'); t.links.new(im.outputs[0],s.inputs[0])
    t.links.new(s.outputs[0],o.inputs[0]); T[tx,em]=m; return m
def ob(name,L):
    P=np.concatenate([p for p,_,_ in L]); U=np.concatenate([u for _,u,_ in L]); n=len(P); me=bpy.data.meshes.new(name); me.vertices.add(n*3); me.vertices.foreach_set('co',P.astype('f4').ravel()); me.loops.add(n*3); me.loops.foreach_set('vertex_index',np.arange(n*3)); me.polygons.add(n); me.polygons.foreach_set('loop_start',np.arange(n)*3)
    u=me.uv_layers.new(name='u'); q=U.reshape(-1,2).astype('f4').copy(); q[:,1]=1-q[:,1]; u.data.foreach_set('uv',q.ravel()); ix=[]
    for k,(p,_,m) in enumerate(L): me.materials.append(m); ix+=[k]*len(p)
    me.polygons.foreach_set('material_index',ix); me.update(); o=bpy.data.objects.new(name,me); S.collection.objects.link(o); return o
lit=[(i,k) for i,k in enumerate(K) if k[0] in('oda','dolap') and k[2] in'04' and k[1]!='tev_manken']; em=[(i,k) for i,k in enumerate(K) if k[0] in('oda','dolap') and k[2]=='1']
A=ob('lit',[(z[f'P{i}'],z[f'U{i}'],mat(k[1],0)) for i,k in lit]); ob('em',[(z[f'P{i}'],z[f'U{i}'],mat(k[1],1.2)) for i,k in em]).visible_shadow=False
def area(p,sx,sy,e,c,rot=(0,0,0)):
    l=bpy.data.lights.new('a','AREA'); l.shape='RECTANGLE'; l.size,l.size_y=sx,sy; l.energy=e; l.color=c; o=bpy.data.objects.new('a',l); o.location=p; o.rotation_euler=rot; S.collection.objects.link(o)
def point(p,e,c,r=.25):
    l=bpy.data.lights.new('p','POINT'); l.energy=e; l.color=c; l.shadow_soft_size=r; o=bpy.data.objects.new('p',l); o.location=p; S.collection.objects.link(o)
WM=(1,.86,.70); VI=(.62,.28,1.); CY=(.25,.85,1.); MG=(1.,.25,.62)
for x in(-4.4,0,4.4):
    for y in(-2.6,2.2): area((x,y,3.9),1.1,.5,62 if x>-1 else 38,WM)
area((0,5.0,3.35),5.2,.35,55,VI,(math.radians(-28),0,0)); area((0,4.7,2.9),6.,.2,42,(1,.92,.8),(math.radians(38),0,0))     # shop wall
point((-5.6,-3.6,2.4),34,MG); point((-3.2,-1.2,2.4),30,CY); point((-4.4,-2.5,.9),16,VI)                                   # dance floor
point((-5.75,4.0,2.1),10,CY,.1); point((-5.9,2.35,1.6),8,(1,.6,.3),.1); point((6.1,-2.15,1.8),14,(.8,.5,1.)); point((5.9,3.05,2.4),16,(1,.8,.4)); point((5.4,-4.6,1.9),9,CY,.1); point((-1.75,-4.55,2.1),12,WM,.1); point((-1.75,-4.5,1.1),9,WM,.1); point((5.6,4.4,2.6),12,VI); point((0,-2.6,2.9),16,(1,.85,.6),.15); point((5.6,.75,2.0),9,(1,.35,.3)); point((2.2,-4.7,2.4),9,WM)
for x in(3.4,7.1): area((x,7.3,3.2),1.1,.5,40,WM)
for k in range(5): point((2.65+1.3*k,8.75,2.75),9,((.6,1,.7),(1,.75,.5),(.6,.9,1.),(.8,.5,1.),(1.,.85,.5))[k],.1)
point((5.25,6.3,2.4),10,VI)
at=A.data.color_attributes.new('c','FLOAT_COLOR','CORNER'); A.data.color_attributes.active_color=at; bpy.context.view_layer.objects.active=A; A.select_set(True)
S.render.bake.use_pass_color=False; S.render.bake.use_pass_direct=S.render.bake.use_pass_indirect=True
bpy.ops.object.bake(type='DIFFUSE',target='VERTEX_COLORS'); c=np.zeros(len(A.data.loops)*4,'f4'); at.data.foreach_get('color',c); c=c.reshape(-1,4)[:,:3]; out={}; k=0
for i,q in lit: n=len(z[f'P{i}'])*3; out[f'C{i}']=c[k:k+n].reshape(-1,3,3); k+=n
np.savez(H+'/light.npz',**out); print('BAKE',c.mean(0),np.percentile(c.mean(1),[5,25,50,75,95]))
