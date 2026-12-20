import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from dfflib import *; from txdlib import textures,decode
from concurrent.futures import ProcessPoolExecutor
H=os.path.dirname(os.path.abspath(__file__)); O=f'{H}/skin/orig'
def geo(f,k=2,d=O): return geos(open(f'{d}/{f}.dff','rb').read())[0][k]
def tex(f,name=None,d=O):
    b=open(f'{d}/{f}.txd','rb').read()
    for t in textures(b):
        if name is None or t['name']==name: return decode(b,t)
def over(a,b):
    b=b.convert('RGBA')
    a=a.convert('RGBA').resize(b.size) if a.size!=b.size else a.convert('RGBA'); return Image.alpha_composite(a,b)
def part(g,im,V=None,uvwrap=None):
    V=g['V'] if V is None else V; N=normals(V,g['tri'])
    # smooth across duplicated vertices
    key=np.round(g['V'],4); _,inv=np.unique(key,axis=0,return_inverse=True); inv=inv.ravel(); S=np.zeros((inv.max()+1,3)); np.add.at(S,inv,N); N=S[inv]; N/=np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9)
    if g['N'] is not None and (np.sum(N*g['N'],1).mean()<0): N=-N
    P=V[:,[1,0,2]]; return (P,N[:,[1,0,2]],g['uv'],g['tri'],np.array(im.convert('RGBA')))
def _r(a): return render(*a[0],**a[1])
def sheet(parts,views,size,center,scale,out,**k):
    """views: list of yaw; center/scale may be per view lists"""
    jobs=[((parts,y,size,np.array(c,float),s),k) for y,c,s in views]
    with ProcessPoolExecutor(4) as ex: ims=list(ex.map(_r,jobs))
    im=Image.new('RGB',(size[0]*len(ims),size[1]))
    for i,x in enumerate(ims): im.paste(x,(i*size[0],0))
    if out: im.save(out)
    return im
def cj():
    body=over(tex('player_torso','torso'),tex('tshirtwhite')); legs=over(tex('player_legs','legs'),tex('jeansdenim'))
    return [part(geo('head'),tex('player_face')),part(geo('tshirt'),body),part(geo('hands'),body),part(geo('jeans'),legs),part(geo('sneaker'),tex('sneakerprowht'))]
if __name__=='__main__':
    p=cj(); hc=(0,.04,.67); bc=(0,.02,-.13)
    a=sheet(p,[(0,bc,420),(90,bc,420),(180,bc,420)],(430,820),None,None,None)
    b=sheet(p,[(0,hc,1500),(45,hc,1500),(90,hc,1500)],(430,430),None,None,None)
    im=Image.new('RGB',(1290,1250)); im.paste(b,(0,0)); im.paste(a,(0,430)); im.save(f'{H}/skin/cj_base.png')
