import wave,numpy as np,sys
from banka import bank
M={143:137,27:21,36:30,52:46}
def rd(b,i):
    w=wave.open('kur/ses/GENRL/Bank_%03d/sound_%03d.wav'%(M[b],i+1)); return np.frombuffer(w.readframes(w.getnframes()),'<i2')/32768,w.getframerate()
def B(x,hz):
    n=max(len(x),4096); S=np.abs(np.fft.rfft(x,n))**2/len(x); f=np.fft.rfftfreq(n,1/hz); return [10*np.log10(S[(f>=a)&(f<a*2)].sum()/n*2+1e-9) for a in (45,90,180,355,710,1400,2800,5600,11200)]
def ka(x,hz): # yaklasik A-agirlikli en yuksek 60 ms seviye
    f=np.fft.rfftfreq(len(x),1/hz); f2=f**2; A=1.2589*12194**2*f2**2/((f2+20.6**2)*np.sqrt((f2+107.7**2)*(f2+737.9**2))*(f2+12194**2)); y=np.fft.irfft(np.fft.rfft(x)*A,len(x)); k=max(1,min(len(x),int(.06*hz))); c=np.cumsum(np.r_[0,y**2]); return 10*np.log10((c[k:]-c[:-k]).max()/k+1e-12)
if __name__=='__main__':
    for b in (143,27,52,36):
        _,R=bank(b); print('banka',b)
        for i,(x,hz,lp,hr) in enumerate(R):
            y,h=rd(b,i); fl=''
            if lp>=0:
                e=y[-1]; s=y[lp]; fl=f' dongu adim {abs(e-s):.3f}/{np.abs(np.diff(y)).max():.3f}'
            print(f'{i:02X} eski {len(x)/hz:.2f}s {ka(x,hz)-hr/100:6.1f} | yeni {len(y)/h:.2f}s {ka(y,h)-hr/100:6.1f} rms{y.std():.2f} dc{y.mean():+.3f} son{abs(y[-1]):.3f}{fl}',end='\n' if i%2 else '   ||  ')
        print()
