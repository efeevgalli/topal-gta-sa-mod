# Topal silah sesleri - sentez araclari (numpy)
import numpy as np, zlib
SR=44100
def T(n): return np.arange(n)/SR
def N(s): return int(round(s*SR))
def rng(k): return np.random.default_rng(zlib.crc32(str(k).encode()))
def db(x): return 10**(x/20)
def fftfilt(x,H,pad=4096):
    n=len(x)+pad; m=1<<int(np.ceil(np.log2(n))); X=np.fft.rfft(x,m); f=np.fft.rfftfreq(m,1/SR); return np.fft.irfft(X*H(f),m)[:len(x)]
def _bw(f,fc,o): return 1/np.sqrt(1+(np.maximum(f,1e-6)/fc)**(2*o))
def lp(x,fc,o=2): # min-phase-ish: cascade one-pole
    H=lambda f:1/(1+1j*f/fc)**o
    return fftfilt(x,H)
def hp(x,fc,o=2): return fftfilt(x,lambda f:((1j*f/fc)/(1+1j*f/fc))**o)
def bp(x,fc,q=2): return fftfilt(x,lambda f:(1j*f/fc/q)/(1+1j*f/fc/q-(f/fc)**2),16384)
def peq(x,fc,g,q=1): # tepe EQ, g dB
    A=db(g/2); return fftfilt(x,lambda f:(1-(f/fc)**2+1j*f/fc*A/q)/(1-(f/fc)**2+1j*f/fc/(A*q)))
def tfn(d,fn,k,w=256): # zaman-frekans zarfli gurultu
    n=N(d); h=w//4; r=rng(k); L=n+2*w; x=r.standard_normal(L); win=np.hanning(w+1)[:w]; out=np.zeros(L); f=np.fft.rfftfreq(w,1/SR); f[0]=f[1]*.5
    i=np.arange(0,L-w,h); X=np.fft.rfft(x[i[:,None]+np.arange(w)]*win,axis=1); t=(i-w/2)[:,None]/SR  # pencere ortasi 0'a hizali
    M=fn(np.maximum(t,0),f[None,:])*(t>-w/2/SR); Y=np.fft.irfft(X*M,w,axis=1)*win
    for a,y in zip(i,Y): out[a:a+w]+=y
    return out[w:w+n]/1.5
def exn(d,k,sp,tau,a=.45,w=256): # bant bant sonen gurultu; sp: [(hz,db)...] ; tau(f)=tau*(500/f)^a
    fx=np.log2([p[0] for p in sp]); gy=[p[1] for p in sp]
    return tfn(d,lambda t,f:db(np.interp(np.log2(f),fx,gy))*np.exp(-t/(tau*(500/f)**a)),k,w)
def env(n,a,tau,h=0): t=T(n); return np.minimum(1,t/max(a,1e-5))*np.exp(-np.maximum(0,t-a-h)/tau)
def sweep(d,f0,f1,tf,tau,ph=0,a=.0008): # inen sinus
    n=N(d); f=f1+(f0-f1)*np.exp(-T(n)/tf); return np.sin(2*np.pi*np.cumsum(f)/SR+ph)*env(n,a,tau)
def modes(d,L,k=None,a=.0004): # L: (hz,seviye,tau)
    n=N(d); t=T(n); y=np.zeros(n); r=rng(k or 'm')
    for f,g,tau in L: y+=g*np.sin(2*np.pi*f*t+r.uniform(0,6.28))*np.exp(-t/tau)
    return y*np.minimum(1,t/a)*np.minimum(1,(d-t)/min(.03,d*.3)).clip(0)
def metal(d,f0,tau,k,m=14,sp=1.0,br=.75): # uyumsuz kipler (cubuk/levha)
    r=rng(k); R=np.array([1,2.756,5.404,8.933]); L=[]
    for i in range(m):
        b=R[i%4]*(1+.35*(i//4))*r.uniform(.94,1.06); f=f0*b**sp
        if f<17000: L.append((f,br**i*r.uniform(.5,1),tau*(f0/f)**.55*r.uniform(.7,1.2)))
    return modes(d,L,k)
def wood(d,f0,k,tau=.03): r=rng(k); return modes(d,[(f0*q*r.uniform(.98,1.02),g,tau*u) for q,g,u in ((1,1,1),(1.58,.6,.7),(2.42,.5,.5),(3.3,.3,.4),(4.6,.2,.3),(6.1,.12,.2))],k)
def click(k,hz=3500,d=.02,tau=.0025,q=1.2): n=N(d); return bp(rng(k).standard_normal(n)*env(n,.0002,tau),hz,q)
def put(y,x,t,g=1.0):
    i=N(t)
    if i+len(x)>len(y): y=np.concatenate([y,np.zeros(i+len(x)-len(y))])
    y=y.copy(); y[i:i+len(x)]+=g*x; return y
def mix(*p): # (dizi,saniye,kazanc)
    n=max(N(t)+len(x) for x,t,g in p); y=np.zeros(n)
    for x,t,g in p: i=N(t); y[i:i+len(x)]+=g*x
    return y
def nrm(x,p=1.0): return x*(p/max(np.abs(x).max(),1e-9))
def drive(x,g,mixd=1.0): # yumusak kirpma, dc'siz
    x=nrm(x); y=np.tanh(g*x)/np.tanh(g); return hp(y*mixd+x*(1-mixd),25,1)
def lim(x,th=.5,rel=.03): # basit tepe sinirlayici (yogunluk)
    n=len(x); a=np.abs(x); k=N(.0012); m=np.lib.stride_tricks.sliding_window_view(np.pad(a,(0,k-1)),k).max(1); g=np.minimum(1,th/np.maximum(m,1e-9)); c=np.exp(-1/(rel*SR)); o=np.empty(n); e=1.0
    for i in range(n): e=min(g[i],1-(1-e)*c); o[i]=e
    return x*lp(o,900,1)
def refl(x,L): # erken yansimalar (sn, db, hz)
    y=x.copy()
    for t,g,fc in L: y=put(y,lp(x,fc),t,db(g))
    return y
def conv(x,h): m=1<<int(np.ceil(np.log2(len(x)+len(h)))); return np.fft.irfft(np.fft.rfft(x,m)*np.fft.rfft(h,m),m)[:len(x)+len(h)-1]
def tail(d,k,sp,tau,a=.35,pre=.0,hits=()): # acik hava kuyrugu: gurultu + ayri yankilar
    y=exn(d,k,sp,tau,a,1024); t=T(len(y)); y*=1-np.exp(-t/max(pre,1e-4)) if pre else 1
    for th,g,tu in hits: i=N(th); e=np.zeros(len(y)); e[i:]=(1-np.exp(-(t[:len(y)-i])/.006))*np.exp(-t[:len(y)-i]/tu); y+=exn(d,(k,th),sp,9,0,1024)*e*g
    return y
def fade(x,a=.0,b=.01):
    x=x.copy(); n=N(b); x[-n:]*=.5+.5*np.cos(np.pi*np.arange(n)/n)
    if a: m=N(a); x[:m]*=np.arange(m)/m
    return x
def trim(x,th=-52,b=.02):
    a=np.abs(x)/np.abs(x).max(); i=np.nonzero(a>db(th))[0][-1]; return fade(x[:min(len(x),i+N(b))],0,b)
def rs(x,hz): # yeniden ornekleme (sinirli bant, FFT)
    n=len(x); m=int(round(n*hz/SR)); p=n//2+2048; 
    y=np.concatenate([x,np.zeros(4096)]); M=int(round(len(y)*hz/SR)); X=np.fft.rfft(y); K=M//2+1; Z=np.zeros(K,complex); c=min(K,len(X)); Z[:c]=X[:c]
    if hz<SR: f=np.arange(K)/K; Z*=np.where(f>.94,.5+.5*np.cos(np.pi*np.clip((f-.94)/.06,0,1)),1)
    return np.fft.irfft(Z,M)[:m]*(M/len(y))
def loop(x,nx): # uctan uca kusursuz dongu: son nx saniyeyi basa gecir
    k=N(nx); w=np.sin(np.linspace(0,np.pi/2,k))**2; y=x[:-k].copy(); y[:k]=y[:k]*np.sqrt(w)+x[-k:]*np.sqrt(1-w); return y
def saw(d,f,k=0): n=N(d); p=np.cumsum(np.broadcast_to(f,n))/SR; return 2*(p%1)-1
def bands(x,hz=SR):
    S=np.abs(np.fft.rfft(x,max(len(x),8192)))**2; f=np.fft.rfftfreq(max(len(x),8192),1/hz); return [10*np.log10(S[(f>=a)&(f<a*2)].sum()/len(x)+1e-12) for a in (31,62,125,250,500,1000,2000,4000,8000)]
def yum(x,g): # yumusak kirpma: tepeler ezilir, sonum korunur
    y=g*x; a=np.abs(y); return np.sign(y)*np.where(a<.6,a,.6+.4*np.tanh((a-.6)/.4))
def son(y,hold,dec): t=T(len(y)); return y*np.exp(-np.maximum(0,t-hold)/dec)
