"""light of the rooms measured a little in front of every corner, so nothing hidden behind a picture or a frame turns the wall black
   blender -b --python isikp.py -- gun|gece icev.npz out.npz [samples]"""
import os,sys; _d=os.path.dirname(os.path.abspath(__file__)); _s=open(_d+'/isikic.py',encoding='utf8').read(); __file__=_d+'/isikic.py'
exec(_s[:_s.index("out={}\ndef bake")])
from mathutils.bvhtree import BVHTree; import time; t0=time.time(); SH={'kabuk','mutk'}
S.cycles.samples=int(A_[3]) if len(A_)>3 else 256
L=[(i,k) for i,k in enumerate(K) if k[0] in M and k[2] in '04']; ob('lit',[(z[f'P{i}'],z[f'U{i}'],mat(k[1],0)) for i,k in L])
P=np.concatenate([z[f'P{i}'] for i,_ in L]).astype('f8'); sh=np.concatenate([np.full(len(z[f'P{i}']),k[0] in SH) for i,k in L]); n=np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]); ar=np.linalg.norm(n,axis=1); n/=ar.clip(1e-12)[:,None]
V=P.reshape(-1,3); N=np.repeat(n,3,0); q=np.c_[np.round(V*200),np.round(N*4),np.repeat(sh,3)]; _,inv=np.unique(q,axis=0,return_inverse=True); inv=inv.ravel(); m=inv.max()+1; ct=np.bincount(inv)
av=lambda x:np.stack([np.bincount(inv,x[:,j],m)/ct for j in range(x.shape[1])],1)
v=av(V); nn=av(N); nn/=np.linalg.norm(nn,axis=1).clip(1e-9)[:,None]; s_=av(np.repeat(sh,3)[:,None].astype('f8'))[:,0]>.5; W=np.repeat(ar,3)+1e-9; cw=np.bincount(inv,W,m); C=np.repeat(P.mean(1),3,0); c=np.stack([np.bincount(inv,W*C[:,j],m)/cw for j in range(3)],1)
d=c-v; d-=(d*nn).sum(1)[:,None]*nn; r=np.linalg.norm(d,axis=1).clip(1e-9); p=v+nn*np.where(s_,.04,.012)[:,None]+d/r[:,None]*np.minimum(np.where(s_,.09,.02),r*.6)[:,None]
al=np.concatenate([z[f'P{i}'] for i,k in enumerate(K) if k[0] in M]).astype('f8'); bv=BVHTree.FromPolygons([tuple(x) for x in al.reshape(-1,3)],[(3*i,3*i+1,3*i+2) for i in range(len(al))])
hid=np.zeros(m,bool)
for i in np.nonzero(s_&(abs(nn[:,2])<.6))[0]:                 # a wall corner covered by something thin
    h=[bv.ray_cast(tuple(o+nn[i]*.004),tuple(nn[i]),.17)[0] for o in(v[i],p[i]-nn[i]*np.dot(p[i]-v[i],nn[i]))]; hid[i]=any(x is not None for x in h)
print('corners',m,'covered',hid.sum(),'%.0f s'%(time.time()-t0),flush=True)
# one tiny face at every measuring point; it takes light but gives no shadow
a=np.where(abs(nn[:,2:])<.9,[[0,0,1.]],[[1.,0,0]]); t=np.cross(a,nn); t/=np.linalg.norm(t,axis=1)[:,None]; b=np.cross(nn,t); e=.012; T=np.stack([p+t*e-O,p-t*e*.5+b*e*.87-O,p-t*e*.5-b*e*.87-O],1)
me=bpy.data.meshes.new('pr'); me.from_pydata(T.reshape(-1,3).tolist(),[],[(3*i,3*i+1,3*i+2) for i in range(m)]); o=bpy.data.objects.new('pr',me); S.collection.objects.link(o)
for f in('visible_camera','visible_diffuse','visible_glossy','visible_transmission','visible_volume_scatter','visible_shadow'): setattr(o,f,False)
g_=bpy.data.materials.new('w'); g_.use_nodes=True; nt=g_.node_tree; nt.nodes.clear(); x=nt.nodes.new('ShaderNodeOutputMaterial'); y=nt.nodes.new('ShaderNodeBsdfDiffuse'); nt.links.new(y.outputs[0],x.inputs[0]); me.materials.append(g_)
at=me.color_attributes.new('c','FLOAT_COLOR','CORNER'); me.color_attributes.active_color=at; [x.select_set(False) for x in S.objects]; bpy.context.view_layer.objects.active=o; o.select_set(True); S.render.bake.use_pass_color=False; S.render.bake.use_pass_direct=S.render.bake.use_pass_indirect=True
bpy.ops.object.bake(type='DIFFUSE',target='VERTEX_COLORS'); c=np.zeros(m*12,'f4'); at.data.foreach_get('color',c); c=c.reshape(m,3,4)[...,:3].mean(1).astype('f8'); np.savez(H+'/ham_'+A_[2],c=c,v=v,nn=nn,s=s_,hid=hid,inv=inv)
print('BAKE',np.percentile(c.mean(1),[5,25,50,75,95]).round(3),'%.0f s'%(time.time()-t0),flush=True)
# neighbours on the same surface, also across separately built pieces, so no step in tone where two pieces meet
from mathutils.kdtree import KDTree
I=np.nonzero(s_)[0]; kd=KDTree(len(I)); [kd.insert(tuple(v[i]),int(i)) for i in I]; kd.balance(); A1=[]; B1=[]; D1=[]
for i in I:
    for _,j,d in kd.find_range(tuple(v[i]),.62): A1.append(i); B1.append(j); D1.append(d)
A1,B1,D1=map(np.array,(A1,B1,D1)); k=((nn[A1]*nn[B1]).sum(1)>.95)&(abs(((v[B1]-v[A1])*nn[A1]).sum(1))<.035); A1,B1,D1=A1[k],B1[k],D1[k]; print('neighbours',len(A1),'%.0f s'%(time.time()-t0))
def mean(c,ok,R): u=np.exp(-(D1/R)**2)*ok[B1]; s=np.bincount(A1,u,m); return np.stack([np.bincount(A1,u*c[B1,j],m) for j in range(3)],1)/s.clip(1e-12)[:,None],s>1e-9
ok=~hid; ok&=~(s_&(abs(nn[:,2])<.6)&(c.mean(1)<.004)); hid=~ok
for _ in range(60):
    a,g=mean(c,ok,.4); new=g&~ok
    if not new.any(): break
    c[new]=a[new]; ok|=new
print('left alone',int((~ok).sum())); ok[:]=True
wl=s_&(nn[:,2]<.5); fl=s_&~wl
for _ in range(30): a,g=mean(c,ok,.35); c[hid]=a[hid]
for _ in range(3): a,g=mean(c,ok,.32); c[wl]=.25*c[wl]+.75*np.minimum(a[wl],c[wl]*1.7+.03)
for _ in range(1): a,g=mean(c,ok,.16); c[fl]=a[fl]                             # floors keep the shadows of the furniture
R=c[inv].reshape(-1,3,3); out={}; k=0
for i,_ in L: q=len(z[f'P{i}']); out[f'C{i}']=R[k:k+q]; k+=q
np.savez(H+'/'+A_[2],**out); print('done %.0f s'%(time.time()-t0))
