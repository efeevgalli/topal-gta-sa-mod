from dumpc import *
for m in CARS:
    if m+'.dff' not in tc: print('NO',m); continue
    b,G,N=info(m); T=list(textures(rd(m+'.txd',tc))); C=collections.Counter()
    own={t['name'].lower() for t in T}
    for g in G:
        for c,n in g['mats']:
            k={(60,255,0):'P',(255,0,175):'S',(0,255,255):'T',(255,0,255):'Q'}.get(c[:3])
            if k or (n or '').lower() in own: C[(k or '-')+':'+str(n)]+=1
    print(m,len(G),[f"{t['name']}:{t['w']}x{t['h']}:{t['cc'].decode('latin1')}" for t in T],dict(C.most_common(9)))
print([k for k in tc if k.endswith('.txd') and k[:-5] in CARS])
