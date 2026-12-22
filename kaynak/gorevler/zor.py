# -*- coding: utf-8 -*-
"""harder numbers for every task (texts follow the numbers), shorter mission clocks, and who counts as an enemy in which mission"""
import sys,re; import icerik as I, degisim as G, ekler, kapi as K
KEEP=set()
r5=lambda x:int(round(x/5)*5); up=lambda n,k:max(n+1,int(round(n*k)))
LOG=[]
def swap(t,old,new,i):
    o=str(old).replace('.',','); n=str(new).replace('.',','); r,c=re.subn(r'(?<![\d,])'+re.escape(o)+r'(?![\d,])',n,t); assert c==1,(i,t,old,new,c); return r
def sec(d): return d//10 if d%10==0 else d/10
def hard(i,b,main=0):
    n,*p=[x for x in b['typ'] if not isinstance(x,dict)]; ek=[x for x in b['typ'] if isinstance(x,dict)]; t=b['text']; q=list(p)
    if (i,n) in KEEP: return
    if n in('COL','CONE','RING'): q[1]=p[1]+1 if n=='RING' or main else up(p[1],1.4); t=swap(t,p[1],q[1],i)
    elif n in('NEAR','HOP','HONK'): q[0]=p[0] if main else up(p[0],1.4); t=swap(t,p[0],q[0],i) if not main else t
    elif n=='SPEED': q[1]=up(p[1],1.4); t=swap(t,p[1],q[1],i)
    elif n=='TOP': q[0]=p[0]+10 if p[0]<170 else p[0]; t=swap(t,p[0],q[0],i)
    elif n=='AIRT': q[0]=r5(p[0]*1.35) if r5(p[0]*1.35)>p[0] else p[0]+5; t=swap(t,sec(p[0]),sec(q[0]),i)
    elif n in('WHEEL','DRIFT'): q[0]=up(p[0],1.45); t=swap(t,p[0],q[0],i)
    elif n=='CLEAN': q[0]=p[0]-10; q[1]=r5(p[1]*1.4); t=swap(t,p[1],q[1],i)
    elif n in('KILL','HEAD','CARS'): q[1]=r5(p[1]*.78); t=swap(t,p[1],q[1],i)
    elif n=='NOHURT': q[0]=r5(p[0]*.7); q[1]=p[1]+5; t=re.sub(r'\d+',lambda m,v=[q[1],q[0]]:str(v.pop(0)),t)
    elif n=='CHASE': q[3]=p[3]+15.; t=swap(t,int(p[3]),int(q[3]),i)
    elif n=='TAIL': q[1 if 0 else 2]=p[2]+10; t=swap(t,p[2],q[2],i)
    elif n=='BOSS': q[2]=r5(p[2]*1.35)
    else: return
    if q!=p: LOG.append((i,n,p[:4],q[:4],t)); b['typ']=(n,*q,*ek); b['text']=t
if not getattr(I,'_hard',0):
    I._hard=1
    for i,m in I.MIS.items():
        for b in m['beats']:
            if b['k']=='task': hard(i,b)
    for i,d in G.DEG.items():
        for a in d['adim']:
            for e in a['adim']:
                if e['typ'] in('COL','CHASE','TAIL'): v=dict(typ=(e['typ'],e['a'],e['b'],e['c'],e['h']),text=e['text']); hard(i,v,1); _,e['a'],e['b'],e['c'],e['h']=v['typ']; e['text']=v['text']
# ---- clocks of the missions themselves: 10 % less (not the very short ones and not the long drive to San Fierro, which has a new stop in it)
import struct
def clocks():
    o=[]
    for i in range(11,113):
        if i in(24,47,63): continue
        L=K.fl(i)[0]; tv={A[0] for _,op,A in L if op&0x7fff in(0x14E,0x3C3)}
        for of,op,A in L:
            if op&0x7fff in(4,6) and A[0] in tv and A[1][0]=='i' and 60000<=A[1][1]<=900000:
                p=K.arg(K.off[i]+of+2); q=K.arg(p); bs=K.b[p:q]; v=int(round(A[1][1]*.9/1000))*1000; assert bs[0]==1; o.append((i,p-K.off[i],bs,b'\1'+struct.pack('<i',v),A[1][1],v))
    return o
# ---- types of people who fight the player: the gangs that always do, police, and whoever the mission sets against the player
BASE={6,7,9,10,11,12}
def foes(i):
    hate=set(BASE); like=set()
    for of,op,A in K.fl(i)[0]:
        if op&0x7fff==0x746 and all(a[0]=='i' for a in A):
            r,a,b=(x[1] for x in A)
            if 0 in(a,b) and a!=b: (hate if r==4 else like if r in(0,1) else set()).add(max(a,b))
    return sum(1<<t for t in hate-like if 0<t<32)
if __name__=='__main__':
    for l in LOG: print(*l)
    for c in clocks(): print('clock',c[0],c[4],'->',c[5])
    print({i:[t for t in range(32) if foes(i)>>t&1 and t not in BASE] for i in sorted(I.MIS) if foes(i)&~sum(1<<t for t in BASE)})
