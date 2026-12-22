"""all shadow meshes of the game, many directions of light: long edges left open by the game's rule and by the corrected one (what hangs at the top end counts, the far end lies under the ground)"""
import colgolge as c, math, random, collections, sys
from multiprocessing import Pool
def one(s):
    nm,a,F,V=s; random.seed(5); N=[]; r=[0,0,0,0,nm]
    for f in F:
        p,q,t=(V[i] for i in f); u=[q[i]-p[i] for i in range(3)]; w=[t[i]-p[i] for i in range(3)]; N.append((u[1]*w[2]-u[2]*w[1],u[2]*w[0]-u[0]*w[2],u[0]*w[1]-u[1]*w[0]))
    for _ in range(60):
        g=random.random()*6.283; h=random.uniform(.2,1); l=(math.cos(g)*math.sqrt(1-h*h),math.sin(g)*math.sqrt(1-h*h),h); old=collections.Counter(); new=collections.Counter(); lit=collections.Counter()
        for f,n in zip(F,N):
            if n[0]*l[0]+n[1]*l[1]+n[2]*l[2]>0:
                for x,y in ((0,1),(1,2),(2,0)):
                    k=(f[x],f[y]); b=(k[1],k[0]); lit[k]+=1
                    if old[k]: old[k]-=1
                    elif old[b]: old[b]-=1
                    else: old[k]+=1
                    if new[b]: new[b]-=1
                    else: new[k]+=1
        for j,E in ((0,old),(1,new)):          # near rim: lit faces plus sides must cancel; a side (a,b) closes one lit edge (a,b)
            o=0
            for k,n in lit.items():
                net=n-lit[(k[1],k[0])]
                if net>0 and E[k]-E[(k[1],k[0])]!=net: o+=1
            r[j]+=o; r[2+j]+=o>0
    return r
if __name__=='__main__':
    with Pool(8) as P: R=P.map(one,c.S,chunksize=4)
    print('models with a hole near the thing: the game',sum(1 for r in R if r[0]),'- corrected',sum(1 for r in R if r[1]),'of',len(R)); print('holes in all: the game',sum(r[0] for r in R),'- corrected',sum(r[1] for r in R)); print([r[4] for r in sorted(R,key=lambda r:-r[0]) if r[0]][:40])
