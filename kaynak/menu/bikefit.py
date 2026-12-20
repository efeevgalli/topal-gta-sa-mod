"""which bike animation puts the hands on the sport bike's grips when the hips are on its seat"""
from common import *
P=allanim(); g=np.array([.52,1.03])-np.array([-.4,.47+0]) # placeholder, real numbers printed below
Vq,dm=vehicle('nrg500'); gz=min(p['V'][:,2].min() for p in Vq); hb=np.concatenate([p['V'] for p in Vq if p['name']=='handlebars']); e=np.abs(hb[:,0]).max(); tip=hb[np.abs(hb[:,0])>.82*e]; sd=dm['ped_frontseat']; print('seat',sd.round(2),'gz',round(gz,2),'bars x',e.round(2),'grip',tip.mean(0).round(2)); d=(tip.mean(0)-sd)[1:]
R=[]
for k,a in P.items():
    if not k.startswith(('bike','bmx','vort','way','quad','mtb')): continue
    T=max(x[1][-1] for x in a.values())
    for t in(.1,.5):
        M=A.world(a,T*t); h=M[A.ids.index(1)][3,:3]; m=np.mean([M[A.ids.index(b)][3,:3] for b in(26,36)],0)-h; w=abs(M[A.ids.index(26)][3,1]-M[A.ids.index(36)][3,1]); R.append((np.hypot(m[0]-d[0],m[2]-d[1]),k,t,m.round(2).tolist(),round(float(w),2)))
print('want',d.round(2)); [print(r) for r in sorted(R)[:10]]
print([k for k in P if k.startswith('misc/seat') or 'sit' in k and ('talk' in k or 'idle' in k)][:30])
