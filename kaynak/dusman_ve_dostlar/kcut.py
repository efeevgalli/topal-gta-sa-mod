import numpy as np,cv2; from PIL import Image; from pedcut import crd; from txdlib import textures,decode; import mkped
mkped.OUT='outf'; mkped.rd=lambda f,t:crd(f); b=crd('cskendl.txd'); n=next(textures(b)); im=decode(b,n).convert('RGB'); im.save('orig/cskendl__kendl.png')
a=np.array(im.resize((1024,1024),Image.LANCZOS)).astype('f4')/255; h=cv2.cvtColor(a,cv2.COLOR_RGB2HSV); m=cv2.GaussianBlur(((h[...,0]>75)&(h[...,0]<175)&(h[...,1]>.2)).astype('f4'),(0,0),1.5)[...,None]
t=h.copy(); t[...,0]=285; t[...,1]=(t[...,1]*.85).clip(0,1); t[...,2]=(t[...,2]*1.25).clip(0,1); t=cv2.cvtColor(t,cv2.COLOR_HSV2RGB); Image.fromarray(((a*(1-m)+t*m).clip(0,1)*255).astype('u1')).save('new/cskendl__kendl.png'); print(mkped.make('cskendl'))
