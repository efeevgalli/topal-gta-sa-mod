"""scope and view finder, one quarter (the game mirrors it four times); centre is bottom right"""
from PIL import Image,ImageDraw; import math
def crosshair(w):
    K=6; n=128*K; im=Image.new('RGBA',(n,n),(90,230,255,0)); d=ImageDraw.Draw(im); c=n; CY=(110,235,255); MO=(170,90,255); AL=(255,190,70)
    def ring(r0,r1,col,a0=180,a1=270): d.arc((c-r1*K,c-r1*K,c+r1*K,c+r1*K),a0,a1,fill=col,width=int((r1-r0)*K))
    if w=='sniper':
        d.rectangle((0,0,n,n),fill=(4,2,10,255)); d.ellipse((c-121*K,c-121*K,c+121*K,c+121*K),fill=(0,0,0,0)); ring(119,122.5,(*MO,255)); ring(112,113.2,(*CY,150),186,220); ring(112,113.2,(*CY,150),230,264); ring(60,61.2,(*CY,130),195,255); ring(16,17.6,(*MO,230),188,262)
        for i in range(1,11): r=17+i*9; l=5 if i%5 else 11; d.rectangle((c-r*K,c-l*K,c-(r-1.1)*K,c),fill=(*CY,220)); d.rectangle((c-l*K,c-r*K,c,c-(r-1.1)*K),fill=(*CY,220))
        d.rectangle((c-112*K,c-.7*K,c-8*K,c),fill=(*CY,230)); d.rectangle((c-.7*K,c-112*K,c,c-8*K),fill=(*CY,230)); d.ellipse((c-2.2*K,c-2.2*K,c+2.2*K,c+2.2*K),fill=(255,60,70,255))
        for a in(200,215,235,250): x,y=c+math.cos(math.radians(a))*112*K,c+math.sin(math.radians(a))*112*K; X,Y=c+math.cos(math.radians(a))*104*K,c+math.sin(math.radians(a))*104*K; d.line((x,y,X,Y),fill=(*MO,200),width=int(1.4*K))
    else:
        for x,y,l,t,col in((10,10,30,3,AL),(64,64,16,2,(255,255,255))): d.rectangle((x*K,y*K,(x+l)*K,(y+t)*K),fill=(*col,235)); d.rectangle((x*K,y*K,(x+t)*K,(y+l)*K),fill=(*col,235))
        d.rectangle((0,(85-.5)*K,n,(85+.5)*K),fill=(255,255,255,70)); d.rectangle(((85-.5)*K,0,(85+.5)*K,n),fill=(255,255,255,70)); ring(9,10.6,(*AL,240)); d.ellipse((c-1.6*K,c-1.6*K,c+1.6*K,c+1.6*K),fill=(255,70,70,255)); d.ellipse((18*K,18*K,25*K,25*K),fill=(255,40,40,255))
    return im.resize((128,128),Image.LANCZOS)
