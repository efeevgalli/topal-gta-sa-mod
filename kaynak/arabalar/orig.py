import sys; from carlib import *; from concurrent.futures import ProcessPoolExecutor; from PIL import ImageDraw
L='greenwoo savanna picador glendale camper topfun stretch towtruck broadway sultan stratum elegy majestic tahoma oceanic tornado hermes sabre stallion blade buccanee manana tampa sentinel admiral feltzer copcarla copcarsf copcarvg copcarru copbike enforcer fbiranch swatvan barracks patriot securica polmav walton voodoo'.split()
def one(a): m,y=a; return shot(Car(m),y,14,(300,190))
def rt(m):
    b=rd(m+'.dff',tc); t=parse(b,0,len(b)); d=dump(t); return m,d==bytes(b[:len(d)]),len(t)
if __name__=='__main__':
    with ProcessPoolExecutor(8) as ex: R=list(ex.map(rt,L)); I=list(ex.map(one,[(m,y) for m in L for y in(215,35)]))
    print([r for r in R if not r[1]],set(r[2] for r in R)); o=Image.new('RGB',(2400,10*206)); d=ImageDraw.Draw(o)
    for i,x in enumerate(I): o.paste(x,(i%8*300,i//8*206)); d.text((i%8*300+4,i//8*206+191),L[i//2],fill='white')
    o.save('orig.png')
