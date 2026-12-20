import sys; from view import *; from concurrent.futures import ProcessPoolExecutor
def one(a): m,y,src=a; return shot(m,src,y,(330,660))
if __name__=='__main__':
    L=[(m,y,'new') for m in sys.argv[2:] for y in(200,20)]
    with ProcessPoolExecutor(8) as ex: I=list(ex.map(one,L))
    o=Image.new('RGB',(330*6,660*(-(-len(I)//6))))
    for i,x in enumerate(I): o.paste(x,(i%6*330,i//6*660))
    o.save(sys.argv[1])
