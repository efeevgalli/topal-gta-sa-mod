import warnings; warnings.filterwarnings('ignore')
import numpy as np,measure; from dress import *
measure.apply(); d=dict(np.load('bl/human_final.npz')); X,W,ids,Jp=pose(d); F=d['F']; U=d['U']
for f in(2,3,5,1): print('finger',f,[X[d[f'g_joint-l-finger-{f}-{k}']].mean(0).round(3).tolist() for k in(1,2,3,4)])
c=X[F].mean(1); fb=d['g_body'][F].all(1); hw=W[:,[ids.index(k) for k in(34,35,36)]].sum(1)
L=fb&(hw[F]>.5).all(1); Rr=fb&(W[:,[ids.index(k) for k in(24,25,26)]].sum(1)[F]>.5).all(1); E=d['g_ears'][F].all(1); Nl=d['g_fingernails'][F].all(1); print('tris hand L',L.sum(),'R',Rr.sum(),'ears',E.sum(),'ears in body',(E&fb).sum(),'nails',Nl.sum(),'nails in body',(Nl&fb).sum())
im=Image.new('RGB',(1600,800),'white'); D=ImageDraw.Draw(im)
def draw(m,col,bx,ox):
    u=U[m]; lo=u.reshape(-1,2).min(0); hi=u.reshape(-1,2).max(0); print(col,lo.round(3),hi.round(3)); lo,hi=bx if bx else (lo,hi)
    for t in u: D.polygon([((p[0]-lo[0])/(hi-lo).max()*780+ox,790-(p[1]-lo[1])/(hi-lo).max()*780) for p in t],outline=col)
    return lo,hi
bx=draw(L,'black',None,0); draw(L&Nl,'red',bx,0); draw(Rr,'black',None,800) if 0 else None
le=E&(c[:,1]>0); draw(le,'blue',None,800); draw(E&(c[:,1]<0),'gray',None,800) if 0 else None
print('right hand bbox',U[Rr].reshape(-1,2).min(0),U[Rr].reshape(-1,2).max(0),'left ear',U[le].reshape(-1,2).min(0),U[le].reshape(-1,2).max(0),'right ear',U[E&(c[:,1]<0)].reshape(-1,2).min(0),U[E&(c[:,1]<0)].reshape(-1,2).max(0)); im.save('out/uv.png')
P=lambda f,c:(X[:,[1,0,2]],out_n(X,F[fb])[:,[1,0,2]],np.zeros((len(X),2)),f,clay.flat(c))
if __name__=='__main__':
    c0=X[L.nonzero()[0]] if 0 else np.array([.49,.04,-.11]); pr=[P(F[L],(200,152,124)),P(F[L&Nl],(230,190,170))]; sheet(pr,[(y,c0,2600) for y in(0,90,180,270)],(400,560),None,None,'out/hand_new.png')
