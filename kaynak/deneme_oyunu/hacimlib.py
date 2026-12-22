from tara import *
import numpy as np
def oku():
    p=u(0xC6A16C); O=[]
    while p and len(O)<200:
        e,nf,ty,cap,cnt,vp,nx=struct.unpack('<IhBxiiII',rd(p,24)); mi=struct.unpack('<h',rd(e+0x22,2))[0]
        if cnt>0:
            b=rd(vp,cnt*12); T=[b[i:i+12] for i in range(0,len(b),12)]; O.append((mi,nf,ty,cap,cnt,T))
        p=nx
    return O
def acik(T):                             # vertices compared to a millimetre
    F=[tuple(round(x*500) for x in struct.unpack('<3f',t)) for t in T]; E={}; 
    for i in range(0,len(F)-2,3):
        a,b,c=F[i:i+3]
        for q in ((a,b),(b,c),(c,a)):
            r=(q[1],q[0])
            if E.get(r): E[r]-=1
            else: E[q]=E.get(q,0)+1
    return [(a,b) for (a,b),n in E.items() if n>0 and a!=b]
def ozet():
    O=oku(); s=[]; n=0
    for mi,nf,ty,cap,cnt,T in O:
        A=acik(T); 
        if A: n+=1; s.append((mi,len(A),'%.0fm'%max(sum((x-y)**2 for x,y in zip(a,b))**.5/500 for a,b in A),'%d%% full'%(100*cnt/cap)))
    return f'{len(O)} volumes, {n} not closed: {sorted(set(s))}'
