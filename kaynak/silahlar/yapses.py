import sys,os,wave,json,time
from multiprocessing import Pool
import numpy as np
import sesler2 as S
from snt import rs,SR
# hedef ses duzeyi (A agirlikli en yuksek 60 ms, dB; kafa payi dahil)
H={}
LOOP={143:(0xB,0xC,0xD,0xE,0xF,0x10,9,0xA,0x1C),52:(0,),36:(0,1)}
def h(b,v,*i):
    for q in i: H[(b,q)]=v
h(143,-11.5,0x34);h(143,-17,0x4D);h(143,-8.5,0x35,0x49,0x1A);h(143,-7.5,0x4A,0x1B);h(143,-9,0x1E);h(143,-12,0x1D,0x11);h(143,-12.5,0x12);h(143,-10,0x41);h(143,-10.5,0x19)
h(143,-14.5,0,1);h(143,-13,3,4);h(143,-13.5,6,7);h(143,-11.5,0x15,0x16);h(143,-24,0x4E,0x4C);h(143,-26,0x4F);h(143,-23,0x50);h(143,-24,0x21)
h(143,-19,0xB,0xC);h(143,-31,0xD);h(143,-14,0xE);h(143,-24,0xF);h(143,-20,0x10);h(143,-18,0x0A);h(143,-10.5,9)
h(143,-13,0x24,0x25,0x26,0x27);h(143,-11.5,0x28,0x29,0x2A,0x2B,0x38,0x52);h(143,-11,0x3B,0x3C,0x3D,0x3E);h(143,-12,0x22,0x2C,0x43);h(143,-15,0x23,0x32,0x51,0x3A);h(143,-14,0x2E);h(143,-13,0x30,0x39);h(143,-22,0x36);h(143,-10,0x4B)
h(143,-9,0x44);h(143,-10,0x53);h(143,-9,0x31);h(143,-18,0x2D);h(143,-24,0x40);h(143,-16,0x33);h(143,-19,0x47,0x37,0x54);h(143,-16.5,0x48,0x55);h(143,-26,0x42);h(143,-17,0x1F,0x45);h(143,-15,0x20);h(143,-17.5,0x46)
h(27,-15,1,2,3);h(27,-8.5,4,5,6);h(27,-8,7,8,9);h(27,-6.5,10,11,12);h(27,-10.5,13,14,15);h(27,-14,16,17,18);h(27,-10,19,20,21);h(27,-19,22,23);h(27,-9,0)
h(52,-26,0);h(52,-17,1);h(52,-21,2);h(52,-9.5,3);h(52,-9.5,4);h(36,-14,0);h(36,-26,1);h(36,-15,2)
from olcses import ka,B
from banka import bank
from snt import yum
Q={}
def q(b,v,*i):
    for j in i: Q[(b,j)]=np.array(v,float)
q(143,[-2,-1,-2,-2,-1,-2,-3,-5,-12],0x34);q(143,[-8,-4,-6,-3,0,0,-2,-7,-15],0x4D);q(143,[-1,0,0,-1,-2,-3,-4,-6,-13],0x35);q(143,[0,0,-1,-2,-3,-4,-6,-8,-15],0x49);q(143,[-1,0,0,-1,-2,-2,-4,-6,-13],0x4A)
q(143,[-1,1,-1,-4,-4,-5,-6,-8,-14],0x1E);q(143,[-9,-4,-1,-1,0,-1,-2,-3,-10],0x1D);q(143,[-13,-7,-3,-2,0,0,0,-2,-8],0x11);q(143,[-3,-1,0,-1,-2,-3,-5,-8,-14],0x12);q(143,[-1,0,-1,0,-1,-1,-3,-4,-11],0x41)
q(143,[-4,0,-2,-2,-1,0,0,-2,-8],0x19);q(143,[-2,0,-1,0,-1,-3,-4,-6,-13],0x1A);q(143,[-2,0,-2,-2,-2,-1,0,-1,-7],0x1B)
q(143,[-8,-4,-2,-1,0,-1,-3,-6,-14],0,1);q(143,[-1,-1,0,-1,-1,-2,-4,-6,-14],3,4);q(143,[-1,0,0,-1,-1,-2,-5,-8,-15],6,7);q(143,[0,0,-1,-2,-3,-4,-7,-10,-17],0x15,0x16)
q(143,[-6,0,-2,-5,-6,-6,-7,-12,-24],0x24,0x25,0x26,0x27);q(143,[-9,-2,-1,-4,-4,-3,-3,-7,-18],0x28,0x29,0x2A,0x2B);q(143,[-4,0,-3,-6,-6,-5,-3,-6,-16],0x3B,0x3C,0x3D,0x3E);q(143,[-3,0,-3,-5,-4,-5,-6,-10,-18],0x22)
q(143,[-14,-9,-5,-3,-1,0,0,-2,-9],0xF);q(143,[-2,0,-1,-2,-4,-6,-9,-13,-22],0xB,0xC);q(143,[0,0,-2,-3,-4,-5,-7,-11,-18],0x44)
q(27,[-5,0,-2,-2,-5,-5,-6,-9,-18],1,2,3);q(27,[-15,-10,-6,-5,0,-1,-3,-4,-12],4,5,6);q(27,[-2,-3,0,-3,-5,-5,-5,-7,-15],7,8,9);q(27,[-22,-18,-14,-10,-5,0,-1,-6,-14],10,11,12);q(27,[-12,-9,-7,-6,-4,-4,-2,0,-8],13,14,15);q(27,[-13,-9,-4,-3,0,-1,-3,-5,-14],16,17,18);q(27,[-12,-9,-6,-2,-2,-3,-2,-3,-11],19,20,21)
q(52,[0,0,-2,-3,-5,-8,-10,-15,-28],1);q(52,[0,-1,-3,-9,-14,-18,-22,-30,-60],2);q(52,[0,-1,-3,-6,-7,-9,-12,-16,-30],3);q(52,[-4,-3,-2,-1,-1,-2,-4,-7,-15],4)
FC=np.log2([64,127,254,503,1000,2000,4000,8000,13000])
def ton(x,hz,h): # ton hedefine esitle (ilk 120 ms olculur)
    ok=np.array([a*1.2<hz/2 for a in (45,90,180,355,710,1400,2800,5600,11200)])
    for _ in range(4):
        b=np.array(B(x[:max(int(.12*hz),1024)],hz)); g=np.clip(h-(b-b[ok].max()+h[ok].max()),-14,14); g-=np.median(g[ok]); m=len(x)*2
        f=np.fft.rfftfreq(m,1/hz); G=np.interp(np.log2(np.maximum(f,20)),FC[ok],g[ok]); G=np.where(f<40,G+np.maximum(-24,24*np.log2(np.maximum(f,15)/40)),G)
        lg=G/20*np.log(10); c=np.fft.irfft(lg,m); w=np.zeros(m); w[0]=1; w[1:m//2]=2; w[m//2]=1; H=np.exp(np.fft.rfft(c*w))   # en kucuk faz: on yanki yapmaz
        x=np.fft.irfft(np.fft.rfft(x,m)*H,m)[:len(x)]
    return x
def duzey(x,hz,hedef,dn=0): # hedefe getir; en cok 8 dB yumusak kirpma
    x=x/np.abs(x).max()
    def f(g): z=yum(x,g) if g>1 else x*g; return z*.95 if g>1 else z*.95
    lo,hi=-40.,8.
    if ka(f(10**(hi/20)),hz)<=hedef: return f(10**(hi/20))
    for _ in range(22):
        m=(lo+hi)/2
        if ka(f(10**(m/20)),hz)<hedef: lo=m
        else: hi=m
    return f(10**(lo/20))
def job(k):
    f,hz,pk=S.D[k]; t=time.time(); x=np.asarray(f(),float); x=x-x.mean() if 0 else x; y=rs(x,hz); y=y*(pk/np.abs(y).max())
    dn=k[1] in LOOP.get(k[0],()); o=max(bank(k[0])[1][k[1]][2],0); hr=bank(k[0])[1][k[1]][3]/100
    def uy(y):
        if k in Q:
            if dn: L=y[o:]; z=ton(np.tile(L,3),hz,Q[k])[len(L):2*len(L)]; y=np.r_[z[len(z)-o:],z]
            else: y=ton(y,hz,Q[k]); e=int(.01*hz); y=y*np.r_[np.ones(len(y)-e),np.linspace(1,0,e)]
        if k in H: y=duzey(y,hz,H[k]+hr)
        return y
    y=uy(y)
    if k in Q and not dn: y=uy(y)
    p='kur/ses/GENRL/Bank_%03d'%{143:137,27:21,36:30,52:46}[k[0]]; os.makedirs(p,exist_ok=True); q=(y*32767).round().astype('<i2'); q=q[:len(q)//2*2]
    w=wave.open(f'{p}/sound_{k[1]+1:03d}.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(hz); w.writeframes(q.tobytes()); w.close(); return k,len(q),hz,time.time()-t
if __name__=='__main__':
    K=sorted(S.D); a=sys.argv[1:]
    if a: K=[k for k in K if '%d:%02X'%k in a or str(k[0]) in a]
    with Pool(10) as p: R=p.map(job,K,chunksize=2)
    print(len(R),'ses; toplam %.2f MB'%(sum(r[1]*2 for r in R)/1e6),{b:'%.2f MB'%(sum(r[1]*2 for r in R if r[0][0]==b)/1e6) for b in {r[0][0] for r in R}},'en yavas %.1fs'%max(r[3] for r in R))
