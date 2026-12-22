"""hiding places near things the game itself puts within reach: walk from there over the real ground, look for corners"""
import json,sys,numpy as np,math; from carp import *; from concurrent.futures import ProcessPoolExecutor
def region(x,y):
    if x>=870 and y>=600: return 'LV'
    if -1300>x and -1200<y<1600 and x<-1250: return 'SF'
    if x>=100 and y<-900 and x>50: return 'LS'
    if y>=560: return 'COL'
    return 'KIR'
def base():
    L=json.load(open('../mis/esya.json')); B=[(a[1],a[2],a[3],'esya%d'%a[4]) for a in L if a[5]==0 and a[0] in(0x213,0x32B)]+[(a[1],a[2],a[3],'nal') for a in L if a[0]==0x959]
    B+=[(a[4][0],a[4][1],a[4][2],'yazi') for a in YER if a[2] in IDE and (a[2]==1490 or 1524<=a[2]<=1531) and a[4][2]<900]
    o=[]; 
    for b in B:
        if b[2]>900 or b[2]<1 or (abs(b[0])<1 and abs(b[1])<1): continue
        if all(math.dist(b[:3],q[:3])>12 for q in o): o.append(b)
    return o
def walk(w,p,q,step=.4):
    """on foot from p to q in a straight line: heights at every step, None when something is in the way"""
    d=np.array(q[:2])-p[:2]; L=np.hypot(*d); d=d/L; z=p[2]; k=0
    while k<L:
        s=min(step,L-k)
        for h in(.55,1.3):
            t,_=w.ray((p[0]+d[0]*k,p[1]+d[1]*k,z+h),(d[0],d[1],0))
            if t<s+.35: return None
        k+=s; g=w.ground(p[0]+d[0]*k,p[1]+d[1]*k,z,.6,.9)
        if g is None or abs(g[0]-z)>.5: return None
        n=w.nn[g[1]]; 
        if abs(n[2])/(np.linalg.norm(n)+1e-9)<.7: return None
        z=g[0]
    return z
def find(b):
    w=W(b[0],b[1],b[2],24); g=w.ground(b[0],b[1],b[2],1.,4.)
    if b[3]=='yazi':      # a wall: step off it, to the side that has ground
        g=None
        for k in range(16):
            a=k*math.pi/8; x,y=b[0]+math.cos(a)*1.3,b[1]+math.sin(a)*1.3; t,_=w.ray((b[0]+math.cos(a)*.15,b[1]+math.sin(a)*.15,b[2]),(math.cos(a),math.sin(a),0))
            if t<1.6: continue
            q=w.ground(x,y,b[2],.3,3.2)
            if q and .5<b[2]-q[0]: g=q; b=(x,y,b[2],b[3]); break
    if g is None: return None
    p0=np.array([b[0],b[1],g[0]]); best=None; R=[]
    if p0[2]<.6: return None
    for r in(3.5,5,7,9,11.5,14):
        for k in range(20):
            a=k*math.pi/10+r; x,y=b[0]+math.cos(a)*r,b[1]+math.sin(a)*r; z=walk(w,p0,(x,y))
            if z is None: continue
            hit=[]; 
            for j in range(16): t,_=w.ray((x,y,z+.45),(math.cos(j*math.pi/8),math.sin(j*math.pi/8),0)); hit.append(t)
            hit=np.array(hit); 
            if hit.min()<.42: continue
            nearw=(hit<1.5).sum(); 
            if not 4<=nearw<=11: continue
            up,_=w.ray((x,y,z+.3),(0,0,1)); 
            if up<2.1: continue
            g2=w.ground(x,y,z,.5,.6); nm=w.N[g2[1]]
            sc=nearw+(2 if up<30 else 0)+min(r,8)*.15-(3 if 'road' in nm else 0); R.append((sc,x,y,z,int(nearw),float(min(up,99)),nm,r))
    if not R: return None
    R.sort(reverse=True); return [dict(sc=float(s),x=float(x),y=float(y),z=float(z),nw=n,up=u,nm=str(nm),r=r,base=b[3],reg=region(x,y)) for s,x,y,z,n,u,nm,r in R[:3]]
if __name__=='__main__':
    B=base(); print('starting points',len(B)); 
    with ProcessPoolExecutor(12) as ex: L=[r for r in ex.map(find,B,chunksize=4) if r]
    L=[a for r in L for a in r]; json.dump(L,open('aday.json','w')); import collections; print('found',len(L),collections.Counter(a['reg'] for a in L))
