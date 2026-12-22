"""previews of the outfits from the written files: kiypv.py out.png outfits views anim t W H scale"""
import warnings; warnings.filterwarnings('ignore')
import sys,os,io,contextlib,numpy as np; from PIL import Image; from concurrent.futures import ProcessPoolExecutor
with contextlib.redirect_stdout(io.StringIO()):
    import verify as v, anim as A
from dfflib import geos,render; from txdlib import textures,decode; from fl import FILES
H=os.path.dirname(os.path.abspath(__file__)); BASE={'shirt':('chinos','chucksblack'),'head':('timber','visor'),'legs':('legspants','dustmask'),'hair':('capandband','fez'),'arms':('cappolice','cappolice')}
def rf(n): p=f'{H}/kiy/{n}'; return open(p if os.path.exists(p) else f'{H}/out/player.img/{n}','rb').read()
def parts(k,M=None):
    o=[]
    for s,(m,t) in {**BASE,**(FILES[k] if k else {})}.items():
        g=geos(rf(m+'.dff'))[0][2]; b=rf(t+'.txd'); T=np.array(decode(b,next(textures(b))))
        P,N=A.play(g,M) if M is not None else (g['V'],g['N']); o.append((P[:,[1,0,2]],N[:,[1,0,2]],g['uv'],g['tri'],T))
    return o
def job(a): k,M,y,size,c,s=a; return render(parts(k,M),y,size,np.array(c,float),s)
def sheet(out,J,cols):
    with ProcessPoolExecutor(14) as ex: I=list(ex.map(job,J))
    w,h=I[0].size; o=Image.new('RGB',(w*cols,h*((len(I)+cols-1)//cols))); [o.paste(i,((k%cols)*w,(k//cols)*h)) for k,i in enumerate(I)]; o.save(out)
if __name__=='__main__':
    L=A.load(); w=[int(c) for c in sys.argv[2]]
    if sys.argv[3]=='full': M=A.world(L['ped/idle_stance'],0.); sheet(sys.argv[1],[(k,M,y,(330,640),(0,.05,-.13),330) for y in(-25,155) for k in w],len(w))
    if sys.argv[3]=='rest': sheet(sys.argv[1],[(k,None,y,(430,520),(0,.05,.18),520) for y in(0,-40,180) for k in w],len(w))
    if sys.argv[3]=='bust': sheet(sys.argv[1],[(k,None,y,(400,400),(0,.05,.52),900) for y in(0,-50,150) for k in w],len(w))
    if sys.argv[3]=='hem': M=A.world(L['ped/idle_stance'],0.); sheet(sys.argv[1],[(k,M,y,(300,300),(0,.02,-.05),600) for y in(180,150) for k in w],len(w))
    if sys.argv[3]=='b2': sheet(sys.argv[1],[(k,None,y,(400,460),(0,.05,.56),900) for y in(0,-60,140) for k in w],len(w)*3)
    if sys.argv[3]=='side': sheet(sys.argv[1],[(k,None,y,(330,430),(0,.05,.16),560) for y in(-90,-60) for k in w],len(w)*2)
