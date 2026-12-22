"""the commands my code runs against how the game's own mission file uses them: number and kind of parameters"""
import sys,os; sys.path.insert(0,'../mis'); os.chdir('../mis')
exec(open('dis.py').read().replace('from scm import *','from scm import *'))
U=collections.defaultdict(collections.Counter)
for i in range(nm):
    for o,op,A in ins(i): U[op&0x7fff][''.join('i' if k=='i' else 'f' if k=='f' else 's' if k in('s','gs','ls') else 'v' for k,_ in A)]+=1
import glob
L=set(x for f in glob.glob('../gorev2/used_*.txt') for x in open(f).read().splitlines()); print('commands',len(L))
for l in sorted(L):
    c,f=(l.split(' ')+[''])[:2]; c=int(c,16); P=U.get(c); m=f.replace('F','v').replace('I','v')
    if not P: print(f'{c:04X} {f}: not used by the missions'); continue
    ok=[p for p in P if len(p)==len(m) and all(a==b or b=='v' or a=='v' for a,b in zip(m,p))]
    if not ok: print(f'{c:04X} mine={f}  theirs={P.most_common(4)}')
