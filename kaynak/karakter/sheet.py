import sys,math
from txdlib import *
from PIL import ImageDraw
src,out,cell,cols=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4])
b=open(src,'rb').read(); ts=list(textures(b))
S=Image.new('RGB',(cols*cell,math.ceil(len(ts)/cols)*(cell+14)),(90,90,90)); d=ImageDraw.Draw(S)
for i,t in enumerate(ts):
    im=decode(b,t); im.thumbnail((cell,cell)); x,y=i%cols*cell,i//cols*(cell+14)
    S.paste(im,(x,y+14),im); d.text((x+2,y+1),t['name'],fill='yellow')
S.save(out); print(out,S.size)
