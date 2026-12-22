import sys; sys.argv=['x']
import io,contextlib,numpy as np
from rw import *; from PIL import Image
with contextlib.redirect_stdout(io.StringIO()): from common import *; P=allanim()
an=P['riot/riot_angry']; M=A.world(an,.5)
for p in topal(M):
    im=Image.fromarray(np.array(p['tex'])).convert('RGBA'); a=np.array(im)[...,3]; print(p['name'],im.size,'alpha 0:',(a==0).mean().round(3),'partial',((a>0)&(a<255)).mean().round(3))
    if p['name']=='hair':
        im.save('rn/headtex.png'); al=Image.fromarray(a); o=Image.new('RGB',(im.size[0]*2,im.size[1]),(255,0,255)); o.paste(im.convert('RGB'),(0,0)); o.paste(al.convert('RGB'),(im.size[0],0)); o.resize((1200,600)).save('rn/hh.png')
        w,h=im.size; uv=p['uv'][p['tri']]; c=uv.mean(1); q=a[np.clip((c[:,1]*h).astype(int),0,h-1),np.clip((c[:,0]*w).astype(int),0,w-1)]; print('tris on clear texture',(q<128).sum(),'uv range',p['uv'].min(0),p['uv'].max(0))
        # islands
        import collections; V=np.round(p['V'],5); _,inv=np.unique(V,axis=0,return_inverse=True); inv=inv.ravel(); T=inv[p['tri']]; par=list(range(inv.max()+1))
        def f(x):
            while par[x]!=x: par[x]=par[par[x]]; x=par[x]
            return x
        for t in T: par[f(t[0])]=f(t[1]); par[f(t[1])]=f(t[2])
        g=collections.defaultdict(list)
        for i,t in enumerate(T): g[f(t[0])].append(i)
        for k,v in sorted(g.items(),key=lambda x:-len(x[1]))[:14]: u=p['uv'][p['tri'][v]].reshape(-1,2); X=p['V'][p['tri'][v]].reshape(-1,3); print(len(v),'uv',u.min(0).round(3),u.max(0).round(3),'size',(X.max(0)-X.min(0)).round(3))
