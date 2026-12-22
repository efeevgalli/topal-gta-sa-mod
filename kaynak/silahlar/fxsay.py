import re,sys,collections
def st(p):
    l=open(p,encoding='latin1').read().split('\n'); m=collections.defaultdict(list); cur=None; sysn={}; name=None
    for i,x in enumerate(l):
        if x.startswith('FILENAME:'): name=x.split('/')[-1].split('\\')[-1]
        k=re.match(r'(NUM_\w+): (\d+)',x)
        if k: m[k[1]].append((int(k[2]),name))
        k=re.match(r'(LOOPED|\w+): *(.*)',x)
        if name is not None: sysn.setdefault(name,[]).append(x)
    return m,sysn
if __name__=='__main__':
    a,sa=st('fxt/e/models/effects.fxp'); b,sb=st('fxt/y/models/effects.fxp')
    for k in sorted(set(a)|set(b)): print(k,'old max',max(a.get(k,[(0,'')])),'n',len(a.get(k,[])),'| new max',max(b.get(k,[(0,'')])),'n',len(b.get(k,[])))
    ch=[k for k in sb if sb[k]!=sa.get(k)]; print(len(ch),'changed:',ch)
    print('order same',list(sa)==list(sb))
