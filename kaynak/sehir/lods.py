import big,os,numpy as np; from PIL import Image; from big import W,rd,tc,textures,decode,D
import pickle
names=sorted(f[:-4] for f in os.listdir('new') if '@' not in f); f=lambda im:np.array(im.convert('RGB').resize((16,8),Image.BOX)).astype('f4')
REF={n:f(Image.open(f'orig/{n}.png')) for n in names if os.path.exists(f'orig/{n}.png')}; N=list(REF); A=np.stack([REF[n] for n in N]).reshape(len(N),-1); Az=(A-A.mean(1,keepdims=True)); Az/=np.linalg.norm(Az,axis=1,keepdims=True)+1e-6
out=[]
for t,L in D['tx'].items():
    sm=[x for x in L if x[0].lower() not in REF and x[1]*x[2]<=64*64]
    if not sm: continue
    b=rd(t+'.txd',tc)
    for x in textures(b):
        if any(x['name']==s[0] for s in sm):
            v=f(decode(b,x)).ravel(); z=v-v.mean(); s=np.linalg.norm(z)
            if s<60: continue
            c=Az@(z/s); i=int(c.argmax()); e=np.abs(A[i]-v).mean()
            key=any(x['name'].lower().replace('lod','').strip('_') in n.lower() or n.lower() in x['name'].lower() for n in [N[i]])
            if c[i]>.93 or (key and c[i]>.6): out.append((t,x['name'],x['w'],x['h'],N[i],round(float(c[i]),2),round(float(e))))
pickle.dump(out,open('lods.pkl','wb')); print(len(out)); [print(*o) for o in sorted(out,key=lambda o:(o[4],o[1]))]
