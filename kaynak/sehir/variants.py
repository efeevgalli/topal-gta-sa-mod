import big,os,numpy as np; from PIL import Image
from big import W,rd,tc,textures,decode
names=[f[:-4] for f in os.listdir('orig')]; odd=[]
for n in sorted(names):
    ref=Image.open(f'orig/{n}.png').convert('RGBA'); f=lambda im:np.array(im.convert('RGBA').resize((32,32),Image.BOX)).astype('f4'); R=f(ref); L=[]
    for _,t,nm,w,h,cc in W[n]:
        b=rd(t+'.txd',tc); x=next(x for x in textures(b) if x['name']==nm); im=decode(b,x).convert('RGBA'); e=float(np.abs(f(im)-R).mean()); L.append((t,w,h,round(e,1)))
        if e>12: odd.append((n,t,im,e))
    print(n,len(L),[x for x in L if x[3]>4][:12])
o=Image.new('RGB',(1280,(len(odd)+7)//8*180),(105,60,115))
from PIL import ImageDraw; d=ImageDraw.Draw(o)
for i,(n,t,im,e) in enumerate(odd): q=im.copy(); q.thumbnail((156,150)); o.paste(q,(i%8*160,i//8*180),q); d.text((i%8*160,i//8*180+152),f'{n}\n{t} {e:.0f}')
o.save('odd.png'); print(len(odd))
