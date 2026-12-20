import sys; sys.path.insert(0,'../ui'); import numpy as np,cv2,glob,os; from PIL import Image
def rd(n,p): a=cv2.imread(f'rn/{n}_{p}.png',-1); return cv2.cvtColor(a,cv2.COLOR_BGRA2RGBA).astype('f4')/(65535 if a.dtype==np.uint16 else 255)
ss=lambda x,a,b:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1)); el=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1)); INK=np.array((14,7,22),'f4')
def weap(n):
    alb,lit,nor,dep=[rd(n,p) for p in('alb','lit','nor','dep')]; m=(alb[...,3]>.5).astype('f4'); pad=90; f=lambda a:cv2.copyMakeBorder(a,pad,pad,pad,pad,cv2.BORDER_CONSTANT); alb,lit,nor,dep,m=map(f,(alb,lit,nor,dep,m))
    B=lambda a,k:cv2.GaussianBlur(a*m,(0,0),k)/np.maximum(cv2.GaussianBlur(m,(0,0),k),1e-3); g=cv2.cvtColor(alb[...,:3],cv2.COLOR_RGB2GRAY); g=B(g,7); q=g[m>0]; lo,hi=np.percentile(q,[4,96]); g=np.clip((g-lo)/(hi-lo+1e-3),0,1); L=B(lit[...,0],6); v=g*.62+L*.45
    c=np.array((84,52,140),'f4')*np.ones(m.shape+(1,),'f4')
    for a,b in((.30,(168,146,222)),(.52,(226,216,250)),(.74,(255,255,255))): t=ss(v,a-.02,a+.02)[...,None]; c=c*(1-t)+np.array(b,'f4')*t
    N=nor[...,:3]*2-1; sh=lambda a,d,x:np.roll(a,d,x); nd=1-np.minimum((N*sh(N,3,0)).sum(2),(N*sh(N,3,1)).sum(2)); D=dep[...,0]; rel=np.maximum(abs(D-sh(D,3,0)),abs(D-sh(D,3,1)))/np.maximum(D,.02); e=((nd>.45)|(rel>.006))&(cv2.erode(m,el(5))>0)
    ln=cv2.GaussianBlur(cv2.dilate(e.astype('f4'),el(5)),(0,0),2)[...,None]*.9; c=c*(1-ln)+INK*ln; big=cv2.GaussianBlur(cv2.dilate(m,el(30)),(0,0),3); mm=cv2.GaussianBlur(m,(0,0),1.5)[...,None]; c=c*mm+INK*(1-mm)
    o=Image.fromarray(np.dstack([c,big*255]).clip(0,255).astype('u1')); o=o.crop(o.getbbox()); o=o.resize((900,int(900*o.height/o.width)),Image.LANCZOS); o.save(f'pv/{n}.png'); return o
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    W=[os.path.basename(x)[:-8] for x in sorted(glob.glob('rn/w_*_alb.png'))]
    with ProcessPoolExecutor(4) as ex: list(ex.map(weap,W))
    from PIL import ImageDraw; o=Image.new('RGB',(1920,-(-len(W)//7)*190),(90,95,90)); d=ImageDraw.Draw(o)
    for k,n in enumerate(W): i=Image.open(f'pv/{n}.png'); i.thumbnail((250,140)); o.paste(i,(k%7*274+6,k//7*190+26),i); d.text((k%7*274+6,k//7*190+6),n[2:],fill='white')
    o.save('sheet2.png')
