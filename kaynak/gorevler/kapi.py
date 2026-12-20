"""where the new steps and swaps go inside the mission code; prints what stands around every place"""
import sys,os,json; here=os.path.dirname(os.path.abspath(__file__)); os.chdir(here+'/../mis'); sys.path[:0]=['.',here]
from dis import *; os.chdir(here)
from degisim import DEG
WM={22:346,23:347,24:348,25:349,28:352,29:353,30:355,31:356,32:372}
def fl(i):
    L=list(ins(i)); n=len(L); end=ends[i]-off[i]; return L,[L[k+1][0]-L[k][0] if k+1<n else end-L[k][0] for k in range(n)]
def place(i,key):
    L,S=fl(i)
    for k,(o,op,A) in enumerate(L):
        if op&0x7fff in(0xBC,0xBB,0xBA,0x3E5) and A and A[0]==('s',key):
            j=k; xy=None
            for q in range(k-1,max(0,k-7),-1):
                kk=L[q][1]&0x7fff
                if kk in(0x2,0x4D,0x51,0x50,0x1): break
                if kk==0x18A: j=q; xy=(L[q][2][0][1],L[q][2][1][1]) if L[q][2][0][0]=='f' else None; break
            if not xy:
                for q in range(k+1,min(len(L),k+60)):
                    if L[q][1]&0x7fff==0x18A and L[q][2][0][0]=='f': xy=(L[q][2][0][1],L[q][2][1][1]); break
            return L[j][0],S[j],xy,j,k
def swaps(i,what,wep):
    """(offset, old bytes, new bytes) of every plain number to change + places that mention it but are left alone"""
    out=[];odd=[]
    for (o,op,A) in fl(i)[0]:
        k=op&0x7fff; p=off[i]+o+2
        for a in A:
            q=arg(p); v=a
            for old,new in what.items():
                if v[0]=='i':
                    if not wep and v[1]==old: (out if k in(0x247,0x248,0x249,0xA5,0x5D1) else odd).append((o,'%x'%k,p-off[i],b[p:q],old,new))
                    if wep and v[1]==old and k==0x1B2 and a is A[1]: out.append((o,'%x'%k,p-off[i],b[p:q],old,new))
                    if wep and v[1]==WM[old] and k in(0x247,0x248,0x249): out.append((o,'%x'%k,p-off[i],b[p:q],WM[old],WM[new]))
                    elif wep and v[1]==WM[old]: odd.append((o,'%x'%k))
            p=q
    res=[]
    for o,k,at,bs,old,new in out:
        t=bs[0]; nb={1:lambda:b'\1'+struct.pack('<i',new),4:lambda:b'\4'+struct.pack('<b',new),5:lambda:b'\5'+struct.pack('<h',new)}[t](); res.append((at,bs,nb,k))
    return res,odd
if __name__=='__main__':
    for i,d in DEG.items():
        nme=next((A[0][1] for o,op,A in ins(i) if op==0x3A4),''); 
        for w,f in((d['arac'],0),(d['silah'],1)):
            if w: r,odd=swaps(i,w,f); c=collections.Counter(x[3] for x in r); print(f'{i} {nme} swap {w} {dict(c)} other {[x[:2] for x in odd]}')
        for a in d['adim']:
            for key in a['key']:
                P=place(i,key)
                if not P: print(i,nme,key,'NOT FOUND'); continue
                o,n,xy,j,k=P; L=fl(i)[0]; pre=L[:j]
                ctl=next((('on' if A[1][1] else 'OFF') for oo,op,A in reversed(pre) if op&0x7fff==0x1B4 and len(A)>1),'-'); rec=[oo for oo,op,A in pre if op&0x7fff==0x5EB][-1:]; tim=[oo for oo,op,A in pre if op&0x7fff in(0x14E,0x3C3)][-1:]; offt=[oo for oo,op,A in pre if op&0x7fff==0x14F][-1:]
                w=' '.join(('>' if q==j else '')+'%x'%(L[q][1]&0x7fff) for q in range(max(0,j-9),min(len(L),k+5)))
                print(f'{i} {nme} {key} at {o} len {n} target {xy} control {ctl} rec {rec} timer {tim}/{offt} | {w}')
