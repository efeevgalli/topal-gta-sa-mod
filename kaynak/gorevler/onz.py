import glob
from PIL import Image
def L(i,k,pick=0):
    f=sorted(glob.glob(f'onz2/{i:02d}_{k}_*.raw')); w=1200 if k else 1600; return Image.frombytes('RGB',(w,900),open(f[min(pick,len(f)-1)],'rb').read())
S=Image.new('RGB',(3*1000,3*562))
for part,ids in enumerate(((0,16,2,1,4,9),(6,7,3,5,10,11),(12,13,14,15,17,8))):
    S=Image.new('RGB',(2*960,(len(ids)+1)//2*540)); [S.paste(L(i,0).resize((960,540),Image.LANCZOS),(j%2*960,j//2*540)) for j,i in enumerate(ids)]; S.save(f'onz2/w{part}.png')
    S=Image.new('RGB',(3*720,(len(ids)+2)//3*540)); [S.paste(L(i,1).resize((720,540),Image.LANCZOS),(j%3*720,j//3*540)) for j,i in enumerate(ids)]; S.save(f'onz2/f{part}.png')
