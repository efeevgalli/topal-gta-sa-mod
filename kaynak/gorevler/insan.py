"""the small games with a player who is late and makes mistakes: share of the first tries that are won, and the seconds they take"""
import random,math
def kilit(n,w,sd,f0=0,zor=1):
    if not zor: w*=.75
    tol=(.1 if zor else .13)*(1+.22*f0); f=[.25+random.randrange(50)*.01 for _ in range(n)]; P=lambda i,t:.5+.46*math.sin(t*(2+.45*i)*w+i*1.7); t=0.;pos=err=0
    while t<45:
        t+=random.uniform(.5,1.0)
        while abs(P(pos,t)-f[pos])>.03:
            t+=.005
            if t>45: return 0,t
        q=t+random.gauss(0,sd); t=max(t,q)
        if abs(P(pos,q)-f[pos])<tol: pos+=1
        else: err+=1; pos=max(0,pos-1)
        if pos>=n: return 1,t
        if err>=5: return 0,t
    return 0,t
def nabiz(n,sd,f0=0,zor=1):
    v=0.;w=1.15 if zor else .95;t=0.;pos=err=0;k=1
    while 1:
        d=(k*.95-v)/(w*(1+pos*.02)); t+=d; v=k*.95; e=random.gauss(0,sd)*w*(1+pos*.02)
        if k>0:
            if abs(e)<.15*(1+.22*f0) and random.random()>.02: pos+=1
            else: err+=1
        k+=1
        if pos>=n: return 1,t
        if err>=5 or t>60: return 0,t
def hafiza(n,p,f0=0):
    p/=1+.22*f0*1.6
    L=3;err=0;t=0.
    while 1:
        t+=.9+L*.43+L*.45
        if all(random.random()>p*(1+.12*max(0,L-4)) for _ in range(L)):
            if L>=n: return 1,t
            L+=1
        else:
            err+=1
            if err>=3: return 0,t
def denge(s,lag,zor=1):
    v=.08;w=0.;t=0.;m=best=0;dt=1/30;H=[(v,w)]*30;ph=random.random()*9
    L=int(lag/dt)
    while t<60:
        pv,pw=H[-1-L]; e=pv+pw*.42+random.gauss(0,.05); u=(-2.5 if e>.09 else 2.5 if e<-.09 else 0)
        a=v*(2.7 if zor else 2)+math.sin((t+ph)*1.3)*.55+math.sin((t+ph)*3.1)*.4+u; w+=a*dt; w*=1-dt*.9; v+=w*dt; t+=dt
        if abs(v)>=1: v=math.copysign(.99,v); w=0; m+=dt*90
        if abs(v)<.33: best+=dt
        elif abs(v)>.7: m+=dt*22
        H.append((v,w))
        if best>=s: return 1,t
        if m>=100: return 0,t
    return 0,t
def sifre(n,tries,slip):
    import itertools
    A=list(itertools.permutations(range(6),n)); code=random.choice(A); C=A[:]; k=0
    def mk(g,c): return tuple(2 if g[i]==c[i] else 1 if g[i] in c else 0 for i in range(n))
    while k<tries:
        g=random.choice(C if random.random()>slip else A); k+=1
        if g==code: return 1,k*8.
        r=mk(g,code); C=[c for c in C if mk(g,c)==r and c!=g] or A
    return 0,k*8.
def run(nm,f,*a):
    r=[f(*a) for _ in range(1500)]; w=sum(x[0] for x in r)/len(r); print(f'{nm:34s} won {w*100:5.1f}%   {sum(x[1] for x in r)/len(r):5.1f} s')
random.seed(4)
def zincir(nm,f,*a):
    R=[]
    for _ in range(1500):
        k=0;t=0
        while 1:
            w,q=f(*a,min(k,3)); t+=q; k+=1
            if w or k>9: break
        R.append((k,t))
    print(f'{nm:28s} first try {sum(k==1 for k,_ in R)/15:5.1f}%  within three {sum(k<4 for k,_ in R)/15:5.1f}%  mean {sum(t for _,t in R)/len(R):5.1f} s')
for who,sd,p,lag,slip in(('good',.045,.02,.2,.05),('average',.07,.05,.28,.25),('weak',.1,.09,.36,.5)):
    print('---',who)
    for n,w in((3,1.4),(4,1.7),(4,1)): zincir(f'lock {n} pins x{w}',kilit,n,w,sd)
    for n in(12,16,18): zincir(f'heart {n}',nabiz,n,sd)
    for n in(6,7,8): zincir(f'memory {n}',hafiza,n,p)
