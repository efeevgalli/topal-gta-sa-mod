"""three loops made from scratch (120 beats a minute, 8 bars = 16 s): no samples, no known melodies"""
import numpy as np,wave
R=22050; B=R//2; N=B*32; rng=np.random.default_rng(7); f=lambda n:440*2**((n-69)/12)
def env(n,a,d): t=np.arange(n)/R; return np.minimum(t/a,1)*np.exp(-t/d)
def add(o,s,at,g=1):
    at=int(at)%N; e=min(len(s),N-at); o[at:at+e]+=s[:e]*g
    if e<len(s): o[:len(s)-e]+=s[e:]*g
def kick(): n=int(.28*R); t=np.arange(n)/R; return np.sin(2*np.pi*(48*t+ 9*(1-np.exp(-t*28))))*np.exp(-t*11)
def snare(): n=int(.2*R); x=rng.normal(size=n); x=x-np.convolve(x,np.ones(6)/6,'same'); return (x*.5+np.sin(2*np.pi*185*np.arange(n)/R)*.5)*env(n,.001,.06)
def hat(d=.03): n=int(.1*R); x=rng.normal(size=n); x=np.diff(x,prepend=0); x=np.diff(x,prepend=0); return x*.25*env(n,.001,d)
def saw(n,fr,c=8): t=np.arange(n)/R; return sum(np.sin(2*np.pi*fr*k*t)/k for k in range(1,c+1) if fr*k<9000)
def sq(n,fr,c=9): t=np.arange(n)/R; return sum(np.sin(2*np.pi*fr*k*t)/k for k in range(1,c+1,2) if fr*k<9000)
def pad(n,notes): t=np.arange(n)/R; e=np.minimum(np.minimum(t/.12,1),np.minimum((n/R-t)/.15,1)); return sum(saw(n,f(m)*(1+d),5) for m in notes for d in(-.003,.003))*e/len(notes)/2
def save(k,o): o=np.tanh(o/np.abs(o).max()*1.5)/np.tanh(1.5)*.92; w=wave.open(f'muzik{k}.dat','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((o*32767).astype('<i2').tobytes()); w.close(); print(k,len(o)/R,'s')
def drums(o,kicks,snares,hats,g=(1,.6,.35)):
    for b in range(8):
        for s in kicks: add(o,kick(),(b*4+s)*B,g[0])
        for s in snares: add(o,snare(),(b*4+s)*B,g[1])
        for s in hats: add(o,hat(.06 if s%1 else .025),(b*4+s)*B,g[2])
S=B//4
# 1 house: four on the floor, off-beat bass, pads
o=np.zeros(N); drums(o,(0,1,2,3),(1,3),(.5,1.5,2.5,3.5,.25,2.25))
for b,(r,ch) in enumerate([(45,(57,60,64)),(41,(57,60,65)),(48,(55,60,64)),(43,(55,59,62))]*2):
    add(o,pad(4*B,ch),b*4*B,.35)
    for q in range(4): add(o,saw(B//3,f(r-12 if q%2 else r),6)*env(B//3,.004,.12),(b*4+q+.5)*B,.45)
    for j,(st,i) in enumerate([(0,0),(3,1),(6,2),(8,1),(11,2),(14,0)]): n=int(.3*R); add(o,sq(n,f(ch[i]+12))*env(n,.004,.09),b*16*S+st*S,.22+.06*(b>3))
save(1,o)
# 2 synthwave: steady bass eighths, arpeggio
o=np.zeros(N); drums(o,(0,2),(1,3),[x*.5 for x in range(8)],(1,.8,.22))
for b,(r,ch) in enumerate([(40,(64,67,71,76)),(36,(64,67,72,76)),(43,(62,67,71,74)),(38,(62,66,69,74))]*2):
    for q in range(8): add(o,saw(B//2,f(r),10)*env(B//2,.003,.16),(b*4+q*.5)*B,.42)
    for j in range(16): n=int(.22*R); s=sq(n,f(ch[[0,1,2,3,2,1,3,2][j%8]]+(12 if b>3 and j%4==2 else 0)))*env(n,.003,.07); add(o,s,b*16*S+j*S,.22); add(o,s,b*16*S+(j+3)*S,.08)
    add(o,pad(4*B,ch[:3]),b*4*B,.25)
save(2,o)
# 3 west coast bounce: slow kick, whistling lead
o=np.zeros(N); drums(o,(0,1.75,2.5),(1,3),(0,.5,1,1.5,2,2.5,3,3.25,3.5),(1.05,.75,.22)); lead=[(0,76,3),(3,74,1),(4,72,2),(6,71,2),(8,69,5),(14,71,1),(15,72,1),(16,74,3),(19,72,1),(20,71,2),(22,67,2),(24,69,6),(30,64,2)]
for b,r in enumerate([33,33,36,31,33,33,29,31]):
    for s,d,k in((0,.45,0),(.75,.2,0),(1.5,.3,12),(2.5,.4,0),(3.25,.2,7)): n=int(d*R); add(o,np.tanh(2*np.sin(2*np.pi*f(r+k)*np.arange(n)/R))*env(n,.005,.22),(b*4+s)*B,.6)
    ch={33:(57,60,64),36:(55,60,64),31:(55,59,62),29:(57,60,65)}[r]; n=int(.18*R)
    for s in(.5,1.5,2.5,3.5): add(o,sum(sq(n,f(c),5) for c in ch)*env(n,.003,.05),(b*4+s)*B,.12)
for rep in range(2):
    for st,m,l in lead: n=int(l*B/2*.98); t=np.arange(n)/R; e=np.minimum(np.minimum(t/.02,1),np.minimum((n/R-t)/.04,1)); add(o,np.sin(2*np.pi*f(m+12)*t+.25*np.sin(2*np.pi*5.5*t)*np.minimum(t*4,1)*3)*e,(rep*16+st*.5)*B,.26)
save(3,o)
