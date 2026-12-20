import sys,traceback; from concurrent.futures import ProcessPoolExecutor
def job(a):
    m,views,size=a
    try:
        import cars as C; p=C.P(m); C.J[m](p); p.fin(); im=p.pic(); im.save(f'new/{m}.png'); return m,[C.shot(p,y,t,size,pics={p.tex:im}) for y,t in views],[getattr(p,'log',[]),round(p.k)]
    except Exception: return m,[],traceback.format_exc()[-900:]
if __name__=='__main__':
    import cars as C; from PIL import Image,ImageDraw
    L=sys.argv[2:] or list(C.J); V=((215,14),(35,14),(180,40)); S=(380,230)
    with ProcessPoolExecutor(8) as ex: R=list(ex.map(job,[(m,V,S) for m in L]))
    for k in range(0,len(R),16):
        q=R[k:k+16]; o=Image.new('RGB',(2280,246*-(-len(q)//2))); d=ImageDraw.Draw(o)
        for i,(m,I,l) in enumerate(q):
            for j,x in enumerate(I): o.paste(x,(i%2*1140+j*380,i//2*246))
            d.text((i%2*1140+4,i//2*246+231),m,fill='white')
        o.save(f'{sys.argv[1]}{k//16}.png')
    [print(m,l) for m,I,l in R]
