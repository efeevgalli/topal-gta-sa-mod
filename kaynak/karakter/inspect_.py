from dress import *
V_=[('yaka on',0,(0,.06,.47),2300),('yaka 35',35,(0,.06,.47),2300),('yaka yan',90,(0,.02,.49),2300),('yaka arka',180,(0,-.03,.49),2300),('yaka -35',-35,(0,.06,.47),2300),('agiz',15,(0,.1,.602),6000),
    ('topuk arka',180,(0,-.05,-.97),1100),('topuk capraz',140,(.15,-.03,-.97),1500),('ayak on',20,(0,.08,-.97),1100),('ayak ucu',-30,(.17,.15,-.99),1800),('kol alti',0,(.2,.0,.28),1600),('etek',30,(0,.05,-.12),1300),
    ('gozluk',0,(0,.1,.675),2700),('gozluk yan',75,(0,.05,.675),2700),('kulak',110,(0,0,.66),2500),('tepe',150,(0,0,.70),1700),('el',60,(.5,.0,-.08),2200),('bel arka',180,(0,-.05,-.12),1200)]
def grid(o,out):
    p=list(o.values()); s=(420,360); rows=[sheet(p,[(y,c,k) for _,y,c,k in V_[i:i+6]],s,None,None,None) for i in(0,6,12)]; im=Image.new('RGB',(2520,1080)); [im.paste(r,(0,360*i)) for i,r in enumerate(rows)]; im.save(out)
if __name__=='__main__':
    o=build_all(); grid(o,f'{H}/skin/inspect.png')
    sys.exit()
    P,N,uv,F,t=o['head']; dk=np.load(f'{H}/bl/marks.npz')['dark']
    for px in(-.012,-.006,.008,.012):
        seen=[]
        for z in np.arange(.6080,.6035,-.00004):
            a,b,c=P[F[:,0]],P[F[:,1]],P[F[:,2]]; D=(b[:,0]-a[:,0])*(c[:,2]-a[:,2])-(c[:,0]-a[:,0])*(b[:,2]-a[:,2]); D=np.where(abs(D)<1e-14,1e-14,D); w1=((px-a[:,0])*(c[:,2]-a[:,2])-(c[:,0]-a[:,0])*(z-a[:,2]))/D; w2=((b[:,0]-a[:,0])*(z-a[:,2])-(px-a[:,0])*(b[:,2]-a[:,2]))/D; h=np.nonzero((w1>=0)&(w2>=0)&(w1+w2<=1))[0]
            if not len(h): print('gap',px,z); continue
            y=a[h,1]*(1-w1[h]-w2[h])+b[h,1]*w1[h]+c[h,1]*w2[h]; k=h[y.argmax()]; u=(uv[F[k]]*[293,520]); q=u[0]*(1-w1[k]-w2[k])+u[1]*w1[k]+u[2]*w2[k]; col=t[int(min(q[1],519)),int(min(q[0],292)),:3]
            if col.mean()>125 and col[0]>col[2]*1.25: seen.append((round(float(z),4),round(float(y.max()),4),q.round(0).tolist(),dk[F[k]].tolist(),col.tolist()))
        print(px,seen[:3],len(seen))
