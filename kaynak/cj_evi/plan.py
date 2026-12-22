from sahne import *
from PIL import Image,ImageDraw
for a in YER:
    if (a[3]&255)in(3,13) and np.hypot(a[4][0]-2495,a[4][1]+1700)<16 and 1008<a[4][2]<1030: print(a[0],a[1],a[2],IDE[a[2]][:2],np.round(a[4],2).tolist(),np.round(a[5],2).tolist())
Sg={}
for mid in(14476,14471):
    a=[a for a in YER if a[2]==mid][0]
    for t,tx,c,P,U,K in model(mid): Sg.setdefault(tx,[]).append(P@rot(a[5]).T+a[4])
SC=60; X0,Y1=2489.5,-1687; W,H=int(12.7*SC),int(26.5*SC); o=Image.new('RGB',(W*3+20,H),(255,255,255)); d=ImageDraw.Draw(o); C={}
import colorsys
for j,h in enumerate((1014.6,1018.4,1020.4)):
    for i,(tx,L) in enumerate(Sg.items()):
        col=tuple(int(255*v) for v in colorsys.hsv_to_rgb(i*.381%1,1,.7)); C[tx]=col; P=np.concatenate(L)
        for T in P:
            q=[]
            for a,b in((0,1),(1,2),(2,0)):
                za,zb=T[a][2],T[b][2]
                if (za-h)*(zb-h)<0: q.append(T[a]+(T[b]-T[a])*(h-za)/(zb-za))
            if len(q)==2: d.line([((p[0]-X0)*SC+j*(W+10),(Y1-p[1])*SC) for p in q],fill=col,width=3)
    for g in range(2490,2502): d.text(((g-X0)*SC+j*(W+10),2),str(g),fill=0)
    for g in range(-1713,-1687): d.text((j*(W+10),(Y1-g)*SC),str(g),fill=0)
for i,(t,c) in enumerate(C.items()): d.text((W*2+300,H-30-i*14),t,fill=c)
o.save('rn/plan.png')
for tx,L in Sg.items():
    P=np.concatenate(L); n=np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]); s=n[:,2]/np.linalg.norm(n,axis=1).clip(1e-9); zz=P.mean(1)[:,2]; print(tx,len(P),'z',P[...,2].min().round(2),P[...,2].max().round(2),'floor z',sorted({float(v) for v in zz[s>.9].round(1)})[:8],'ceil z',sorted({float(v) for v in zz[s<-.9].round(1)})[:8])
