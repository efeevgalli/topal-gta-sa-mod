"""Render the model from the exact camera angle of both photos, next to and over them."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np; from head2 import *
def rot(r):
    a,b,c=r; Z=np.array([[np.cos(a),np.sin(a),0],[-np.sin(a),np.cos(a),0],[0,0,1]]); X=np.array([[1,0,0],[0,np.cos(b),np.sin(b)],[0,-np.sin(b),np.cos(b)]]); Y=np.array([[np.cos(c),0,np.sin(c)],[0,1,0],[-np.sin(c),0,np.cos(c)]]); return Y@X@Z
def pose(parts,q,C0,dist=.65):
    R=rot(q[:3]); out=[]
    for P,N,uv,f,t in parts:
        Q=(P-C0)@R.T; k=dist/(dist-Q[:,1]); s=np.exp(q[3]); out.append((np.stack([q[4]+s*k*Q[:,0],Q[:,1]*s,-(q[5]-s*k*Q[:,2])],1),N@R.T,uv,f,t))
    return out
def photo(i):
    D='MASAUSTU/topal/'; im=Image.open(D+[f for f in os.listdir(D) if f.startswith('Ekran')][0]) if i==0 else Image.open(f'{H}/skin/photos/yarim_profil.png'); a=np.array(im.convert('RGB'),float)/255; return Image.fromarray(((a**(.62 if i==0 else 1))*255).astype('u1'))
def row(sets,q,C0,i,box,h):
    k=h/(box[3]-box[1]); size=(int((box[2]-box[0])*k),h); c=np.array([(box[0]+box[2])/2,0,-(box[1]+box[3])/2]); ph=photo(i).crop(box).resize(size,Image.BICUBIC); ims=[ph]
    for p in sets: ims.append(render(pose(p,q,C0),0,size,c,k))
    ims.append(Image.blend(ph,ims[-1],.5)); o=Image.new('RGB',(size[0]*len(ims),h)); [o.paste(x,(j*size[0],0)) for j,x in enumerate(ims)]; return o
if __name__=='__main__':
    import measure; measure.apply(); import head2
    z=np.load(f'{H}/bl/fit.npz'); d=dict(np.load(f'{H}/bl/human_final.npz')); p,lm=parts(d); print({k:round(float(v-lm['eye']),4) for k,v in lm.items()}); cl=[clay.hpart(d,d['g_body'],clay.flat((196,150,122))),clay.hpart(d,d['g_helper-l-eye']|d['g_helper-r-eye'],clay.flat((235,235,235)))]
    a=row([cl,p],z['x'][:6],z['C0'],0,(330,90,630,480),520); b=row([cl,p],z['x'][6:12],z['C0'],1,(10,0,189,175),440)
    o=Image.new('RGB',(max(a.width,b.width),960)); o.paste(a,(0,0)); o.paste(b,(0,520)); o.save(f'{H}/skin/cmp.png'); E=lm['eye']; c=np.array([0,.085,E-.005]); sheet(p,[(y,c,1250) for y in(0,35,90,-35,180)],(400,460),None,None,f'{H}/skin/turn.png')
