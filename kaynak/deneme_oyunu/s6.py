from s3 import *
import hacimlib as hl
def quad():
    n=int(re.search(r'draws (\d+)',g('cizim',3)).group(1))
    for k in range(n-1,max(0,n-130),-1):
        t=g(f'iz {k}\nwait 30',3)
        if '711684' in t: return k
    return None
def fark(C,h,p,nm):                      # the darkening of the shadow layer alone, as a picture
    g(cam(C,h,p)+'wait 200',5); k=quad(); 
    if k is None: return None
    g(f'atla 0 0\nwait 50\nshot {nm}a',5); g(f'atla {k} {k+1}\nwait 50\nshot {nm}b',5); g('atla 0 0',2)
    a,b=[np.asarray(Image.open(cizgi.T+nm+c+'.bmp').convert('RGB')).astype(np.float32).mean(2) for c in 'ab']; d=b-a; Image.fromarray(np.clip(d*8,0,255).astype('uint8')).save(nm+'.png'); return d
if __name__=='__main__':
    g('op 01B6 10\nop 00C0 21 30\nop 015D 0.0',3); C=(2322,68.5,27.4); V=[(90,-.35),(120,-.35),(210,-.35)]
    g('w 70FA88 b 117\nop 015D 1.0\nwait 400\nop 015D 0.0\nwait 100',4); print('original:',hl.ozet())
    for i,(h,p) in enumerate(V): d=fark(C,h,p,f'es{i}'); print('  view',h,'shadowed pixels',None if d is None else int((d>1.5).sum()))
    g('w 70FA88 b 235\nop 015D 1.0\nwait 400\nop 015D 0.0\nwait 100',4); print('fixed:   ',hl.ozet())
    for i,(h,p) in enumerate(V): d=fark(C,h,p,f'ye{i}'); print('  view',h,'shadowed pixels',None if d is None else int((d>1.5).sum()))
    g('op 015D 1.0',2)
