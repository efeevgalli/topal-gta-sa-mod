"""the shadow layer alone (picture with it minus picture without it), with the game's rule and with ours: does any straight line cross the screen?"""
from s3 import *
P={'Palomino':(2341,62,27.8,10),'Las Vegas wires14':None}
import colgolge,sys
Q=[('Palomino pizza',2341,60,27.6),('Palomino W',2300,60,28),('Las Vegas',2120,1480,13),('Las Vegas N',1500,2200,13),('San Fierro',-2200,600,37),('Los Santos E',2300,-1500,27),('Los Santos dock',2480,-2250,16)]
def cizgi_say(d):
    m=d>1.2; y,x=np.nonzero(m); 
    if len(x)<400: return 0
    s=np.random.default_rng(1).permutation(len(x))[:20000]; q=len(s)/len(x); X=x[s].astype(np.float32);Y=y[s].astype(np.float32); best=0
    for t in np.arange(0,180,.25):
        c,sn=np.cos(np.radians(t)),np.sin(np.radians(t)); r=np.round(X*c+Y*sn).astype(int); r-=r.min(); b=np.bincount(r); k=int(b.argmax()); n=b[k]/q
        wide=b[max(0,k-14):max(0,k-6)].mean() if k>14 else 0          # a filled shadow is no line
        if n>best and wide<b[k]*.25: best=n
    return int(best)
def kare(n): return np.asarray(Image.open(cizgi.T+n+'.bmp').convert('RGB')).astype(np.float32).mean(2)
T={117:0,235:0}
if __name__=="__main__":
  for nm,x,y,z in Q[int(sys.argv[1]):int(sys.argv[2])]:
      g(f'op 015D 1.0\nop 01B6 1\nop 00C0 21 0\nop 04E4 {x}.0 {y}.0\nop 03CB {x}.0 {y}.0 {z}\nop 00A1 ped {x}.0 {y}.0 {z-2}\n'+cam((x,y,z),0,-.2)+'wait 2200',9)
      for h in (0,90,180,270):
          N=[]
          for b in (117,235): g(f'op 015D 1.0\nw 70FA88 b {b}\n'+cam((x,y,z),h,-.22)+f'wait 260\nop 015D 0.0\nwait 60\nshot p{b}a',6); g(f'w 71162C b 0\nwait 50\nshot p{b}b\nw 71162C b 50',5); N.append(cizgi_say(kare(f'p{b}b')-kare(f'p{b}a'))); T[b]+=N[-1]>250
          if max(N)>100 or h==0: print(f'{nm:16s} {h:3d} longest line, pixels: the game {N[0]}, corrected {N[1]}',flush=True)
  g('op 015D 1.0',2); print('views with a line: the game',T[117],'corrected',T[235])
