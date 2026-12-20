import sys,os,numpy as np; sys.path[:0]=['..','../city']
from PIL import Image,ImageDraw
from dump import R,tc,rd; from dfflib import geos,render,normals
import pickle; M=pickle.load(open('m.pkl','rb'))
def parts(m,src='orig',fix=None):
    g,n=geos(rd(m+'.dff',tc)); g=g[0]; V=g['V']; N=g['N'] if g['N'] is not None and not np.isnan(g['N']).any() else normals(V,g['tri'])
    ax=np.argsort(-np.ptp(V,0)); return g,V,N
def axes(m):
    g,V,N=parts(m); return np.ptp(V,0),V.min(0),V.max(0)
def mats(m):
    from dffls import walk as w
    b=rd(m+'.dff',tc); import re
    return [x[0] for x in M[m]]
def shot(m,src='orig',yaw=0,size=(220,440),P=None,names=None):
    g,V,N=parts(m); P_=V if P is None else P
    # model axes -> right,front,up  (x up, y front, z right) found from the player model
    from maps import maps; A=maps(m)['A']*np.array([[-1],[1],[1]]); Q=(P_@A.T); n=N@A.T; Q[:,:2]*=-1; n[:,:2]*=-1; Q[:,0]*=1
    c=(Q.min(0)+Q.max(0))/2; s=size[1]/1.98; out=[]; nm=names or order(m); nm=nm*(int(g['mat'].max())+1) if len(nm)==1 else nm
    for i,t in enumerate(nm):
        p=f'{src}/{m}__{t}.png'; p=p if os.path.exists(p) else f'orig/{m}__{t}.png'
        out.append((Q,n,g['uv'],g['tri'][g['mat']==i],np.array(Image.open(p).convert('RGBA'))))
    return render(out,yaw,size,c,s)
def order(m):
    b=rd(m+'.dff',tc); L=[]
    import struct,re
    for t in [x[0] for x in M[m]]:
        i=b.lower().find(t.lower().encode()+b'\0'); L.append((i,t))
    return [t for i,t in sorted(L)]
OR,SG=(2,1,0),(1,1,1)
if __name__=='__main__':
    for m in ('ballas1','swat','smoke','lsv3'): print(m,axes(m),order(m))
