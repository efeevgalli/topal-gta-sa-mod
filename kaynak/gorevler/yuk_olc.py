"""the careful-driving step with four kinds of drivers: share of wins on the first try and within three (each loss makes it easier)"""
import random,math,sys
from concurrent.futures import ProcessPoolExecutor
D={'careful':(13,6.5,7,6,.3,0),'ordinary':(17,9,11,8,.6,.012),'quick':(23,12,15,10,1,.03),'like the log':(27.5,14.5,17.5,11.5,1.2,.05),'reckless':(32,17,20,13,1.4,.07)}      # m/s straight, m/s in corners, braking, pulling away, bumps, touches a second
def path(who,seed,L=360,tau=7.):
    v,vc,brake,acc,bump,hit=D[who]; r=random.Random(seed*7+len(who)); corners=sorted(r.sample(range(30,L-15),r.choice((2,3,3,4)))); fa=[0,0]; fz=0; sp=0; dt=1/30; ti=x=turn=th=0; ci=0; pv=(0,0); out=[]; R=10; q=1
    while x<L and ti<120:
        want=v
        if turn>0: want=vc
        else:
            n=corners[ci] if ci<len(corners) else L; stop=vc if n!=L else 3; want=min(v,math.sqrt(stop**2+2*brake*max(n-x,.01)))
        sp+=max(-brake*1.15,min(acc,(want-sp)/dt))*dt; om=0
        if turn>0: om=q*sp/R; turn-=abs(om)*dt
        elif ci<len(corners) and x>=corners[ci]: turn=math.pi/2*r.uniform(.7,1.05); q=r.choice((-1,1)); R=r.uniform(9,15); ci+=1
        else: om=r.gauss(0,.05)
        th+=om*dt; x+=sp*dt; ti+=dt; vx,vy=sp*math.cos(th),sp*math.sin(th); K=min(1,dt*tau); fa[0]+=((vx-pv[0])/dt-fa[0])*K; fa[1]+=((vy-pv[1])/dt-fa[1])*K; pv=(vx,vy)
        if r.random()<dt/6: fz+=r.uniform(4,14)*bump*sp/15
        fz*=1-K; out.append((math.hypot(*fa),fz,r.uniform(20,90) if r.random()<dt*hit else 0))
    return out
def lost(p,s,lim,k1,cap,zl,kz,kh):
    m=0
    for i,(l,z,h) in enumerate(p):
        m+=s*((min(l-lim,cap)*k1/30 if l>lim else 0)+(min(z-zl,cap)*kz/30 if z>zl else 0)+h*kh)
        if m>=100: return i/30
    return 0
def run(a):
    who,s,P=a; ps=[path(who,i) for i in range(260)]; w=[sum(not lost(p,s/(1+.22*f),*P) for p in ps)/len(ps) for f in(0,1,2,3)]; return who,s,P,w[0],1-(1-w[0])*(1-w[1])*(1-w[2]),(1-w[0])*(1-w[1])*(1-w[2])*(1-w[3])
if __name__=='__main__':
    S=[(7,2.1,99,9,1.6,.28),(8.5,1.7,10,12,1.2,.2),(9,1.6,10,12,1.2,.2),(9.5,1.6,10,12,1.2,.2),(10,1.6,9,12,1.2,.2)]
    with ProcessPoolExecutor(10) as ex: R=list(ex.map(run,[(w,s,P) for P in S for s in(.85,1.3,1.7) for w in D]))
    for P in S:
        print('limit',P)
        for s in(.85,1.3,1.7): print('   ',s,'  '.join(f'{w} {a*100:.0f}/{b*100:.0f}' for w,q,p,a,b,z in R if q==s and p==P),' | four losses in a row, like the log: %.0f %%'%[z*100 for w,q,p,a,b,z in R if q==s and p==P and w=='like the log'][0])
