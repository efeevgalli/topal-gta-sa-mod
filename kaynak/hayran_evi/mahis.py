"""day and night colour of every corner of the Grove Street parts, and the glow pictures around the bulbs"""
import numpy as np,pickle,json
z=np.load('mah.npz'); K=[str(k).split('|') for k in z['keys']]; J=pickle.load(open('mah.pkl','rb')); o={}; keys=[]
SEE=dict(isik=('isik',),cop=(),resim=('isik',),kara=(),tak=('isik','tak'),fest=('isik','tak','fest'))
S=np.array([.45,-.42,.79]); S/=np.linalg.norm(S)
def normals(P):
    F=np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]); f=F/np.maximum(np.linalg.norm(F,axis=1,keepdims=True),1e-12); _,v=np.unique(np.round(P.reshape(-1,3),3),axis=0,return_inverse=True); v=v.ravel(); A=np.zeros((v.max()+1,3)); np.add.at(A,v,np.repeat(F,3,0)); A/=np.maximum(np.linalg.norm(A,axis=1,keepdims=True),1e-12); a=A[v].reshape(-1,3,3); fl=np.repeat(f[:,None],3,1); return np.where(((a*fl).sum(-1)>.62)[...,None],a,fl)
for i,(m,t,k) in enumerate(K):
    P,U=z[f'P{i}'],z[f'U{i}']; N=normals(P); c1=np.array([1,.97,.92]); D=(.56+.16*N[...,2])[...,None]*np.array([.96,.98,1.04])+.46*np.clip(N@S,0,1)[...,None]*c1; G=np.ones(P.shape)*(.17+.05*N[...,2])[...,None]*np.array([.78,.86,1.22])
    for who,p,c,w in J['bulb']:
        if who not in SEE[m]: continue
        d=np.array(p)-P; r2=(d**2).sum(-1); 
        if r2.min()>(200 if w>2 else 36): continue
        r=np.sqrt(np.maximum(r2,1e-6)); nl=np.clip((d*N).sum(-1)/r*.8+.2,.06,1); G+=(.055*w*nl/(r2*.32*(1 if w<2 else .55)+.35))[...,None]*np.array(c)/255.
    if m!='isik' or 1:
        for x,y,h in((2490.1,-1654.7,20.),(2507.6,-1663.1,20.3),(2470.5,-1674.2,20.3),(2456.4,-1662.9,20.3)):      # the lamps of the street
            if m in('cop','kara'): continue
            d=np.array([x,y,h])-P; r2=(d**2).sum(-1); r=np.sqrt(r2); G+=(6.5*np.clip((d*N).sum(-1)/r,.05,1)/(r2+14))[...,None]*np.array([1,.74,.45])
    if m=='resim':
        for q,w in(((2476.6,-1639.5,21.4),2.6),((2517.9,-1673.8,17.4),2.4),((2447.5,-1671.5,24.6),5.),((2447.5,-1664.5,25.6),5.)):
            d=np.array(q)-P; r2=(d**2).sum(-1); r=np.sqrt(r2); G+=(w*np.clip((d*N).sum(-1)/r,.05,1)/(r2+3))[...,None]*np.array([1,.86,.66])
    if k=='1': D=np.full(P.shape,.86); G=np.ones(P.shape)
    o[f'P{i}'],o[f'U{i}'],o[f'D{i}'],o[f'N{i}']=P,U,np.clip(D,0,1)*255,np.clip(G,0,1)*255; keys.append(f'{m}|{t}|{k}')
def out(m,t,P,U,D,G):
    i=len(keys); o[f'P{i}'],o[f'U{i}'],o[f'D{i}'],o[f'N{i}']=[np.array(a,'f8') for a in(P,U,D,G)]; keys.append(f'{m}|{t}|4')
for m,L in J['halo'].items():
    P=[];U=[];D=[];G=[]; Q=[];V=[];E=[];H=[]
    for h in L:
        if len(h)==3:
            p,s,c=h; c=np.array(c)/255.
            for a,b in(((1,0,0),(0,0,1)),((0,1,0),(0,0,1)),((1,0,0),(0,1,0))):
                a,b=np.array(a)*s,np.array(b)*s; q=[p-a-b,p+a-b,p+a+b,p-a+b]; u=[(0,1),(1,1),(1,0),(0,0)]
                for t in((0,1,2),(0,2,3)): P.append([q[x] for x in t]); U.append([u[x] for x in t]); D.append(np.tile(np.clip(c,0,1)*255,(3,1))); G.append(D[-1])
        else:
            p,kd,d,c=h; c=np.array(c)/255.; L_=5.2 if kd=='isin' else 9.; w0,w1=(.10,1.0) if kd=='isin' else (.10,1.3); a=np.cross(d,(0,0,1)); a/=np.linalg.norm(a); b=np.cross(d,a)
            for e in(a,b,(a+b)*.7071,(a-b)*.7071):
                q=[p+d*L_-e*w1,p+d*L_+e*w1,p+e*w0,p-e*w0]; u=[(0,1),(1,1),(1,0),(0,0)]
                for t in((0,1,2),(0,2,3)): Q.append([q[x] for x in t]); V.append([u[x] for x in t]); E.append(np.tile(np.clip(c,0,1)*255,(3,1))); H.append(E[-1])
    if P: out(m,'sk_hale',P,U,D,G)
    if Q: out(m,'sk_isin',Q,V,E,H)
o['keys']=np.array(keys); np.savez('mah_son.npz',**o); print([(k,len(o[f'P{i}'])) for i,k in enumerate(keys) if k.endswith('4')],'night mean',{k.split('|')[0]:round(float(o[f'N{i}'].mean()),1) for i,k in enumerate(keys)})
# preview files: one per part and time of day
import sys
for m in{k.split('|')[0] for k in keys}:
    for w in'DN':
        q={}; fs=[]
        for i,k in enumerate(keys):
            a,t,kd=k.split('|')
            if a!=m: continue
            j=len(fs); q[f'P{j}'],q[f'U{j}'],q[f'K{j}']=o[f'P{i}'].astype('f4'),o[f'U{i}'].astype('f4'),np.concatenate([o[f'{w}{i}'],np.full(o[f'P{i}'].shape[:2]+(1,),255.)],2).astype('f4'); q[f'M{j}']=np.array([255,255,255,255,1 if kd in'234' or t in ALPHA else 0]) if (ALPHA:=globals().get('ALPHA') or {f[:-4] for f in __import__('os').listdir('tx') if f.endswith('.png') and __import__('PIL.Image',fromlist=['x']).open('tx/'+f).mode=='RGBA'}) else 0; fs.append(f'../evy/tx/{t}.png')
        q['files']=np.array(fs); q['raw']=np.array(1); np.savez(f'../mahalle/m_{m}{w}.npz',**q)
