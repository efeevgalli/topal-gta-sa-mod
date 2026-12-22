"""finds thin dark lines that run straight across the whole picture: python cizgi.py names... ; prints how much of the way each one covers"""
import sys, numpy as np
from PIL import Image
T='D:/GTASA_Yedek/Topal_deneme_oyun/resim/'
def find(f,show=3):
    g=np.asarray(Image.open(f).convert('RGB')).astype(np.float32).mean(2); h,w=g.shape; k=max(2,round(w/900)); d=np.zeros_like(g)
    a=np.minimum(g[:,:-2*k],g[:,2*k:])-g[:,k:-k]; d[:,k:-k]=a; b=np.minimum(g[:-2*k],g[2*k:])-g[k:-k]; e=np.zeros_like(g); e[k:-k]=b
    m=(d>np.maximum(1.5,g*.05))|(e>np.maximum(1.5,g*.05)); y,x=np.nonzero(m); s=np.random.default_rng(1).permutation(len(x))[:60000]; q=len(s)/max(1,len(x)); X=x[s].astype(np.float32); Y=y[s].astype(np.float32); R=[]
    for t in np.arange(0,180,.1):
        c,sn=np.cos(np.radians(t)),np.sin(np.radians(t)); r=np.bincount(np.round(X*c+Y*sn).astype(int)+w+h,minlength=2*(w+h)); i=int(r.argmax()); n=r[i]/q; rho=i-w-h
        # length of that line inside the picture
        P=[]; 
        if abs(sn)>1e-6: P+=[(xx,(rho-xx*c)/sn) for xx in (0,w-1)]
        if abs(c)>1e-6: P+=[((rho-yy*sn)/c,yy) for yy in (0,h-1)]
        P=[p for p in P if -1<=p[0]<=w and -1<=p[1]<=h]
        if len(P)<2: continue
        L=max(abs(P[0][0]-p[0])+abs(P[0][1]-p[1]) if 0 else max(abs(P[0][0]-p[0]),abs(P[0][1]-p[1])) for p in P)
        if L>h*.6: R.append((n/L,round(t,1),rho,[(int(a),int(b)) for a,b in P[:2]]))
    R.sort(reverse=True); O=[]
    for z in R:
        if all(abs(z[1]-o[1])>1.5 or abs(z[2]-o[2])>40 for o in O): O.append(z)
        if len(O)>=show: break
    return O
if __name__=='__main__':
    for n in sys.argv[1:]:
        print(n,[('%.0f%%'%(100*z[0]),z[1],z[3]) for z in find(n if '.' in n else T+n+'.bmp')])
