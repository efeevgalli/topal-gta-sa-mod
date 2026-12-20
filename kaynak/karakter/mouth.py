import warnings; warnings.filterwarnings('ignore')
import numpy as np, verify as v; from PIL import Image; from concurrent.futures import ProcessPoolExecutor
if __name__=='__main__':
    v.GG=v.load(); c=np.array((0,.1,.602)); J=[]
    for a in(0,4,7): J+=[(v.parts({8:((0,1,0),a)}),y,(420,340),c,4500) for y in(0,35)]
    J+=[(v.parts({5015:((0,1,0),a)},True),0,(420,340),c,4500) for a in(0,7)]
    with ProcessPoolExecutor(4) as ex: I=list(ex.map(v.R,J))
    o=Image.new('RGB',(1680,680)); [o.paste(i,((k%4)*420,(k//4)*340)) for k,i in enumerate(I)]; o.save('out/v_mouth.png')
