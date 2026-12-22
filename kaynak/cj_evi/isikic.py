"""light of the house worked out once for day and once for night: blender -b --python isik.py -- gun|gece ev.npz out.npz"""
import bpy,numpy as np,os,math,sys; H=os.path.dirname(os.path.abspath(__file__)); A_=sys.argv[sys.argv.index('--')+1:]; NG=A_[0]=='gece'; z=np.load(H+'/'+A_[1]); K=[k.split('|') for k in z['keys']]
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; S.render.engine='CYCLES'; S.cycles.samples=96; S.cycles.device='CPU'; S.cycles.max_bounces=4; S.cycles.sample_clamp_indirect=3
w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; b=next(n for n in w.node_tree.nodes if n.type=='BACKGROUND'); b.inputs[0].default_value=(.35,.42,.75,1) if NG else (.86,.93,1.,1); b.inputs[1].default_value=.03
T={}
def mat(tx,em):
    if (tx,em) in T: return T[tx,em]
    m=bpy.data.materials.new('m'); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); o=t.nodes.new('ShaderNodeOutputMaterial'); im=t.nodes.new('ShaderNodeTexImage'); im.image=bpy.data.images.load(f'{H}/tx/{tx}.png',check_existing=True)
    if em: s=t.nodes.new('ShaderNodeEmission'); s.inputs[1].default_value=em; t.links.new(im.outputs[0],s.inputs[0])
    else: s=t.nodes.new('ShaderNodeBsdfDiffuse'); t.links.new(im.outputs[0],s.inputs[0])
    t.links.new(s.outputs[0],o.inputs[0]); T[tx,em]=m; return m
def ob(name,L):
    P=np.concatenate([p for p,_,_ in L])-O; U=np.concatenate([u for _,u,_ in L]); n=len(P); me=bpy.data.meshes.new(name); me.vertices.add(n*3); me.vertices.foreach_set('co',P.astype('f4').ravel()); me.loops.add(n*3); me.loops.foreach_set('vertex_index',np.arange(n*3)); me.polygons.add(n); me.polygons.foreach_set('loop_start',np.arange(n)*3)
    u=me.uv_layers.new(name='u'); q=U.reshape(-1,2).astype('f4').copy(); q[:,1]=1-q[:,1]; u.data.foreach_set('uv',q.ravel()); ix=[]
    for k,(p,_,m) in enumerate(L): me.materials.append(m); ix+=[k]*len(p)
    me.polygons.foreach_set('material_index',ix); me.update(); o=bpy.data.objects.new(name,me); S.collection.objects.link(o); return o
O=np.array(eval(A_[3])) if len(A_)>3 else np.array([2496.,-1700.,1010.]); M=['kabuk','mutk','mutf','esya','kanepe','koltuk','resim']; em=[(i,k) for i,k in enumerate(K) if k[0] in M and k[2] in '15']
g=bpy.data.meshes.new('g'); g.from_pydata([(-60,-60,.02),(60,-60,.02),(60,60,.02),(-60,60,.02)],[],[(0,1,2,3)]); go=bpy.data.objects.new('g',g); S.collection.objects.link(go); gm=bpy.data.materials.new('g'); gm.use_nodes=True; next(n for n in gm.node_tree.nodes if n.type=='BSDF_PRINCIPLED').inputs[0].default_value=(.25,.24,.22,1); g.materials.append(gm)
ob('em',[(z[f'P{i}'],z[f'U{i}'],mat(k[1],{'1':6.,'5':(.25 if NG else 2.6)}[k[2]])) for i,k in em]).visible_shadow=False
def point(p,e,c,r=.12):
    l=bpy.data.lights.new('p','POINT'); l.energy=e; l.color=c; l.shadow_soft_size=r; o=bpy.data.objects.new('p',l); o.location=np.array(p)-O; S.collection.objects.link(o)
WM=(1,.86,.68); WH=(1,.95,.88)
for x,y in((2492.0,-1695.3),(2494.4,-1695.3),(2496.8,-1695.3),(2492.0,-1703.2),(2494.4,-1703.2),(2496.8,-1703.2),(2496.8,-1699.2),(2492.0,-1699.2)): point((x,y,1016.5),14,WM,.3)
for x,y in((2495.2,-1711.0),(2498.3,-1711.0),(2498.3,-1707.0),(2495.2,-1707.0)): point((x,y,1016.5),18,WH,.3)
point((2494.44,-1699.19,1016.62),26,WM); point((2495.98,-1692.6,1016.7),14,WM,.25); point((2497.95,-1695.55,1015.1),5,WM); point((2493.22,-1708.3,1015.95),8,WM); point((2493.22,-1706.8,1015.95),8,WM); point((2499.4,-1700.8,1016.6),14,WM); point((2499.4,-1703.5,1018.7),24,WM,.4); point((2498.6,-1707.7,1020.7),20,WM); point((2494.6,-1707.5,1020.5),20,WM); point((2491.4,-1707.5,1020.5),14,WM); point((2493.48,-1702.8,1020.3),110,WM,.35); point((2491.6,-1701,1019.7),24,WM,.25); point((2495.6,-1704.6,1019.7),24,WM,.25); point((2492.4,-1710.6,1019.5),8,WM)
out={}
def bake(L,name):
    o=ob(name,[(z[f'P{i}'],z[f'U{i}'],mat(k[1],0)) for i,k in L]); at=o.data.color_attributes.new('c','FLOAT_COLOR','CORNER'); o.data.color_attributes.active_color=at; [x.select_set(False) for x in S.objects]; bpy.context.view_layer.objects.active=o; o.select_set(True); S.render.bake.use_pass_color=False; S.render.bake.use_pass_direct=S.render.bake.use_pass_indirect=True
    bpy.ops.object.bake(type='DIFFUSE',target='VERTEX_COLORS'); c=np.zeros(len(o.data.loops)*4,'f4'); at.data.foreach_get('color',c); c=c.reshape(-1,4)[:,:3]; k=0
    for i,q in L: n=len(z[f'P{i}'])*3; out[f'C{i}']=c[k:k+n].reshape(-1,3,3); k+=n
    print('BAKE',name,np.percentile(c.mean(1),[5,25,50,75,95]).round(3)); return o
e=bake([(i,k) for i,k in enumerate(K) if k[0]in M and k[2] in'04'],'lit')
if any(k[0]=='evlod' for k in K): e.hide_render=True; [setattr(o,'hide_render',True) for o in S.objects if o.name=='em']; bake([(i,k) for i,k in enumerate(K) if k[0]=='evlod' and k[2] in'04'],'lod')
np.savez(H+'/'+A_[2],**out)
