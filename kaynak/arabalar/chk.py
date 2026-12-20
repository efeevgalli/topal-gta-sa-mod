import carlib as K,os; from carlib import *; from concurrent.futures import ProcessPoolExecutor; from PIL import ImageDraw
RD=K.rd
def built(m): K.rd=lambda n,t:open('out/'+n,'rb').read(); c=Car(m); K.rd=RD; return c
def one(a):
    m,i,v=a; S=(440,270)
    if i==0: return [shot(built(m),y,14,S) for y in v]
    f=f'{m}{i}.txd'; o=Car(m); rn=next(M[2] for g in o.geos for M in g.M if (M[2] or '').startswith('remap')); b=RD(f,tc); p0=decode(b,textures(b)[0] if isinstance(textures(b),list) else next(iter(textures(b)))); b1=open('out/'+f,'rb').read(); p1=decode(b1,next(iter(textures(b1))))
    return [shot(o,215,14,S,pics={rn:p0},cols=[(255,255,255)]*4),shot(built(m),215,14,S,pics={rn:p1})]
if __name__=='__main__':
    J=[('copbike',0,(215,35)),('copbike',0,(250,180)),('greenwoo',0,(35,180)),('barracks',0,(215,35)),('patriot',0,(215,35)),('copcarla',0,(215,35))]+[(m,i,()) for m,i in(('savanna',1),('savanna',2),('blade',1),('broadway',1),('camper',1),('tornado',2),('sultan',1),('stratum',2),('elegy',1))]
    with ProcessPoolExecutor(8) as ex: R=list(ex.map(one,J))
    o=Image.new('RGB',(1780,275*-(-len(J)//2))); d=ImageDraw.Draw(o)
    for i,(j,r) in enumerate(zip(J,R)): [o.paste(x,(i%2*890+k*440,i//2*275)) for k,x in enumerate(r)]; d.text((i%2*890+5,i//2*275+5),str(j[:2]),fill='yellow')
    o.save('chk.png')
