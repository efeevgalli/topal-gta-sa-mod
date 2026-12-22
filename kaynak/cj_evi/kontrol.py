import rw
import colr,os,struct,numpy as np,io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import common as C; from txdlib import textures
from rw import rd
from sahne import IDE
D='paket/Topal CJ Evi/stream/'; bad=0
for f in sorted(os.listdir(D)):
    b=open(D+f,'rb').read()
    if f.endswith('.dff'):
        fr,P=C.dff(b); n=f[:-4]; g=P[0][1]; assert np.isfinite(g['V']).all() and len(g['V'])<65000; t={x for _,x in g['mats'] if x}; T=[x for i,x in IDE.items() if x[0].lower()==n.lower()]; tx=T[0][1] if T else 'topalcj'
        h=[x['name'] for x in textures(open(D+tx+'.txd','rb').read())] if os.path.exists(D+tx+'.txd') else []; miss=t-set(h); bad+=bool(miss)
        if miss: print('missing pictures',f,miss)
    if f.endswith('.col'):
        N=colr.read(b)
        if f!='topalcj.col':
            O=colr.read(rd(f)); assert [(c['name'],c['id']) for c in O]==[(c['name'],c['id']) for c in N]; print(f,'entries',len(N),'changed',[c['name'] for c,o in zip(N,O) if c.get('raw')!=o.get('raw')])
        for c in N:
            for x in c['F']:
                if max(x[:3])>=len(c['V']): bad+=1
print('bad',bad)
