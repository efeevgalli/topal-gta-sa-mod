from sustur import *
from concurrent.futures import ThreadPoolExecutor
import math,struct,ctypes
VW=(0.93361,0.525156)
def axes(h,p):
    a=math.radians(h); f=np.array([math.sin(a)*math.cos(p),math.cos(a)*math.cos(p),math.sin(p)]); r=np.array([math.cos(a),-math.sin(a),0]); return f,r,np.cross(r,f)
def ray(h,p,x,y): 
    f,r,u=axes(h,p); return f+r*VW[0]*(2*x/2560-1)+u*VW[1]*(1-2*y/1440)
def cam(C,h,p):
    f,_,_=axes(h,p); T=np.array(C)+5*f; return 'op 015F %f %f %f 0.0 0.0 0.0\nop 0160 %f %f %f 2\n'%(*C,*T)
if __name__=='__main__':
    g('op 01B6 10\nop 00C0 21 30',3); S=[(d,h) for d in ((0,0,0),(1,0,0),(0,1,0),(0,0,.6)) for h in (90,120,210)]
    for i,(d,h) in enumerate(S): g(cam((2322+d[0],68.5+d[1],27.4+d[2]),h,-.35)+f'wait 150\nshot q{i}',6)
    t=g('r 8D5038 f\nr C1703C\nr C3EFA4 f',3); print(t.replace('\n',' '))
    with ThreadPoolExecutor(6) as E: R=list(E.map(lambda i: cizgi.find(cizgi.T+f'q{i}.bmp',5),range(len(S))))
    for (d,h),z in zip(S,R):
        for q in z:
            if q[0]<.45 or min(abs(q[1]-t) for t in (0,90,180))<5: continue
            a,b=[ray(h,-.35,*p) for p in q[3]]; n=np.cross(a,b); n/=np.linalg.norm(n); n*=np.sign(n[0]) or 1; print(d,h,'%.0f%%'%(100*q[0]),'plane',n.round(3),q[3])
