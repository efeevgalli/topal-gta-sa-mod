"""backgrounds: the real picture of the game + the round map as Topal HUD draws it"""
import sys,glob; sys.path.insert(0,'D:/GTASA_Yedek/Topal_hud_kaynak/harita_22-12'); import txdlib as T; from PIL import Image,ImageDraw,ImageFilter
R='D:/SteamLibrary/steamapps/common/Grand Theft Auto San Andreas/modloader/Topal HUD/radar/'
def tile(i):
    b=open(glob.glob(R+'radar%02d.txd'%i)[0],'rb').read(); return T.decode(b,next(T.textures(b))).convert('RGB').resize((512,512))
def harita(x,y,rng,px,hd=0):                                     # the piece of the map within rng metres, px pixels wide, turned by hd
    s=1.024; X,Y=(x+3000)*s,(3000-y)*s; r=int(rng*s*1.5)+2; W=Image.new('RGB',(2*r,2*r),(20,40,80)); 
    for ty in range(12):
        for tx in range(12):
            ox,oy=tx*512-(X-r),ty*512-(Y-r)
            if ox<2*r and oy<2*r and ox>-512 and oy>-512: W.paste(tile(ty*12+tx),(int(ox),int(oy)))
    W=W.rotate(-hd,Image.BICUBIC); q=rng*s; return W.crop((int(r-q),int(r-q),int(r+q),int(r+q))).resize((px,px),Image.LANCZOS)
def radar(im,x,y,rng,hd=0):
    S=im.height/1080; r=int(107.5*S); m=harita(x,y,rng,2*r*2,hd); a=Image.new('L',m.size,0); ImageDraw.Draw(a).ellipse([0,0,m.width-1,m.height-1],fill=255); m.putalpha(a); k=int(118*S); g=Image.new('RGBA',(4*k,4*k),(0,0,0,0)); d=ImageDraw.Draw(g); d.ellipse([0,0,4*k-1,4*k-1],fill=(24,12,44,255)); d.ellipse([int(5*S),int(5*S),4*k-int(5*S),4*k-int(5*S)],outline=(150,90,235,255),width=int(9*S)); g.paste(m,(2*k-2*r,2*k-2*r),m); g=g.resize((2*k,2*k),Image.LANCZOS); im.paste(g,(int(168*S)-k,int(900*S)-k),g)
    c=Image.open('spr_centre.png').rotate(0); h=int(22*S); c=c.resize((2*h,2*h),Image.LANCZOS); im.paste(c,(int(168*S)-h,int(900*S)-h),c); return im
if __name__=='__main__':
    Image.open('spr_sweet.png').convert('RGBA').tobytes() and open('spr.raw','wb').write(Image.open('spr_sweet.png').convert('RGBA').tobytes())
    n=Image.open('D:/GTASA_Yedek/Topal_hud_kaynak/shots/nohud.png').convert('RGB')
    a=radar(n.copy(),2490,-1668,180); open('b1.raw','wb').write(a.resize((1920,1080),Image.LANCZOS).tobytes()); print(a.size)
