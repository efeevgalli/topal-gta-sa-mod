"""Carry the brow, hairline, moustache, beard and glasses outlines from photo 1 onto the fitted head."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import json,head2; from head2 import *; from cmp import rot
def load_fit():
    z=np.load(f'{H}/bl/fit.npz'); d=dict(np.load(f'{H}/bl/human_final.npz')); return d,z['x'],z['C0']
def pj(P,q,C0,dist=.65):
    Q=(P*[1,-1,1]-C0)@rot(q[:3]).T; k=dist/(dist-Q[:,1]); s=np.exp(q[3]); return np.stack([q[4]+s*k*Q[:,0],q[5]-s*k*Q[:,2]],1),Q[:,1]
def apply():
    m=json.load(open(f'{H}/bl/meas.json')); head2.MEAS.clear(); head2.MEAS.update({tuple(k):tuple(v) for k,v in m['uv']}); head2.GL.update(m['gl'])
if __name__=='__main__':
    d,x,C0=load_fit(); q=x[:6]; V=d['V'].astype(float); lm=landmarks(d); E=lm['eye']; F=d['F'][(d['g_body']&(V[:,2]>E-.2))[d['F']].all(1)]; u,z=pj(V,q,C0); T=u[F]
    def ray(p):
        a,b,c=T[:,0],T[:,1],T[:,2]; D=(b[:,0]-a[:,0])*(c[:,1]-a[:,1])-(c[:,0]-a[:,0])*(b[:,1]-a[:,1]); D=np.where(np.abs(D)<1e-9,1e-9,D); w1=((p[0]-a[:,0])*(c[:,1]-a[:,1])-(c[:,0]-a[:,0])*(p[1]-a[:,1]))/D; w2=((b[:,0]-a[:,0])*(p[1]-a[:,1])-(p[0]-a[:,0])*(b[:,1]-a[:,1]))/D; w0=1-w1-w2; h=np.nonzero((w0>=0)&(w1>=0)&(w2>=0))[0]
        if not len(h): return None
        zz=w0[h]*z[F[h,0]]+w1[h]*z[F[h,1]]+w2[h]*z[F[h,2]]; k=h[zz.argmax()]; return w0[k]*V[F[k,0]]+w1[k]*V[F[k,1]]+w2[k]*V[F[k,2]]
    FT={(271,211):[(461,231),(507,242)],(232,203):[(418,217),(527,237)],(235,219):[(421,225),(528,247)],(199,220):[(391,226),(568,255)],(291,127):[(507,143)],(196,137):[(403,158),(556,156)],(184,185):[(380,192),(573,192)],(165,215):[(361,222),(579,226)],(237,340):[(403,357),(502,366)],(226,365):[(396,385),(513,385)],(291,323):[(464,349)],(291,343):[(460,361)],(216,418):[(384,417),(508,418)]}
    uv=[]
    for k,ps in FT.items():
        h=[ray(p) for p in ps]; ok=[v for v in h if v is not None]; print(k,'hits',len(ok),'/',len(ps),[(round(float(np.degrees(np.arctan2(abs(v[0]),-v[1]-.045))),1),round(float(v[2]-E),4)) for v in ok])
        if ok: a=[np.degrees(np.arctan2(abs(v[0]),-(v[1]+.045))) for v in ok]; uv.append([list(k),[0. if len(ps)==1 else float(np.mean(a)),float(np.mean([v[2] for v in ok]))]])
    e=d['V'][d['g_joint-l-eye']].mean(0); head2.GL.update(fo=.027,top=.006); keys=['cx','w','top','h','fo','wrap','tp']; p0=np.array([head2.GL[k] for k in keys]); sg=np.array([.004,.006,.003,.005,.0006,.002,.002])
    TG={-1:[(474,256),(378,239),(380,285),(458,297)],1:[(490,259),(577,271),(573,313),(497,305)]}   # inner top, outer top, outer bottom, inner bottom
    def res(p):
        g=dict(zip(keys,p)); r=[]
        for s in(-1,1):
            hw=g['w']/2; X=g['cx']+np.array([-hw,hw,hw-g['tp'],-hw+g['tp']]); Z=E+g['top']+np.array([0,0,-g['h'],-g['h']]); c=np.stack([s*X,-(-e[1]+g['fo']-(X/.06)**2*g['wrap']),Z],1); r+=list(((pj(c,q,C0)[0]-np.array(TG[s]))/2).ravel())
        return np.array(r+list((p-p0)/sg))
    p=p0.copy()
    for _ in range(30):
        r=res(p); J=np.stack([(res(p+np.eye(7)[i]*1e-6)-r)/1e-6 for i in range(7)],1); p=p-np.linalg.solve(J.T@J+1e-6*np.eye(7),J.T@r)
    print('glasses',dict(zip(keys,p.round(4))),'corner px error',np.hypot(*(res(p)[:16].reshape(-1,2)*2).T).round(1)); json.dump(dict(uv=uv,gl=dict(zip(keys,map(float,p)))),open(f'{H}/bl/meas.json','w'))
