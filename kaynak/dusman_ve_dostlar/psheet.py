import sys; from view import *; from concurrent.futures import ProcessPoolExecutor
def one(a):
    m,src=a; W,H=200,400; t=[x[0] for x in M[m]]; big=max(M[m],key=lambda x:x[1]*x[2])[0]; p=f'{src}/{m}__{big}.png'; p=p if os.path.exists(p) else f'orig/{m}__{big}.png'
    o=Image.new('RGB',(W*2+200,H+16),(60,60,70)); o.paste(Image.open(p).convert('RGB').resize((200,400),Image.LANCZOS),(0,0))
    for k,y in enumerate((20,200)): o.paste(shot(m,src,y,(W,H)),(200+k*W,0))
    ImageDraw.Draw(o).text((4,H+2),m,fill=(255,255,255)); return o
def go(L,src,fn,cols=4):
    with ProcessPoolExecutor(8) as ex: I=list(ex.map(one,[(m,src) for m in L]))
    w,h=I[0].size; o=Image.new('RGB',(cols*w,-(-len(I)//cols)*h))
    for i,x in enumerate(I): o.paste(x,(i%cols*w,i//cols*h))
    o.save(fn)
if __name__=='__main__':
    for k in range(0,len(R),12): go(R[k:k+12],'orig',f's_orig{k//12}.png',4)
