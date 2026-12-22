"""which part of the drawing makes the line: every part is switched off for a moment, the strength of the line is measured on a picture"""
import sys,re,time,numpy as np; from dene import g; import cizgi; from PIL import Image
def guc(n,L):
    a=np.asarray(Image.open(cizgi.T+n+'.bmp').convert('RGB')).astype(np.float32).mean(2); h,w=a.shape; o=[]
    for (x0,x1) in L:
        ys=np.arange(20,1000); best=0
        for s in range(-3,4):
            for e in range(-3,4):
                xs=(x0+s+(x1+e-x0-s)*ys/(h-1)); k=np.round(xs).astype(int); ok=(k>8)&(k<w-8); y=ys[ok]; k=k[ok]
                d=(np.minimum(a[y,k-4],a[y,k+4])-a[y,k])/np.maximum(4,a[y,k-4]); best=max(best,float(np.median(d)))
        o.append(round(100*best,1))
    return o
