"""sizes of candidate props, with pictures"""
from rw import *; import pickle,io,contextlib
with contextlib.redirect_stdout(io.StringIO()): import common as C
from txdlib import textures,decode
I=pickle.load(open('ide.pkl','rb')); BY={v[0].lower():(i,v[1].lower()) for i,v in I.items()}
def prop(n):
    n=n.lower(); fr,P=C.dff(rd(n+'.dff')); T={}
    t=BY[n][1] if n in BY else n
    try: T={x['name'].lower():x for x in textures(rd(t+'.txd'))}
    except KeyError: pass
    out=[]
    for f,g in P:
        nm=fr[f][0].lower()
        if 'flash' in nm: continue
        M=fr[f][1] if fr[f][2]>=0 else np.eye(4); V=(np.c_[g['V'],np.ones(len(g['V']))]@M)[:,:3]
        out.append((V,g))
    return out,T,(n,t)
if __name__=='__main__':
    for n in sys.argv[1].split(','):
        try:
            o,T,_=prop(n); V=np.concatenate([v for v,_ in o]); print(n,BY.get(n.lower()),'lo',V.min(0).round(2).tolist(),'hi',V.max(0).round(2).tolist(),'tris',sum(len(g['tri']) for _,g in o),{k:(t['w'],t['h'],t['cc'].decode('latin1')) for k,t in T.items()} if len(T)<9 else len(T), sorted({m[1].lower() for _,g in o for m in g['mats']}))
        except Exception as e: print(n,'ERR',repr(e)[:80])
