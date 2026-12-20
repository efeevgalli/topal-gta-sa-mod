import warnings; warnings.filterwarnings('ignore')
import sys,numpy as np, verify as v; from PIL import Image; from concurrent.futures import ProcessPoolExecutor
if __name__=='__main__':
    v.GG=v.load(); p=v.parts(); names=list(v.E.NAMES); h=[p[names.index('head')]]; V=h[0][0]; m=(V[:,0]>.068)&(V[:,2]>.6)&(V[:,2]<.73)&(abs(V[:,1])<.06); c=V[m].mean(0); print('ear verts',m.sum(),V[m].min(0).round(3),V[m].max(0).round(3)); J=[]
    for q in(p,h): J+=[(q,y,(400,480),c*np.array([1 if y<0 else -1,1,1]) if 0 else c,4600) for y in(-90,-50,-130,0)]
    with ProcessPoolExecutor(6) as ex: I=list(ex.map(v.R,J))
    o=Image.new('RGB',(1600,960)); [o.paste(i,((k%4)*400,(k//4)*480)) for k,i in enumerate(I)]; o.save(sys.argv[1])
