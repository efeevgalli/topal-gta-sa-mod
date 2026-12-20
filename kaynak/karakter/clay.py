import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from scene import *
def load(): return dict(np.load(f'{H}/bl/human.npz'))
def hpart(d,mask,tex,uvs=None):
    f=d['F'][mask[d['F']].all(1)]; V=d['V']; N=normals(V,f); c=V[mask].mean(0)
    if (N[mask]*(V[mask]-c)).sum(1).mean()<0: N=-N
    P=V*np.array([1,-1,1]); N=N*np.array([1,-1,1]) # MPFB looks toward -Y; its left is +X
    return (P,N,np.zeros((len(V),2)) if uvs is None else uvs,f,tex)
flat=lambda c:np.full((2,2,4),(*c,255),'u1')
if __name__=='__main__':
    d=load(); top=d['V'][d['g_body']][:,2].max(); e=d['V'][d['g_joint-l-eye']].mean(0); print('eye',e,'top',top)
    p=[hpart(d,d['g_body'],flat((196,150,122))),hpart(d,d['g_helper-l-eye']|d['g_helper-r-eye'],flat((235,235,235)))]
    c=np.array([0,-e[1]-.08*.0,e[2]-.005]); s=380/(.30); a=sheet(p,[(0,c,s),(35,c,s),(90,c,s)],(400,460),None,None,None)
    ph=Image.open('MASAUSTU/topal/'+[f for f in os.listdir('MASAUSTU/topal') if f.startswith('Ekran')][0]).convert('RGB').crop((250,50,660,520)).rotate(-11,resample=Image.BICUBIC).resize((401,460)); q=Image.open(f'{H}/skin/photos/yarim_profil.png').convert('RGB').resize((460,460),Image.BICUBIC)
    o=Image.new('RGB',(1200+401+460,460)); o.paste(a,(0,0)); o.paste(ph,(1200,0)); o.paste(q,(1601,0)); o.save(f'{H}/skin/clay.png'); print(o.size)
