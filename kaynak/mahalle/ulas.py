"""from every candidate on foot to the nearest road or footpath node: flood over the real ground"""
import json,sys,struct,numpy as np,math,heapq,collections; from carp import *; from concurrent.futures import ProcessPoolExecutor
def nodes():
    P=[]
    f,D=img('gta3.img')
    for k in D:
        if k.startswith('nodes') and k.endswith('.dat'):
            b=rd(k); n,nv,np_=struct.unpack_from('<3I',b,0)
            for i in range(n): x,y,z=struct.unpack_from('<3h',b,20+28*i+8); P.append((x/8,y/8,z/8,i<nv))
    return np.array(P)
ND=nodes()
def region(x,y):
    if x>=870 and y>=560: return 'LV'
    if x<-1250 and -1200<y<1600: return 'SF'
    if x>=60 and y<-640: return 'LS'
    if y>=560: return 'COL'
    return 'KIR'
def bad(a):
    x,y=a['x'],a['y']
    return (-120<x<480 and 1680<y<2160) or (-1760<x<-1180 and 180<y<620) or math.dist((x,y),(2486,-1645))<70 or math.dist((x,y),(2495,-1687))<70 or a['z']<2.2
def reach(a,R=70):
    w=W(a['x'],a['y'],a['z'],R); st=1.; s0=(0,0); Z={s0:a['z']}; H=[(0,0,s0,a['z'])]; done={}; near=ND[np.hypot(ND[:,0]-a['x'],ND[:,1]-a['y'])<R+4]; cnt=0; climb={s0:0}
    while H and cnt<2600:
        d,cl,s,z=heapq.heappop(H)
        if s in done: continue
        done[s]=z; cnt+=1; x,y=a['x']+s[0]*st,a['y']+s[1]*st
        if len(near):
            q=(np.hypot(near[:,0]-x,near[:,1]-y)<2.2)&(abs(near[:,2]-z)<1.8)
            if q.any(): return round(d),cl
        for dx,dy in((1,0),(-1,0),(0,1),(0,-1),(1,1),(1,-1),(-1,1),(-1,-1)):
            n=(s[0]+dx,s[1]+dy)
            if n in done: continue
            L=math.hypot(dx,dy)*st; e=np.array([dx,dy,0.])/math.hypot(dx,dy); g=w.ground(x+dx*st,y+dy*st,z,.9,5.); c=0
            t1,_=w.ray((x,y,z+.95),e); t0,_=w.ray((x,y,z+1.6),e)
            if g is None or t1<L+.25 or t0<L+.25:      # something is there: over it with a jump and a climb?
                g=w.ground(x+dx*st,y+dy*st,z,2.0,1.5); t2,_=w.ray((x,y,z+2.15),e); t3,_=w.ray((x,y,z+2.6),e)
                if g is None or t2<L+.25 or t3<L+.25 or g[0]-z<.5: continue
                c=1
            if abs(w.nn[g[1]][2])/(np.linalg.norm(w.nn[g[1]])+1e-9)<.55: continue
            if g[0]<-.6: continue
            heapq.heappush(H,(d+L+c*12+(6 if z-g[0]>2.5 else 0),cl+c,n,g[0]))
    return None
def one(a): return reach(a)
if __name__=='__main__':
    L=[a for a in json.load(open('aday.json')) if not bad(a)]
    for a in L: a['reg']=region(a['x'],a['y'])
    L.sort(key=lambda a:-a['sc']); O=[]
    for reg in('LS','KIR','SF','COL','LV'):
        C=[a for a in L if a['reg']==reg]; S=[]; d=230
        while len(S)<26 and d>30:
            for a in C:
                if len(S)<26 and all(math.dist((a['x'],a['y']),(b['x'],b['y']))>d for b in S): S.append(a)
            d*=.8
        O+=S
    with ProcessPoolExecutor(14) as ex: R=list(ex.map(one,O,chunksize=2))
    for a,r in zip(O,R): a['yol']=r
    json.dump(O,open('aday2.json','w'))
    for reg in('LS','KIR','SF','COL','LV'): Q=[a for a in O if a['reg']==reg]; print(reg,len(Q),'reached',sum(a['yol'] is not None for a in Q),'without climbing',sum(a['yol'] is not None and a['yol'][1]==0 for a in Q))
