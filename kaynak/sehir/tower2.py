import io,contextlib,numpy as np,hashlib
with contextlib.redirect_stdout(io.StringIO()): from gap2 import *; from big import textures,decode; from idx import rd,toc
from PIL import Image
tc=toc(); NM=[name(r) for r in I]; j0=NM.index('wellsfargo1_lan'); c=XY[j0]
def wt(j):
    R=rot(I[j][5:9]).T; return [(P@R+XY[j],n@R,a,t) for P,n,a,t in tris(NM[j]) if a>4 and abs(n[2])<.3]
A=wt(j0); P=np.array([t[0].mean(0) for t in A]); N_=np.array([t[1] for t in A])
print('tower faces',len(A))
for j in np.where(np.hypot(*(XY-c)[:,:2].T)<160)[0]:
    try: B=wt(j)
    except Exception: continue
    if not B or (j!=j0 and np.ptp(np.concatenate([b[0] for b in B])[:,2])<40): continue
    h=[]
    for p,n,a,t in B:
        d=(P-p.mean(0))@n; lat=np.linalg.norm((P-p.mean(0))-d[:,None]*n,axis=1); k=(N_@n>.97)&(abs(d)<1.5)&(lat<8); 
        if j==j0: k&=np.array([x[3]!=t for x in A])
        if k.any(): h.append(d[k][abs(d[k]).argmin()])
    print(NM[j],ide.get(NM[j]),'faces',len(B),'on the tower wall',len(h),'gap median',round(float(np.median(np.abs(h))),2) if h else '-','max',round(float(np.max(np.abs(h))),2) if h else '-',sorted({b[3] for b in B})[:6])
# is my rebuilt lanlod.txd identical for these textures?
o={t['name'].lower():t for t in textures(rd('lanlod.txd',tc))}; b1=rd('lanlod.txd',tc); b2=open('out/lanlod.txd','rb').read(); n={t['name'].lower():t for t in textures(b2)}
for k in('lanskyscra1_lod','lanbonavwall1_lod'):
    print(k,'same picture as the original:',np.array_equal(np.array(decode(b1,o[k])),np.array(decode(b2,n[k]))))
for q in ('lanblokc.txd','lanlod.txd'):
    b=rd(q,tc)
    for t in textures(b):
        if 'skyscra1' in t['name'].lower(): im=decode(b,t).convert('RGBA'); print(q,t['name'],im.size,'alpha min/mean',np.array(im)[...,3].min(),round(float(np.array(im)[...,3].mean())))
im=Image.open('CALISMA/5.webp').convert('RGB').crop((1090,50,1420,460)); im.resize((990,1230),Image.LANCZOS).save('zz.png')
