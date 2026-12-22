# -*- coding: utf-8 -*-
"""three loops for the jet pack, a file for the add-on (topaljet.dat) and a sample to listen to"""
import struct,wave,sys; from sesler import *; from olcses import ka,B; from snt import rs
HZ=32000
def spec(p): fx=np.log2([a for a,_ in p]); gy=[b for _,b in p]; return lambda t,f:db(np.interp(np.log2(f),fx,gy))
def mod(k,n,fc,a): x=lp(rng(k).standard_normal(n),fc,2); x/=x.std(); return np.clip(1+a*x,.15,2.4)
def itki(): # full thrust: deep roar, tearing crackle, a little hiss
    d=2.4; x=.25; n=N(d+x); y=nrm(tfn(d+x,spec([(35,-4),(70,2),(140,4),(300,2),(700,-4),(1600,-10),(3500,-15),(7000,-21),(13000,-32)]),'jt',1024))*mod('jt1',n,26,.22)
    c=rng('jtc').standard_normal(n); c=bp(c*(np.abs(lp(rng('jtc2').standard_normal(n),320,2))**2.2),900,.8); r=nrm(lp(rng('jtr').standard_normal(n),75,3))*mod('jt2',n,9,.25); return lp(loop(drive(y+nrm(c)*.30+r*.55,1.6),x),7000,1)
def rolanti(): # idling flame: soft flutter, small pops
    d=2.0; x=.2; n=N(d+x); t=T(n); p=.5+.5*np.sin(2*np.pi*11*t+.6*np.sin(2*np.pi*2.5*t)); y=nrm(tfn(d+x,spec([(40,-8),(110,1),(260,3),(600,0),(1500,-7),(4000,-15),(9000,-26)]),'jr',1024))*(.45+.55*p**1.6)*mod('jr1',n,14,.18); g=np.zeros(n); r=rng('jrg')
    for i in range(13): g=put(g,nrm(thud(('jr',i),r.uniform(120,210),70,.02,.09,.6,1400)),r.uniform(.02,d+x-.12),r.uniform(.15,.55))[:n]
    return loop(y+g*.35,x)
def turbin(): # the fans: a chord of blade tones, breathing slightly, air around it. Whole numbers of turns, so the ends meet
    d=2.0; n=N(d); t=T(n); y=np.zeros(n); w=2*np.pi
    for f,g,v,s in((310,.50,1.0,1),(465,.34,1.5,2),(620,.62,1.0,1),(626,.30,.5,3),(930,.30,1.5,2),(1240,.34,2.0,1),(1252,.16,1.0,3),(1860,.13,2.5,2),(2480,.10,2.0,1),(3100,.045,3.0,3)): y+=g*np.sin(w*f*t+s+1.1*f/620*np.sin(w*v*t+s))*(1+.18*np.sin(w*(v*2)*t+2*s))
    x=.2; a=loop(nrm(tfn(d+x,spec([(200,-20),(600,-6),(1300,0),(2600,-2),(5000,-8),(11000,-22)]),'jw',512)),x)[:n]; return nrm(y)+a*.30
L=[('itki',itki,-13.),('rolanti',rolanti,-14.),('turbin',turbin,-14.)]; O=[]
for nm,f,lev in L:
    y=rs(np.asarray(f(),float),HZ); y-=y.mean(); y*=10**((lev-ka(y,HZ))/20); pk=np.abs(y).max()
    if pk>.97: y=np.tanh(y*1.25/pk*.97)/np.tanh(1.25)*.97; 
    q=(y*32767).round().astype('<i2'); q=q[:len(q)//2*2]; O.append(q); z=q/32768; print('%-8s %.2f s  level %.1f dBA peak %.2f  step at the seam %.4f, largest inside %.4f'%(nm,len(z)/HZ,ka(z,HZ),np.abs(z).max(),abs(z[0]-z[-1]),np.abs(np.diff(z)).max()),[round(v) for v in B(z,HZ)])
open('kur/topaljet.dat','wb').write(b'TJET'+struct.pack('<I',3)+b''.join(struct.pack('<II',HZ,len(q)*2) for q in O)+b''.join(q.tobytes() for q in O))
# what it sounds like: 2 s idling, 4 s thrust, 2 s idling, mixed as the add-on tells the game to
d=8.; n=int(d*HZ); t=np.arange(n)/HZ; th=np.interp(t,[0,2,2.45,6,6.6,8],[0,0,1,1,0,0]); V=dict(itki=(-60,-11,1,1),rolanti=(-19,-60,.9,.9),turbin=(-19.5,-15,.78,1.22)); y=np.zeros(n)
for (nm,_,_),q in zip(L,O):
    a,b,c,e=V[nm]; ph=np.cumsum(c+(e-c)*th)%len(q); y+=np.interp(ph,np.arange(len(q)+1),np.r_[q,q[0]]/32768)*10**((a+(b-a)*(th if nm!='rolanti' else th))/20)
print('idle %.1f dBA, thrust %.1f dBA'%(ka(y[int(.5*HZ):int(1.5*HZ)],HZ),ka(y[int(3.5*HZ):int(5*HZ)],HZ))); y=y/np.abs(y).max()*.9
w=wave.open('../jet/ornek.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(HZ); w.writeframes((y*32767).astype('<i2').tobytes()); w.close()
