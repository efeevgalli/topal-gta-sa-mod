# every objective text of a mission that could carry a waiting place: state around it
import kapi as K,json,sys
D=json.load(open('mis.json',encoding='utf-8'))
def info(i,key):
    P=K.place(i,key)
    if not P: return None
    o,n,xy,j,k=P; L=K.fl(i)[0]; pre=L[:j]
    ctl=next((('on' if A[1][1] else 'OFF') for oo,op,A in reversed(pre) if op&0x7fff==0x1B4 and len(A)>1),'-')
    rec=[oo for oo,op,A in pre if op&0x7fff==0x5EB][-1:]; tim=[oo for oo,op,A in pre if op&0x7fff in(0x14E,0x3C3)][-1:]; offt=[oo for oo,op,A in pre if op&0x7fff==0x14F][-1:]
    ok=7<=n<=44 and o>=64 and L[j][1]&0x7fff not in(0x4D,0xD6,0x2,0x51)
    return o,n,xy,ctl,rec,tim,offt,ok,'%x'%(L[j][1]&0x7fff)
if __name__=='__main__':
    want={int(x) for x in sys.argv[1].split(',')}
    for i in sorted(want):
        for k in D[str(i)]['keys']:
            r=info(i,k)
            if r: print(i,k,r[0],'len',r[1],r[8],'xy',None if not r[2] else tuple(round(x) for x in r[2]),'ctl',r[3],'rec' if r[4] else '', 'tim',r[5],r[6],'OK' if r[7] else 'no')
