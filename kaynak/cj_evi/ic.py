from sahne import *
import sahne
build('ic_eski',(2495,-1700),22,area=3,zr=(1000,1040))
for a in YER:
    if (a[3]&255)==3 and np.hypot(a[4][0]-2495,a[4][1]+1700)<22 and 1000<a[4][2]<1040 and IDE[a[2]][0].lower().startswith(('carl','cunt','iwan')):
        L=model(a[2]); P=np.concatenate([x[3] for x in L]).reshape(-1,3); print(a[2],IDE[a[2]],'tris',sum(len(x[3]) for x in L),'world lo',(P.min(0)+a[4]).round(2),'hi',(P.max(0)+a[4]).round(2),sorted({x[1] for x in L}))
