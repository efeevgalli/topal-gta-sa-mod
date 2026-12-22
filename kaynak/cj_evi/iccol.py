from sahne import *; import colr,pickle
from rw import names
out={}
for n in names('.col'):
    b=rd(n)
    if any(q in b for q in(b'carlscrap\0',b'carls_moms_kit2\0',b'carlsbits\0')):
        R=colr.read(b); print(n,len(b),len(R))
        for c in R:
            if c['name'].lower().startswith(('carls','cunt','iwan')): out[c['name'].lower()]=c; print('  ',c['name'],c['id'],c['v'],'box',len(c['box']),'sph',len(c['sph']),'F',len(c['F']),'fl',c.get('fl'),np.round(c['lo'],2),np.round(c['hi'],2),c.get('hdr'))
pickle.dump(out,open('iccol.pkl','wb'))
for nm,mid in(('carlscrap',14476),('carls_moms_kit2',14471)):
    c=out.get(nm)
    if not c: continue
    a=[a for a in YER if a[2]==mid][0]; Rm=rot(a[5])
    for x in c['box']: q=np.array([x[:3],x[3:6]])@Rm.T+a[4]; print(nm,'box',q.min(0).round(2),q.max(0).round(2),x[6:])
    V=c['V']@Rm.T+a[4]
    for x in c['F']:
        q=V[list(x[:3])]; n=np.cross(q[1]-q[0],q[2]-q[0]); n/=np.linalg.norm(n)+1e-9
        if (abs(n[1])>.9 and -1705.5<q[:,1].mean()<-1704.6 and q[:,2].min()<1017): print(nm,'S wall',q.round(2).tolist(),x[3:])
