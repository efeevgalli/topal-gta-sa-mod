import warnings; warnings.filterwarnings('ignore')
import sys,numpy as np, verify as v; from PIL import Image; from concurrent.futures import ProcessPoolExecutor
if __name__=='__main__':
    v.GG=v.load(); p=v.parts(); c=np.array((.40,.03,.10)); bend={33:((0,1,0),-70),32:((0,1,0),-25)}; b=v.parts(bend)
    J=[(p,y,(420,620),np.array((.40,.02,.12)) if y in(0,) else np.array((.36,.02,.12)),1050) for y in(0,180)]+[(p,y,(420,620),np.array((.40,.02,.12)),1050) for y in(90,-90)]+[(p,0,(420,620),np.array((0,.02,-.12)),300),(b,40,(420,620),np.array((0,.05,.2)),520)]
    with ProcessPoolExecutor(6) as ex: I=list(ex.map(v.R,J))
    z=[(p,90,(700,900),np.array((.40,.02,.16)),2300),(p,0,(700,900),np.array((.38,.02,.16)),2300)]
    with ProcessPoolExecutor(2) as ex: Z=list(ex.map(v.R,z))
    o=Image.new('RGB',(1400,900)); o.paste(Z[0],(0,0)); o.paste(Z[1],(700,0)); o.save('out/v_arms2.png')
    o=Image.new('RGB',(1260,1240)); [o.paste(i,((k%3)*420,(k//3)*620)) for k,i in enumerate(I)]; o.save('out/v_arms.png')
