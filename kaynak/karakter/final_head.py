"""Hand corrections on the fitted head: longer/wider nose, longer chin."""
from head2 import *
def run():
    d=dict(np.load(f'{H}/bl/human_fit.npz')); B=np.load(f'{H}/bl/basis.npz'); nm=[str(n) for n in B['names']]; V=d['V'].astype(float); lm=landmarks(d); E=lm['eye']
    g=lambda k:np.linalg.norm(B['D'][nm.index(k)][1],axis=1)
    n=g('nose-scale-vert-decr|nose-scale-vert-incr'); wn=np.clip(g('nose-scale-horiz-decr|nose-scale-horiz-incr')/np.percentile(g('nose-scale-horiz-decr|nose-scale-horiz-incr')[d['g_body']],99.7),0,1)
    z=V[:,2]; k=np.clip((E-.008-z)/(E-.008-lm['tip']),0,1.15)*np.clip(wn*2.2,0,1); V[:,2]-=.0040*k; V[:,0]*=1+.11*wn*np.clip(k,0,1)
    m=d['g_body']|d['g_helper-lower-teeth']; c=np.clip((lm['lower']-.004-z)/(lm['lower']-.004-lm['chin']),0,1)*np.clip((z-(E-.165))/.045,0,1)*np.clip((-V[:,1]-.02)/.05,0,1); V[:,2]-=.0045*c*m
    # alae: where the width control moves the skin most
    hx=np.abs(B['D'][nm.index('nose-scale-horiz-decr|nose-scale-horiz-incr')][1][:,0])*d['g_body']; i=hx.argmax(); d['V']=V.astype('f4'); np.savez(f'{H}/bl/human_final.npz',**d); a=V[i]; print('ala',a.round(4),'z-E',round(a[2]-E,4))
    # vertices hidden inside the nostrils and the mouth
    F=d['F'][d['g_body'][d['F']].all(1)]; T=V[F]; lm=landmarks(d); E=lm['eye']
    def hit(p,dr,L):
        e1=T[:,1]-T[:,0]; e2=T[:,2]-T[:,0]; h=np.cross(dr,e2); a_=(e1*h).sum(1); a_=np.where(np.abs(a_)<1e-14,1e-14,a_); s=p-T[:,0]; u=(s*h).sum(1)/a_; q=np.cross(s,e1); v=(q@dr)/a_; t=(e2*q).sum(1)/a_; return ((u>=0)&(v>=0)&(u+v<=1)&(t>3e-4)&(t<L)).any()
    dark=np.zeros(len(V),bool); b=np.nonzero(d['g_body']&(V[:,1]<-.04)&(np.abs(V[:,0])<.04)&(V[:,2]<E-.02)&(V[:,2]>lm['lower']-.03))[0]; D=lambda *q:np.array(q,float)
    lf=-V[d['g_body']&(np.abs(V[:,0])<.004)&(np.abs(V[:,2]-lm['mouth'])<.006)][:,1].min()
    for j in b:
        p=V[j]
        if p[2]>lm['base']-.004 and abs(p[0])<.02: ok=hit(p,D(0,-1,0),.03) and hit(p,D(1,0,0),.02) and hit(p,D(-1,0,0),.02)
        else: ok=abs(p[0])<.034 and lm['lower']-.006<p[2]<lm['upper']+.004 and hit(p,D(0,-1,0),.05)
        ok=ok or (abs(p[0])<.036 and -p[1]<lf-.012 and abs(p[2]-lm['mouth'])<.035 and hit(p,D(0,-1,0),.09) and hit(p,D(0,0,1),.05) and hit(p,D(0,0,-1),.05))
        dark[j]=ok
    print('inside verts: nose',int((dark&(V[:,2]>lm['base']-.004)).sum()),'mouth',int((dark&(V[:,2]<=lm['base']-.004)).sum())); np.savez(f'{H}/bl/marks.npz',dark=dark,ala=a)
if __name__=='__main__': run()
