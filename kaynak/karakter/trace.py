from dress import *
o=build_all(); px=-.0121; last=None
for z in np.arange(.6075,.6040,-.00003):
    hits=[]
    for n,(P,N,uv,F,t) in o.items():
        a,b,c=P[F[:,0]],P[F[:,1]],P[F[:,2]]; D=(b[:,0]-a[:,0])*(c[:,2]-a[:,2])-(c[:,0]-a[:,0])*(b[:,2]-a[:,2]); D=np.where(abs(D)<1e-14,1e-14,D); w1=((px-a[:,0])*(c[:,2]-a[:,2])-(c[:,0]-a[:,0])*(z-a[:,2]))/D; w2=((b[:,0]-a[:,0])*(z-a[:,2])-(px-a[:,0])*(b[:,2]-a[:,2]))/D
        for k in np.nonzero((w1>=0)&(w2>=0)&(w1+w2<=1))[0]:
            w=np.array([1-w1[k]-w2[k],w1[k],w2[k]]); q=w@uv[F[k]]; col=t[int(q[1]%1*t.shape[0]),int(q[0]%1*t.shape[1])].tolist(); hits.append((float(w@P[F[k],1]),n,int(k),(q*[293,520]).round(0).tolist(),col,(w@N[F[k]]).round(2).tolist()))
    h=max(hits); s=(h[1],h[2])
    if s!=last: print(round(float(z),5),round(h[0],4),h[1:]); last=s
