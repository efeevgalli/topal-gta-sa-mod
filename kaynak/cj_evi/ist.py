from sahne import *
from rw import kids
def night(b,o=0,e=None,r=None):
    r=[] if r is None else r
    for t,p,s,v in kids(b,o,len(b) if e is None else e):
        if t==0x253F2F9: r.append(np.frombuffer(b,'u1',s-4,p+4).reshape(-1,4)[:,:3])
        elif t==0x253F2F8: r.append(b[p:p+s])
        elif t in(0x10,3,0x1A,0xF,0x14): night(b,p,p+s,r)
    return r
seen=set()
for a in YER:
    if np.hypot(a[4][0]-2495,a[4][1]+1680)<110 and (a[3]&255)==0 and a[2] not in seen and a[2] in IDE:
        n=IDE[a[2]][0].lower(); seen.add(a[2])
        if any(k in n for k in('hou','gangh','shop','apart','road','land')) and not n.startswith('lod'):
            b=data(n+'.dff'); fr,P=dff(b); K=np.concatenate([g['col'][:,:3] for f,g in P if g.get('col') is not None]).mean(1); N=night(b); C=np.concatenate([x for x in N if not isinstance(x,bytes)] or [np.zeros((1,3))]).mean(1); print(n.ljust(18),'day',np.percentile(K,[10,50,90]).round(),'night',np.percentile(C,[10,50,90]).round(),'2dfx',[len(x) for x in N if isinstance(x,bytes)])
b=data('lamppost3.dff'); 
for x in night(b):
    if isinstance(x,bytes): print(len(x),x.hex(' ',4)); print(struct.unpack_from('<I3fII',x,0))
