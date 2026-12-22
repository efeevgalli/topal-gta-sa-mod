# -*- coding: utf-8 -*-
"""blender -b --python pis.py -- [-hizli] name...   builds a weapon, paints it into one picture and writes npz/<name>.npz"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *; import lib,time,importlib
A=sys.argv[sys.argv.index('--')+1:]; FAST='-hizli' in A; A=[a for a in A if a[0]!='-']; RES=512
# colour, metal 0..1, wear colour, pattern, pattern scale (1/m), glow
MT=dict(mor=((.27,.09,.58),.35,(.62,.45,.85)),acikmor=((.52,.34,.86),.3,(.8,.7,1)),altin=((.90,.60,.16),.9,(1,.86,.5)),bakir=((.72,.36,.20),.9,(1,.7,.5)),siyah=((.055,.055,.07),.45,(.34,.34,.4)),koyu=((.13,.135,.165),.7,(.5,.52,.58)),celik=((.52,.54,.59),1.,(.92,.94,1)),beyaz=((.80,.81,.85),.15,(.5,.5,.55)),
 petrol=((.03,.20,.25),.4,(.3,.6,.66)),turkuaz=((.06,.50,.58),.25,(.6,.9,.9)),kirmizi=((.62,.05,.05),.25,(1,.5,.4)),turuncu=((.92,.34,.05),.2,(1,.75,.4)),yesil=((.16,.48,.10),.3,(.6,.9,.4)),koyuyesil=((.07,.19,.08),.3,(.4,.6,.35)),mavi=((.05,.17,.55),.3,(.5,.65,1)),tup=((.10,.30,.66),.3,(.75,.82,.9)),sari=((.93,.66,.08),.2,(.2,.17,.1)),krem=((.86,.76,.58),.05,(.6,.48,.32)),et=((.36,.16,.08),.0,(.55,.28,.13)),domates=((.74,.10,.05),.05,(1,.4,.25)),sogan=((.80,.60,.66),.05,(.95,.85,.9)),pembe=((.86,.22,.50),.05,(1,.6,.8)),karton=((.66,.47,.29),.0,(.8,.64,.44)),nar=((.60,.05,.09),.25,(1,.45,.4)),gri=((.30,.31,.34),.3,(.6,.6,.65)),yaprak=((.10,.38,.12),.05,(.4,.7,.3)),cam=((.05,.10,.16),.9,(.6,.8,1)),delik=((.004,.004,.006),0,(.01,.01,.01)),
 cini=('p_cini',.1,(.9,.9,.9),11.),kilim=('p_kilim',.0,(.8,.7,.6),9.),petek=('p_petek',.15,(.3,.25,.1),13.),karbon=('p_karbon',.35,(.4,.4,.45),14.),ceviz=('p_ceviz',.1,(.75,.5,.3),5.),acikahsap=('p_acik',.0,(.95,.8,.55),4.),koyuahsap=('p_koyu',.1,(.5,.3,.2),5.),kaucuk=('p_grip',.05,(.25,.25,.3),16.),pizza=('p_pizza',0,(1,.9,.6),1.),
 g_kor2=((1.,.30,.05),-1),g_cyan=((.10,.92,1.),-1),g_mor=((.70,.22,1.),-1),g_altin=((1.,.70,.16),-1),g_kirmizi=((1.,.10,.08),-1),g_yesil=((.25,1.,.25),-1),g_kor=((1.,.36,.05),-2),g_beyaz=((1.,.97,.9),-1),g_mavi=((.12,.35,1.),-1),g_pembe=((1.,.25,.62),-1),bal=((.95,.52,.06),-3),camgobegi=((.12,.62,.72),-3),morcam=((.42,.16,.80),-3))
def img(n,nc=False):
    p=f'{H}/tx/{n}.png' if not n.startswith('/') else H+n; i=bpy.data.images.load(p,check_existing=True); i.colorspace_settings.name='Non-Color'; return i
def material(nm,dec):
    s=MT[nm]; m=bpy.data.materials.new(nm); m.use_nodes=True; T=m.node_tree; N_=T.nodes; N_.clear(); J=T.links.new
    def nd(t,**k):
        x=N_.new('ShaderNode'+t)
        for a,b in k.items(): setattr(x,a,b)
        return x
    def ma(op,a,b=None,c=None,cl=False):
        x=nd('Math',operation=op,use_clamp=cl)
        for i,v in enumerate((a,b,c)):
            if v is None: continue
            if isinstance(v,(int,float)): x.inputs[i].default_value=v
            else: J(v,x.inputs[i])
        return x.outputs[0]
    def mx(f,a,b,op='MIX'):
        x=nd('Mix',data_type='RGBA',blend_type=op)
        for i,v in((0,f),(6,a),(7,b)):
            if isinstance(v,(int,float)): x.inputs[i].default_value=v
            elif isinstance(v,tuple): x.inputs[i].default_value=(*v,1)
            else: J(v,x.inputs[i])
        return x.outputs[2]
    out=nd('OutputMaterial'); em=nd('Emission'); J(em.outputs[0],out.inputs[0]); tc=nd('TexCoord'); obj=tc.outputs['Object']; geo=nd('NewGeometry')
    sx=nd('SeparateXYZ'); bv=nd('Bevel',samples=8); bv.inputs['Radius'].default_value=.0022; J(bv.outputs[0],sx.inputs[0]); nx,ny,nz=sx.outputs
    if isinstance(s[0],str):
        t=nd('TexImage',projection='BOX',projection_blend=.12,image=img(s[0])); mp=nd('Mapping'); sc_=1/(2.12*lib.PIZ[1]) if nm=='pizza' else s[3]; mp.inputs['Scale'].default_value=(sc_,)*3; mp.inputs['Location'].default_value=tuple(.5-sc_*c for c in lib.PIZ[0]) if nm=='pizza' else (0,0,0); sw=lib.ROT[0] and nm in('ceviz','acikahsap','koyuahsap')
        if sw: q0=nd('SeparateXYZ'); J(obj,q0.inputs[0]); q1=nd('CombineXYZ'); J(q0.outputs[2],q1.inputs[0]); J(q0.outputs[2],q1.inputs[1]); J(ma('ADD',q0.outputs[0],q0.outputs[1]),q1.inputs[2])
        J(q1.outputs[0] if sw else obj,mp.inputs[0]); J(mp.outputs[0],t.inputs[0]); base=t.outputs[0]
        if s[0]=='p_pizza':
            uv=nd('Mapping'); uv.inputs['Scale'].default_value=(1,1,1); J(tc.outputs['UV'],uv.inputs[0])
    else: r=nd('RGB'); r.outputs[0].default_value=(*s[0],1); base=r.outputs[0]
    if dec and (s[1]>=0 or s[1] in(-1,-3)):                      # prints on both flat sides
        so=nd('SeparateXYZ'); J(obj,so.inputs[0]); x0,x1,z0,z1=dec['box']; u=ma('DIVIDE',ma('SUBTRACT',so.outputs[0],x0),x1-x0); v=ma('DIVIDE',ma('SUBTRACT',so.outputs[2],z0),z1-z0); gn=nd('SeparateXYZ'); J(geo.outputs['Normal'],gn.inputs[0])
        for side,sg in((('sag',-1),) if dec['ad']=='jetpack' else (('sag',-1),('sol',1))):
            c=nd('CombineXYZ'); J(u if sg<0 else ma('SUBTRACT',1,u),c.inputs[0]); J(v,c.inputs[1]); t=nd('TexImage',image=img('/dec/%s_%s.png'%(dec['ad'],side)),extension='CLIP'); J(c.outputs[0],t.inputs[0]); k=ma('GREATER_THAN',ma('MULTIPLY',gn.outputs[1],sg),.55); base=mx(ma('MULTIPLY',t.outputs[1],k),base,t.outputs[0])
    ao=nd('AmbientOcclusion',samples=12); ao.inputs['Distance'].default_value=.035; aof=ao.outputs['AO']
    n1=nd('TexNoise'); n1.inputs['Scale'].default_value=38; n1.inputs['Detail'].default_value=6; J(obj,n1.inputs['Vector']); n2=nd('TexNoise'); n2.inputs['Scale'].default_value=260; n2.inputs['Detail'].default_value=3; J(obj,n2.inputs['Vector']); f1,f2=n1.outputs[0],n2.outputs[0]
    dt=nd('VectorMath',operation='DOT_PRODUCT'); J(bv.outputs[0],dt.inputs[0]); J(geo.outputs['Normal'],dt.inputs[1]); ed=ma('SUBTRACT',1,dt.outputs['Value'])
    if s[1]==-1: J(base,em.inputs[0]); em.inputs[1].default_value=1.; return m
    if s[1]==-2:                                           # embers
        r=nd('ValToRGB'); e=r.color_ramp.elements; e[0].position=.36; e[0].color=(.10,.02,.01,1); e[1].position=.70; e[1].color=(1,.78,.25,1); q=e.new(.52); q.color=(.95,.22,.02,1); nn=nd('TexNoise'); nn.inputs['Scale'].default_value=62; nn.inputs['Detail'].default_value=4; J(obj,nn.inputs['Vector']); J(nn.outputs[0],r.inputs[0]); J(r.outputs[0],em.inputs[0]); return m
    if s[1]==-3:                                           # clear plastic with light inside
        g=ma('MULTIPLY_ADD',nz,.28,.86); w=nd('TexWave',wave_type='BANDS',bands_direction='Z'); w.inputs['Scale'].default_value=36; J(obj,w.inputs['Vector']); k=ma('MULTIPLY',g,ma('MULTIPLY_ADD',w.outputs[1],.35,.72)); c=mx(1.,base,(1,1,1),'MULTIPLY'); c=mx(ma('MULTIPLY',ed,2.2,cl=True),c,(1,1,1)); sc=nd('VectorMath',operation='SCALE'); J(c,sc.inputs[0]); J(k,sc.inputs['Scale']); J(sc.outputs[0],em.inputs[0]); return m
    met=s[1]; wear=s[2]
    L_=ma('MULTIPLY_ADD',nz,.27,.80); side=ma('MULTIPLY_ADD',nx,.05,0); L_=ma('ADD',L_,side)
    rr=nd('ValToRGB'); e=rr.color_ramp.elements; e[0].position=0; e[0].color=(.34,.34,.36,1); e[1].position=1; e[1].color=(1.12,1.12,1.15,1)
    for p,c in((.30,.42),(.46,.62),(.54,1.),(.64,1.62),(.74,1.02),(.86,.86)): q=e.new(p); q.color=(c,c,c*1.02,1)
    J(ma('MULTIPLY_ADD',ma('ADD',nz,ma('ADD',ma('MULTIPLY',nx,.22),ma('MULTIPLY_ADD',f1,.34,-.17))),.5,.5),rr.inputs[0]); lx=mx(met,nd('CombineXYZ').outputs[0],(1,1,1)); cc=nd('CombineXYZ'); [J(L_,cc.inputs[i]) for i in range(3)]; lit=mx(met*.85,cc.outputs[0],rr.outputs[0])
    sm=nd('MapRange',interpolation_type='SMOOTHSTEP'); sm.inputs[1].default_value=.012; sm.inputs[2].default_value=.13; J(ma('MULTIPLY',ed,ma('MULTIPLY_ADD',f1,1.7,.15)),sm.inputs[0]); wr=ma('MULTIPLY',sm.outputs[0],ma('MULTIPLY',aof,.85 if met>.2 else .5)); col=mx(wr,base,wear)
    c=mx(1.,col,lit,'MULTIPLY'); aa=ma('MULTIPLY_ADD',ma('POWER',aof,1.25),.74,.26); nn=ma('MULTIPLY_ADD',ma('SUBTRACT',f1,.5),.10 if nm in('beyaz','krem') else .24,1.); n3=ma('MULTIPLY_ADD',ma('SUBTRACT',f2,.5),.22,1.); k=ma('MULTIPLY',aa,ma('MULTIPLY',nn,n3)); sc=nd('VectorMath',operation='SCALE'); J(c,sc.inputs[0]); J(k,sc.inputs['Scale']); J(sc.outputs[0],em.inputs[0]); return m
def build(name):
    global RES; RES=1024 if name=='jetpack' else 512
    bpy.ops.wm.read_factory_settings(use_empty=True); lib.PARTS.clear(); lib.PART[0]='ana'; fn,dec=D.LIST[name]; t0=time.time(); lib.ROT[0]=name in D.MELEE or name=='molotov'; fn(); obs=list(lib.PARTS); mats=sorted({o['m'] for o in obs}); parts=sorted({o['g'] for o in obs}); S=bpy.context.scene
    if dec:
        import subprocess; W_=[[round(min(c[i] for o in obs for c in (v.co for v in o.data.vertices)),4),round(max(c[i] for o in obs for c in (v.co for v in o.data.vertices)),4)] for i in(0,2)]; b=[W_[0][0]-.004,W_[0][1]+.004,W_[1][0]-.004,W_[1][1]+.004]; json.dump(dict(ad=name,box=b,items=dec),open(f'{H}/dec/{name}.json','w')); subprocess.run(['python',f'{H}/baski.py',name],check=True); dec=dict(ad=name,box=b)
    M={n:material(n,dec) for n in mats}
    for o in obs:
        o.data.materials.clear(); o.data.materials.append(M[o['m']]); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5); bmesh.ops.dissolve_degenerate(bm,edges=bm.edges,dist=1e-5); bmesh.ops.triangulate(bm,faces=[f for f in bm.faces if len(f.verts)>4]); bm.to_mesh(o.data); bm.free(); a=o.data.attributes.new('par','INT','FACE'); a.data.foreach_set('value',[parts.index(o['g'])]*len(o.data.polygons))
    for o in S.collection.objects: o.select_set(o in obs)
    bpy.context.view_layer.objects.active=obs[0]; bpy.ops.object.join(); ob=bpy.context.view_layer.objects.active; me=ob.data
    me.uv_layers.new(name='u'); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=math.radians(62),island_margin=.0035,area_weight=.2,correct_aspect=False,scale_to_bounds=False); bpy.ops.object.mode_set(mode='OBJECT')
    if name=='jetpack':        # finer paint where the writing is, coarser where nobody looks, then packed again
        L_=me.uv_layers[0].data
        for p in me.polygons:
            c=p.center; k=2.3 if p.normal.y<-.55 and c.y<-.338 and abs(c.x)<.12 else .55 if (p.normal.y>.55 and c.y>-.25 and abs(c.x)<.14) or c.y>.0 else 1.
            for q in p.loop_indices: L_[q].uv=(L_[q].uv[0]*k,L_[q].uv[1]*k)
        bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.pack_islands(rotate=True,scale=True,margin=.002,margin_method='FRACTION',shape_method='AABB'); bpy.ops.object.mode_set(mode='OBJECT')
    me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); md=ob.modifiers.new('e','EDGE_SPLIT'); md.split_angle=math.radians(34); bpy.ops.object.modifier_apply(modifier='e')
    S.render.engine='CYCLES'; S.cycles.device='CPU'; S.cycles.samples=8 if FAST else 40; S.cycles.use_denoising=False; S.render.bake.margin=6; S.render.bake.margin_type='EXTEND'; S.view_settings.view_transform='Raw'; S.render.threads_mode='FIXED'; S.render.threads=5; w=bpy.data.worlds.new('w'); S.world=w
    im=bpy.data.images.new('b',RES,RES,float_buffer=True); im.colorspace_settings.name='Non-Color'
    for mt in me.materials: t=mt.node_tree.nodes.new('ShaderNodeTexImage'); t.image=im; mt.node_tree.nodes.active=t
    bpy.ops.object.bake(type='EMIT'); a=np.empty(RES*RES*4,'f4'); im.pixels.foreach_get(a); a=a.reshape(RES,RES,4)[::-1,:,:3]
    me.calc_loop_triangles(); n=len(me.loop_triangles); lp=np.empty(n*3,'i4'); me.loop_triangles.foreach_get('loops',lp); vi=np.empty(len(me.loops),'i4'); me.loops.foreach_get('vertex_index',vi); co=np.empty(len(me.vertices)*3,'f4'); me.vertices.foreach_get('co',co); co=co.reshape(-1,3); uv=np.empty(len(me.loops)*2,'f4'); me.uv_layers[0].data.foreach_get('uv',uv); uv=uv.reshape(-1,2); nr=np.array([l.vector[:] for l in me.corner_normals],'f4'); mi=np.empty(n,'i4'); me.loop_triangles.foreach_get('material_index',mi); pi_=np.empty(n,'i4'); me.loop_triangles.foreach_get('polygon_index',pi_); pa=np.empty(len(me.polygons),'i4'); me.attributes['par'].data.foreach_get('value',pa)
    mn=[mt.name.split('.')[0] for mt in me.materials]; glow=np.array([{-1:1.,-2:.85,-3:.45}.get(MT[k][1] if not isinstance(MT[k][0],str) else 0,0.) for k in mn])[mi]
    np.savez_compressed(f'{H}/npz/{name}.npz',P=co[vi[lp]].reshape(-1,3,3),U=np.c_[uv[lp][:,0],1-uv[lp][:,1]].reshape(-1,3,2),N=nr[lp].reshape(-1,3,3),G=glow,K=pa[pi_],parts=np.array(parts),tex=(a.clip(0,1)*255+.5).astype('u1')); print('DONE',name,'tris',n,'parts',len(obs),'%.1fs'%(time.time()-t0),flush=True)
if __name__=='__main__':
    import tasarim as D, jetpack
    for a in A: build(a)
