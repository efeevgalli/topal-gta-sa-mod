import io,contextlib,os,numpy as np
from PIL import Image
with contextlib.redirect_stdout(io.StringIO()): from place import *
G={}
def gray(p):
    a=np.array(Image.open(p).convert('RGBA').resize((256,256),Image.BOX)).astype('f4'); return a[...,:3].mean(2)*a[...,3]/255+90*(1-a[...,3]/255)
def cut(g,k,ax):   # how much drawing lies on a cut line: changes along it that also continue across it
    k=int(round(k*256)); 
    if k<4 or k>252: return 0
    s=g[k-3:k+3] if ax else g[:,k-3:k+3].T; return float(np.abs(np.diff(s.mean(0))).sum()/256)
out=[]
for f in sorted(os.listdir('new')):
    n=f[:-4]; t=n.split('@')[0]
    if t not in E or not os.path.exists(f'orig/{n}.png'): continue
    A,B=gray('orig/'+f),gray('new/'+f); S={}
    for m in {x[0] for x in E[t][1]}:
        for V,g in model(m):
            ids=[i for i,x in enumerate(g['mats']) if x[1].lower()==t]; T=g['tri'][np.isin(g['mat'],ids)]
            for q in T:
                u=g['uv'][q]; ar=np.linalg.norm(np.cross(V[q[1]]-V[q[0]],V[q[2]]-V[q[0]]))/2
                if ar<.5: continue
                lo,hi=u.min(0),u.max(0); fl=np.floor(lo+1e-3); bx=tuple(np.round(np.r_[lo-fl,hi-fl],2)); S[bx]=S.get(bx,0)+ar; G.setdefault((n,bx),set()).add(m)
    for bx,ar in S.items():
        for ax,k in((0,bx[0]),(1,bx[1]),(0,bx[2]),(1,bx[3])):
            if not .02<k<.98: continue
            a,b=cut(A,k,ax),cut(B,k,ax)
            if b>3 and b>1.6*a+1: out.append((round((b-a)*min(ar,40),0),n,bx,'uv'[ax],k,round(a,1),round(b,1),sorted(G[(n,bx)])[:2]))
for o in sorted(out,key=lambda o:-o[0])[:60]: print(*o)
