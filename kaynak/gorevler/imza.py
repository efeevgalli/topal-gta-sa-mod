"""how the game's own missions call a command: imza.py 5d3 5dd ..."""
import sys,collections,kapi as K
want=[int(x,16) for x in sys.argv[1:]]; U={w:collections.Counter() for w in want}; ex={}
for i in range(len(K.off)):
    try: L=list(K.ins(i))
    except Exception: continue
    for o,op,A in L:
        k=op&0x7fff
        if k in U:
            U[k][''.join('i' if a=='i' else 'f' if a=='f' else 's' if a in('s','gs','ls') else 'v' for a,_ in A)]+=1; ex.setdefault(k,[]).append((i,o,A))
for w in want:
    print('%03X'%w,dict(U[w].most_common(4)),'|',[(i,[x[1] if not isinstance(x[1],float) else round(x[1],2) for x in A]) for i,o,A in ex.get(w,[])[:3]])
