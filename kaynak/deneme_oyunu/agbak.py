import numpy as np,sys,os; from PIL import Image,ImageDraw
sys.path.insert(0,'../cjev'); os.chdir('../cjev'); import hol; from hol import *; d=np.load('hol.npz'); os.chdir('../oyun')
o=[]
for fl in map(int,sys.argv[1:]):
    a=np.load(f'ag{fl}.npz'); X,Y,b,r=a['X'],a['Y'],float(a['base']),a['r'].any(0); st=X[1]-X[0]; Z=[]
    for k in('vp','cp'):
        p=d[k]; p=p[(p[:,2]>b+.42)&(p[:,2]<b+1.6)]; i,j=((p[:,0]-X[0]+st/2)/st).astype(int),((p[:,1]-Y[0]+st/2)/st).astype(int); q=(i>=0)&(i<len(X))&(j>=0)&(j<len(Y)); g=np.zeros(r.shape,bool); g[i[q],j[q]]=1; Z.append(g)
    v,c=Z; n8=lambda m:np.any([np.roll(np.roll(m,a,0),b,1) for a in(-1,0,1) for b in(-1,0,1)],0)
    s=26; im=Image.new('RGB',(len(X)*s,len(Y)*s),(255,255,255)); D=ImageDraw.Draw(im)
    for i in range(len(X)):
        for j in range(len(Y)):
            col=(0,0,0) if v[i,j] and r[i,j] else (90,140,255) if v[i,j] else (255,0,0) if r[i,j] and not n8(v)[i,j] else (255,170,90) if r[i,j] else (235,245,235)
            y=(len(Y)-1-j)*s; D.rectangle([i*s,y,i*s+s-2,y+s-2],fill=col)
            if c[i,j]: D.ellipse([i*s+9,y+9,i*s+15,y+15],fill=(0,200,0))
    for i,x in enumerate(X): 
        if i%5==0: D.text((i*s,2),'%.1f'%x,fill=(200,0,200))
    for j,y in enumerate(Y):
        if j%5==0: D.text((2,(len(Y)-1-j)*s+6),'%.1f'%y,fill=(200,0,200))
    bad=r&~n8(v); print('floor',fl,'red cells (solid in the game, nothing to see):',[(round(X[i],1),round(Y[j],1),'our file' if n8(c)[i,j] else 'NOT ours') for i,j in zip(*np.nonzero(bad))][:60]); im.save(f'ag{fl}.png')
