from mkall import *; A=C.A; P=C.allanim(); ks=[k for k in P if any(s in k.lower() for s in('fight_b/','fight_c/','ped/fight','box'))]; print(len(ks),ks[:60])
def shot(n,an,t,side,fov=9):
    a=P[an]; M=A.world(a,max(x[1][-1] for x in a.values())*t); Q=C.topal(M); arms=[p for p in Q if p['name']=='arms']; b={'R':24,'L':34}[side]; h=M[A.ids.index(b)]; w=h[3,:3]; el=M[A.ids.index(b-1)][3,:3]
    keep=[]
    for p in arms:
        V=p['V']; d=np.linalg.norm(V-w,axis=1); ax=(w-el)/np.linalg.norm(w-el); s=(V-w)@ax; ok=(d<.22)&(s>-.07); t3=p['tri']; keep.append({**p,'tri':t3[ok[t3].all(1)]})
    # frame: forearm axis -> -X (pointing left), up = Z-ish
    x=-ax; z=np.array([0,0,1.])-x*x[2]; z/=np.linalg.norm(z); y=np.cross(z,x); R=np.stack([x,y,z]); keep=[{**p,'V':(p['V']-w)@R.T,'N':p['N']@R.T} for p in keep]
    V=np.concatenate([p['V'][np.unique(p['tri'])] for p in keep]); lo,hi=V.min(0),V.max(0); e=hi-lo; c=(lo+hi)/2; f=8.; d=max(e[0]/1.78,e[2])*1.12/2/np.tan(np.radians(f/2)); sg=-1 if side=='L' else 1; print(n,e.round(3)); save(n,keep,(c[0],c[1]+sg*d,c[2]),c,f,(-.3,sg*.8,.9))
if __name__=='__main__':
    for i,(an,t,s) in enumerate([('ped/fighta_1',.5,'R'),('ped/fighta_1',.5,'L'),('ped/fightidle',.3,'R'),('ped/fightidle',.3,'L')]):
        if an in P: shot(f'w_fist{i}',an,t,s)
        else: print('no',an)
