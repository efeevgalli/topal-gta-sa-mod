# -*- coding: utf-8 -*-
"""small modelling kit for Blender: everything in the weapon's own space, X forward (guns), Z up, the palm at 0,0,0 (metres)"""
import bpy,bmesh,math,os,json,numpy as np
from mathutils import Vector,Matrix
H=os.path.dirname(os.path.abspath(__file__)); PARTS=[]; PART=['ana']; PIZ=[(0,0,0),.13]; ROT=[False]
sin,cos,pi=math.sin,math.cos,math.pi
def _add(me,mat,part=None):
    ob=bpy.data.objects.new('p',me); bpy.context.scene.collection.objects.link(ob); ob['m']=mat; ob['g']=part or PART[0]; PARTS.append(ob); return ob
def _mesh(bm):
    me=bpy.data.meshes.new('m'); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free(); return me
def P(pts,w,mat,b=.0015,y=0.,edges='rim'):
    """polygon in XZ pushed out to both sides. w: half width or (y0,y1)"""
    y0,y1=(y-w,y+w) if not isinstance(w,tuple) else w; bm=bmesh.new(); a=[bm.verts.new((x,y0,z)) for x,z in pts]; f=bm.faces.new(a); r=bmesh.ops.extrude_face_region(bm,geom=[f]); v=[e for e in r['geom'] if isinstance(e,bmesh.types.BMVert)]; bmesh.ops.translate(bm,verts=v,vec=(0,y1-y0,0))
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    if b>0:
        E=[e for e in bm.edges if abs(e.verts[0].co.y-e.verts[1].co.y)<1e-7] if edges=='rim' else list(bm.edges)
        bmesh.ops.bevel(bm,geom=E,offset=b,offset_type='OFFSET',segments=1,profile=.5,affect='EDGES',clamp_overlap=True)
    return _add(_mesh(bm),mat)
def PX(pts,x0,x1,mat,b=.0015):
    """polygon in YZ pushed along X"""
    bm=bmesh.new(); f=bm.faces.new([bm.verts.new((x0,y,z)) for y,z in pts]); r=bmesh.ops.extrude_face_region(bm,geom=[f]); v=[e for e in r['geom'] if isinstance(e,bmesh.types.BMVert)]; bmesh.ops.translate(bm,verts=v,vec=(x1-x0,0,0)); bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    if b>0: bmesh.ops.bevel(bm,geom=[e for e in bm.edges if abs(e.verts[0].co.x-e.verts[1].co.x)<1e-7],offset=b,offset_type='OFFSET',segments=1,profile=.5,affect='EDGES',clamp_overlap=True)
    return _add(_mesh(bm),mat)
def B(x0,x1,y0,y1,z0,z1,mat,b=.0012):
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); bmesh.ops.scale(bm,verts=bm.verts,vec=(x1-x0,y1-y0,z1-z0)); bmesh.ops.translate(bm,verts=bm.verts,vec=((x0+x1)/2,(y0+y1)/2,(z0+z1)/2))
    if b>0: bmesh.ops.bevel(bm,geom=list(bm.edges),offset=b,offset_type='OFFSET',segments=1,profile=.5,affect='EDGES',clamp_overlap=True)
    return _add(_mesh(bm),mat)
def SB(x0,x1,y,z0,z1,t,mat,b=.0008):           # the same small box on both sides
    B(x0,x1,y-t*.5,y+t,z0,z1,mat,b); B(x0,x1,-y-t,-y+t*.5,z0,z1,mat,b)
def L(prof,o,d,mat,n=14,cap=True,up=None,arc=None):
    """turned part: prof [(along,radius)], from point o in direction d"""
    d=Vector(d).normalized(); u=Vector(up) if up else (Vector((0,0,1)) if abs(d.z)<.9 else Vector((1,0,0))); s=d.cross(u).normalized(); u=s.cross(d).normalized(); bm=bmesh.new(); R=[]; o=Vector(o)
    for t,r in prof:
        if r<1e-6: R.append([bm.verts.new(o+d*t)]); continue
        R.append([bm.verts.new(o+d*t+(u*cos(2*pi*(k+.5)/n)+s*sin(2*pi*(k+.5)/n))*r) for k in range(n)])
    for a,b in zip(R[:-1],R[1:]):
        for k in range(n):
            q=[a[k%len(a)],a[(k+1)%len(a)],b[(k+1)%len(b)],b[k%len(b)]]; q=list(dict.fromkeys(q))
            if len(q)>2: bm.faces.new(q)
    if cap:
        for r in(R[0],R[-1]):
            if len(r)>2: bm.faces.new(r)
    return _add(_mesh(bm),mat)
def T(a,b,r,mat,n=12,r2=None,hole=0,depth=.02,in_='delik',ch=.0012):
    """rod or pipe from a to b; hole: bore radius at the b end"""
    a,b=Vector(a),Vector(b); l=(b-a).length; r2=r if r2 is None else r2; ch=min(ch,l*.3,r*.4)
    if hole: L([(0,r-ch),(ch,r),(l-ch,r2),(l,r2-ch),(l,hole),(l-min(depth,l*.8),hole)],a,b-a,mat,n,cap=True); L([(l-min(depth,l*.8)+.0005,hole*.98),(l-min(depth,l*.8)+.0006,0)],a,b-a,in_,n,cap=False)
    else: L([(0,r-ch),(ch,r),(l-ch,r2),(l,r2-ch)],a,b-a,mat,n)
    return PARTS[-1]
def W(pts,hy,t,mat,closed=False,b=.0008,y=0.):
    """band of thickness t along a line in XZ (trigger guards, stocks, handles)"""
    n=len(pts); O=[];I=[]
    for i,(x,z) in enumerate(pts):
        p0=pts[(i-1)%n] if closed or i>0 else None; p1=pts[(i+1)%n] if closed or i<n-1 else None
        d=Vector((0,0))
        for q0,q1 in((p0,(x,z)),((x,z),p1)):
            if q0 is not None and q1 is not None: v=Vector((q1[0]-q0[0],q1[1]-q0[1])); d+=v.normalized() if v.length else v
        d.normalize(); m=Vector((-d.y,d.x)); k=1.
        if p0 is not None and p1 is not None: v=Vector((p1[0]-x,p1[1]-z)).normalized(); k=1/max(.5,abs(d.dot(v)))
        O.append((x+m.x*t/2*k,z+m.y*t/2*k)); I.append((x-m.x*t/2*k,z-m.y*t/2*k))
    bm=bmesh.new(); V=[[bm.verts.new((x,yy,z)) for x,z in Q] for Q,yy in((O,y-hy),(O,y+hy),(I,y+hy),(I,y-hy))]; m=n if closed else n-1
    for i in range(m):
        j=(i+1)%n
        for k in range(4): bm.faces.new([V[k][i],V[k][j],V[(k+1)%4][j],V[(k+1)%4][i]])
    if not closed: bm.faces.new([V[k][0] for k in range(4)]); bm.faces.new([V[k][n-1] for k in range(4)])
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    if b>0: bmesh.ops.bevel(bm,geom=[e for e in bm.edges if len(e.link_faces)==2 and e.calc_face_angle(0)>.9],offset=b,offset_type='OFFSET',segments=1,profile=.5,affect='EDGES',clamp_overlap=True)
    return _add(_mesh(bm),mat)
def S3(pts,r,mat,n=8,closed=False):
    """round hose through points in space"""
    C=[Vector(p) for p in pts]; bm=bmesh.new(); R=[]; u=None
    for i,c in enumerate(C):
        d=(C[min(i+1,len(C)-1)]-C[max(i-1,0)]).normalized(); u=(Vector((0,0,1)) if abs(d.z)<.9 else Vector((1,0,0))) if u is None else u; s=d.cross(u).normalized(); u=s.cross(d).normalized(); rr=r[i] if isinstance(r,(list,tuple)) else r; R.append([bm.verts.new(c+(u*cos(2*pi*k/n)+s*sin(2*pi*k/n))*rr) for k in range(n)])
    for a,b in zip(R[:-1],R[1:]):
        for k in range(n): bm.faces.new([a[k],a[(k+1)%n],b[(k+1)%n],b[k]])
    bm.faces.new(R[0]); bm.faces.new(R[-1]); return _add(_mesh(bm),mat)
def BALL(c,r,mat,sub=2,sc=(1,1,1)):
    bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=sub,radius=r); bmesh.ops.scale(bm,verts=bm.verts,vec=sc); bmesh.ops.translate(bm,verts=bm.verts,vec=c); return _add(_mesh(bm),mat)
def CUT(obs,cutters,inside=None):
    """takes the cutters away from the parts"""
    obs=obs if isinstance(obs,(list,tuple)) else [obs]; cutters=cutters if isinstance(cutters,(list,tuple)) else [cutters]
    for c in cutters: PARTS.remove(c)
    for o in obs:
        for c in cutters:
            m=o.modifiers.new('b','BOOLEAN'); m.operation='DIFFERENCE'; m.object=c; m.solver='EXACT'
        dg=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.clear(); o.data=me; me.materials.clear()
    for c in cutters: bpy.data.objects.remove(c)
def MIR(obs):                               # copies to the other side
    for o in(obs if isinstance(obs,(list,tuple)) else [obs]):
        bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.scale(bm,verts=bm.verts,vec=(1,-1,1)); bmesh.ops.reverse_faces(bm,faces=bm.faces); me=bpy.data.meshes.new('m'); bm.to_mesh(me); bm.free(); _add(me,o['m'],o['g'])
def XF(k,M):                                # moves every part made since index k
    for o in PARTS[k:]: o.data.transform(M)
def RAIL(x0,x1,z,w=.0095,mat='siyah',step=.0105,h=.0055,y=0):
    B(x0,x1,y-w,y+w,z,z+h*.55,mat,.0008); n=max(1,int((x1-x0)/step)); d=(x1-x0)/n
    for i in range(n): B(x0+d*(i+.16),x0+d*(i+.80),y-w,y+w,z+h*.5,z+h,mat,.0006)
def SCR(L_,y,r=.0028,mat='celik',t=.0012):    # screws on both sides
    for x,z in L_: T((x,y-.001,z),(x,y+t,z),r,mat,6,ch=.0005); T((x,-y+.001,z),(x,-y-t,z),r,mat,6,ch=.0005)
def SERR(x0,x1,n,y,z0,z1,mat='siyah',t=.0011,sl=.35):  # grooves of a slide
    d=(x1-x0)/n
    for i in range(n):
        x=x0+d*i; q=[(x,z0),(x+d*.5,z0),(x+d*.5+(z1-z0)*sl,z1),(x+(z1-z0)*sl,z1)]
        for s in(1,-1): P(q,(min(s*y,s*(y+t)),max(s*y,s*(y+t))),mat,0)
def GRIP(mat='kaucuk',w=.0150,top=.034,bot=-.070,tilt=.25,base='koyu',dx=0.,f=1.,bump=.0032):
    k=lambda z:-tilt*(top-z)+dx+.004; zs=np.linspace(top,bot,13); F=[(.0255*f+bump*sin((top-z)/(top-bot)*pi*6.)*(1 if .1<(top-z)/(top-bot)<.92 else 0)+k(z),z) for z in zs]; R=[(-.0275*f-.0045*cos(((top-z)/(top-bot)-.05)*pi*2)+k(z),z) for z in zs[::-1]]
    g=P(F+R,w,mat,.0045)
    if base: x=k(bot); B(x-.031*f,x+.030*f,-w-.0012,w+.0012,bot-.010,bot+.002,base,.002)
    return g
def GUARD(x0,x1,z0,z1,mat='siyah',hy=.0055,t=.0042,trig='altin'):
    W([(x0,z1),(x0+.002,z0+.012),(x0+.012,z0),(x1-.014,z0),(x1-.002,z0+.012),(x1,z1)],hy,t,mat); x=x0+(x1-x0)*.42; P([(x-.004,z1),(x+.005,z1),(x+.008,z1-.010),(x+.013,z1-.020),(x+.009,z1-.021),(x+.002,z1-.011)],.0033,trig,.0008)
def MAG(x,z0,h,d,w,mat,tilt=0.,curve=0.,ribs=0,base='koyu',rib='siyah'):
    n=8; F=[];R=[]
    for i in range(n+1): t=i/n; z=z0-h*t; c=x+tilt*h*t+curve*h*t*t; F.append((c+d/2,z)); R.append((c-d/2,z))
    P(F+R[::-1],w,mat,.0022); c=x+tilt*h+curve*h; B(c-d/2-.002,c+d/2+.002,-w-.0014,w+.0014,z0-h-.007,z0-h+.002,base,.0016)
    for i in range(ribs):
        t=(i+1)/(ribs+1); z=z0-h*t; c=x+tilt*h*t+curve*h*t*t; B(c-d/2-.0006,c+d/2+.0006,-w-.0009,w+.0009,z-.0016,z+.0016,rib,.0005)
def DOT(x,z,w=.012,h=.015,mat='siyah',lens='g_cyan'):     # little open sight
    B(x-.012,x+.022,-w,w,z,z+.006,mat,.001); o=B(x+.008,x+.019,-w,w,z+.004,z+.006+2*h,mat,.003); c=B(x,x+.03,-w+.0025,w-.0025,z+.0075,z+.0035+2*h,mat,.002); CUT(o,c); B(x+.0125,x+.0137,-w+.002,w-.002,z+.007,z+.0035+2*h,lens,0)
def lib_part(n): PART[0]=n
def canon(p,g,R): return ((np.array(p)-np.array(g))@np.array(R).T)
_g=np.array((.068,.046,-.016)); _r=np.array((.873,-.070,.483)); _r=_r/np.linalg.norm(_r); _s=np.cross((0,0,1.),_r); _s/=np.linalg.norm(_s); _u=np.cross(_r,_s); MINI=tuple(float(v) for v in (np.array((.829,-.001,.226))-_g)@np.array([_r,_s,_u]).T)
def lib_piz(c,r): PIZ[0]=c; PIZ[1]=r
def lib_add(bm,mat): return _add(_mesh(bm),mat)
