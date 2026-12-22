"""light of the house worked out once for day and once for night: blender -b --python isik.py -- gun|gece ev.npz out.npz"""
import bpy,numpy as np,os,math,sys; H=os.path.dirname(os.path.abspath(__file__)); A_=sys.argv[sys.argv.index('--')+1:]; NG=A_[0]=='gece'; z=np.load(H+'/'+A_[1]); K=[k.split('|') for k in z['keys']]
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; S.render.engine='CYCLES'; S.cycles.samples=128; S.cycles.device='CPU'; S.cycles.max_bounces=4; S.cycles.sample_clamp_indirect=3
w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; b=next(n for n in w.node_tree.nodes if n.type=='BACKGROUND'); b.inputs[0].default_value=(.35,.42,.75,1) if NG else (.86,.93,1.,1); b.inputs[1].default_value=.012 if NG else .30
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
O=np.array(eval(A_[3])) if len(A_)>3 else np.array([2494.27,-1696.21,12.5]); M=['ev','kapi']; em=[(i,k) for i,k in enumerate(K) if k[0] in M and k[2] in '15']
g=bpy.data.meshes.new('g'); g.from_pydata([(-60,-60,.02),(60,-60,.02),(60,60,.02),(-60,60,.02)],[],[(0,1,2,3)]); go=bpy.data.objects.new('g',g); S.collection.objects.link(go); gm=bpy.data.materials.new('g'); gm.use_nodes=True; next(n for n in gm.node_tree.nodes if n.type=='BSDF_PRINCIPLED').inputs[0].default_value=(.25,.24,.22,1); g.materials.append(gm)
if NG: ob('em',[(z[f'P{i}'],z[f'U{i}'],mat(k[1],{'1':5.,'5':1.6}[k[2]])) for i,k in em]).visible_shadow=False
else: ob('em',[(z[f'P{i}'],z[f'U{i}'],mat(k[1],.3)) for i,k in em])
def point(p,e,c,r=.08):
    l=bpy.data.lights.new('p','POINT'); l.energy=e; l.color=c; l.shadow_soft_size=r; o=bpy.data.objects.new('p',l); o.location=np.array(p)-O; S.collection.objects.link(o)
if NG:
    WM=(1,.78,.52); VI=(.62,.28,1.); CY=(.3,.85,1.)
    for p in((2488,-1691.4,16.7),(2491.4,-1691.4,16.7),(2495.4,-1690.3,16.7),(2498,-1689.75,16.7),(2500.6,-1689.75,16.7),(2496.6,-1689.35,20.0),(2500.1,-1689.35,20.0),(2491.3,-1690.6,20.0)): point(p,26,WM)
    for x in(2487.6,2490.2,2492.8,2499.2,2500.9): point((x,-1689.15,12.9),5,WM)
    for x in(2494.25,2496.48): point((x,-1691.25,15.5),8,WM)
    point((2495.4,-1692.8,16.2),22,WM); point((2503.9,-1695.5,15.9),55,(.95,.95,1.)); point((2507.1,-1695.5,15.9),55,(.95,.95,1.)); point((2505.5,-1690.2,16.6),14,VI); point((2499.2,-1699.9,22.5),40,WM); point((2499.2,-1702.2,21.3),22,(1,.5,.15)); point((2491.6,-1710.4,21.8),34,CY); point((2499,-1712.2,22.2),18,WM); point((2492.4,-1696.5,21.9),12,WM); point((2487.4,-1696,17.6),8,WM); point((2488.2,-1699.4,18.6),10,WM); point((2495,-1688.6,13.6),7,WM); point((2493.5,-1688.2,19.5),14,VI); point((2507,-1664,22),260,(1,.82,.6),.4); point((2470,-1674,22),200,(1,.82,.6),.4); point((2495.5,-1716,18),30,WM); point((2486.2,-1707,16.4),20,WM); point((2510,-1696,16.4),14,WM)
else:
    l=bpy.data.lights.new('s','SUN'); l.energy=2.1; l.color=(1,.95,.86); l.angle=.05; o=bpy.data.objects.new('s',l); o.rotation_euler=(math.radians(38),0,math.radians(62)); S.collection.objects.link(o); l=bpy.data.lights.new('s2','SUN'); l.energy=.42; l.color=(1,.97,.92); l.angle=.6; o=bpy.data.objects.new('s2',l); o.rotation_euler=(math.radians(48),0,math.radians(165)); S.collection.objects.link(o)
out={}
def bake(L,name):
    o=ob(name,[(z[f'P{i}'],z[f'U{i}'],mat(k[1],0)) for i,k in L]); at=o.data.color_attributes.new('c','FLOAT_COLOR','CORNER'); o.data.color_attributes.active_color=at; [x.select_set(False) for x in S.objects]; bpy.context.view_layer.objects.active=o; o.select_set(True); S.render.bake.use_pass_color=False; S.render.bake.use_pass_direct=S.render.bake.use_pass_indirect=True
    bpy.ops.object.bake(type='DIFFUSE',target='VERTEX_COLORS'); c=np.zeros(len(o.data.loops)*4,'f4'); at.data.foreach_get('color',c); c=c.reshape(-1,4)[:,:3]; k=0
    for i,q in L: n=len(z[f'P{i}'])*3; out[f'C{i}']=c[k:k+n].reshape(-1,3,3); k+=n
    print('BAKE',name,np.percentile(c.mean(1),[5,25,50,75,95]).round(3)); return o
e=bake([(i,k) for i,k in enumerate(K) if k[0]in M and k[2] in'04'],'lit')
if any(k[0]=='evlod' for k in K): e.hide_render=True; [setattr(o,'hide_render',True) for o in S.objects if o.name=='em']; bake([(i,k) for i,k in enumerate(K) if k[0]=='evlod' and k[2] in'04'],'lod')
np.savez(H+'/'+A_[2],**out)
