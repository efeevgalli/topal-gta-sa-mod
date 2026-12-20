from dress import *
from PIL import ImageFont
from cmp import photo
if __name__=='__main__':
    o=build_all(); p=list(o.values()); sheet(p,[(0,(0,.1,.602),7000),(30,(0,.1,.602),7000)],(460,300),None,None,f'{H}/skin/mouth.png')
    c=(0,.02,-.12); a=sheet(p,[(y,c,450) for y in(0,40,90,180)],(460,880),None,None,None); hc=(0,.05,.645); b=sheet(p,[(y,hc,1300) for y in(0,35,90,-35)],(460,480),None,None,None)
    im=Image.new('RGB',(1840,1440),(24,20,34)); d=ImageDraw.Draw(im); f=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',24); d.text((14,8),'TOPAL  -  sıfırdan yapılan model',font=f,fill=(120,230,240)); im.paste(b,(0,44)); im.paste(a,(0,560)); d.text((14,528),'Tam boy',font=f,fill=(120,230,240)); im.save('MASAUSTU/topal/topal_tam_boy_1.png')
