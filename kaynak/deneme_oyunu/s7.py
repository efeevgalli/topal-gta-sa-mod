"""towns whose wires are faulty: shadow volumes before and after the fix; only edges that hang above the ground matter"""
from dene import g
import hacimlib as hl, sys, struct, re, time
P={'Las Venturas E':(2850,2130,12),'Las Venturas S':(2120,1480,12),'San Fierro wires18':(-2100,-150,36),'San Fierro wires13':(-2200,600,36),'San Fierro bay bridge':(-1150,1050,40),'Los Santos LAEalpha':(2300,-1500,25),'Los Santos dock':(2480,-2250,14),'Red County CE_wires':(650,-560,17),'Desert':(-300,1500,76)}
def havada(A): return [e for e in A if sum((x-y)**2 for x,y in zip(*e))**.5>1000 and max(e[0][2],e[1][2])>4000]
def oz():
    O=hl.oku(); r=[]
    for mi,nf,ty,cap,cnt,T in O:
        A=hl.acik(T); L=[e for e in A if sum((x-y)**2 for x,y in zip(*e))**.5/500>2 ]
        if L: r.append((mi,len(L),'top z %.0f'%(max(max(a[2],b[2]) for a,b in L)/500),'%d%%'%(100*cnt/cap)))
    return len(O),sorted(set(r))
g('op 015D 1.0\nop 02EB\nop 0373\nop 01B6 1\nop 00C0 14 0',2)
for n,(x,y,z) in P.items():
    g(f'op 04E4 {x}.0 {y}.0\nop 03CB {x}.0 {y}.0 {z}.0\nop 00A1 ped {x}.0 {y}.0 {z}.0\nop 02AB ped 1 1 1 1 1\nw 70FA88 b 117\nwait 2600',8); a=oz(); g('w 70FA88 b 235\nwait 500',4); b=oz(); print(f'{n:22s} before {a}\n{"":22s} after  {b}',flush=True)
