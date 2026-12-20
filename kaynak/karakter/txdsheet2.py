import sys,os,math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from txdlib import *
from PIL import ImageDraw
out,cell,cols=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); L=[]
for p in sys.argv[4:]:
    b=open(p,'rb').read()
    for t in textures(b): L.append((f"{os.path.basename(p)}:{t['name']} {t['w']}x{t['h']} {t['cc']}",decode(b,t)))
S=Image.new('RGB',(cols*cell,math.ceil(len(L)/cols)*(cell+14)),(70,70,90)); d=ImageDraw.Draw(S)
for i,(n,im) in enumerate(L):
    x,y=i%cols*cell,i//cols*(cell+14); r=min(cell/im.width,cell/im.height); im=im.resize((int(im.width*r),int(im.height*r)),Image.NEAREST); S.paste(im.convert('RGB'),(x,y+14)); d.text((x+2,y+1),n,fill='yellow')
S.save(out); print([n for n,_ in L])
