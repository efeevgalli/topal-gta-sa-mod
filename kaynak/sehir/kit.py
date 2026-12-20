# -*- coding: utf-8 -*-
"""drawing tools for the city signs"""
import os,sys,numpy as np,cv2,functools; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/..',H+'/../ui']
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
from art import glyphs,grad,grow,CYAN,VIO,palm,sky,mix,logo,backdrop
INK=(18,10,28); WH=(255,255,255); PUR=(74,28,140); CRM=(246,238,220)
@functools.lru_cache(None)
def font(f,s): return ImageFont.truetype('C:/Windows/Fonts/'+f,s)
def tmask(s,f,sp=0):
    """tight mask of a text; f is a font file, 'gta' or 'got' (the two game fonts)"""
    if f=='gta': return glyphs(s,h=300,gap=.14)
    if f=='got': return glyphs(s,'font2',h=300,gap=.03,space=.3)
    F=font(f,260)
    if any(has(f,c)==0 for c in s): return compose(s,f,sp)
    if not sp: b=F.getbbox(s); o=Image.new('L',(b[2]-b[0]+20,b[3]-b[1]+20)); ImageDraw.Draw(o).text((10-b[0],10-b[1]),s,font=F,fill=255)
    else:
        W=int(sum(F.getlength(c)+sp*260 for c in s))+60; b=F.getbbox(s); o=Image.new('L',(W,b[3]-b[1]+20)); d=ImageDraw.Draw(o); x=20
        for c in s: d.text((x,10-b[1]),c,font=F,fill=255); x+=F.getlength(c)+sp*260
    return o.crop(o.getbbox())
@functools.lru_cache(None)
def has(f,c): return int(ord(c) in cmap(f))
@functools.lru_cache(None)
def cmap(f):
    from fontTools.ttLib import TTFont; return frozenset(TTFont('C:/Windows/Fonts/'+f,fontNumber=0).getBestCmap())
def compose(s,f,sp=0):
    """fonts without the Turkish letters: the plain letter plus a drawn dot, tail or bow"""
    F=font(f,260); W=int(sum(F.getlength(c) if has(f,c) else F.getlength({'İ':'I','ı':'i','Ş':'S','ş':'s','Ğ':'G','ğ':'g'}.get(c,'o')) for c in s)+len(s)*sp*260)+80; o=Image.new('L',(W,620)); d=ImageDraw.Draw(o); x=30; q=F.getbbox('I'); sw=max(16,int((q[2]-q[0])*.62 if q[2]-q[0]<90 else 40))
    for c in s:
        b='I' if c=='İ' else {'Ş':'S','ş':'s','Ğ':'G','ğ':'g','ı':'i'}.get(c,c) if not has(f,c) else c; d.text((x,130),b,font=F,fill=255)
        if b!=c or (c not in 'I' and not has(f,c)):
            t=F.getbbox(b); cx=x+(t[0]+t[2])/2; top=130+t[1]; bot=130+t[3]
            if c=='İ': d.ellipse([cx-sw*.62,top-sw*1.55,cx+sw*.62,top-sw*.31],fill=255)
            elif c in'Şş': d.line([(cx,bot-4),(cx-2,bot+sw*.55),(cx+sw*.42,bot+sw*.75),(cx+sw*.2,bot+sw*1.2),(cx-sw*.5,bot+sw*1.2)],fill=255,width=max(8,int(sw*.36)),joint='curve')
            elif c in'Ğğ': d.arc([cx-sw*1.0,top-sw*2.0,cx+sw*1.0,top-sw*.35],20,160,fill=255,width=max(10,int(sw*.42)))
        x+=F.getlength(b)+sp*260
    return o.crop(o.getbbox())
def warp(m,fx,fy):
    h,w=m.shape[:2]; y,x=np.mgrid[0:h,0:w].astype('f4'); return cv2.remap(m,fx(x,y,w,h).astype('f4'),fy(x,y,w,h).astype('f4'),cv2.INTER_CUBIC,borderValue=0)
def T(im,box,s,f='impact.ttf',c=INK,st=None,sh=None,sq=1.35,al='c',ang=0,arch=0,shear=0,sp=0,st2=None,a=255):
    """fit text in a box. st=(width,colour) outline, st2 second outline, sh=(dx,dy,colour) solid shadow, sq = allowed stretch, c = colour, (top,bottom) or 'cv' """
    x0,y0,x1,y1=[int(round(v)) for v in box]; W,Hh=x1-x0,y1-y0; m=tmask(s,f,sp); r=m.width/m.height; h=Hh; w=h*r
    if w>W: w=W; h=min(Hh,W/r*sq)
    else: w=min(W,w*sq) if sq<9 else W
    w,h=max(2,int(w)),max(2,int(h)); m=m.resize((w,h),Image.LANCZOS); P=int(max(w,h)*.12+h*.3)+40; L=Image.new('L',(w+2*P,h+2*P)); L.paste(m,(P,P))
    if shear: L=L.transform(L.size,Image.AFFINE,(1,shear,-shear*L.height/2,0,1,0),Image.BICUBIC)
    if arch: q=np.array(L); L=Image.fromarray(warp(q,lambda x,y,w_,h_:x,lambda x,y,w_,h_:y-arch*h*(((x-w_/2)/(w/2))**2)+arch*h*.5))
    if ang: L=L.rotate(ang,Image.BICUBIC)
    cx={'c':(x0+x1)/2,'l':x0+w/2,'r':x1-w/2}[al]; px,py=int(cx-L.width/2),int((y0+y1)/2-L.height/2); rgba=im.mode=='RGBA'
    col=lambda q:tuple(q)+((255,) if rgba and len(q)==3 else ())
    def put(k,q): im.paste(Image.new(im.mode,L.size,col(q)),(px,py),k if a==255 else k.point(lambda v:v*a//255))
    b=grow(L,max(1,int(st[0]))) if st else L; full=grow(b,max(1,int(st2[0]))) if st2 else b
    if sh:
        n=max(abs(sh[0]),abs(sh[1])); q=full
        for i in np.linspace(0,1,min(26,int(n)+1)): q=ImageChops.lighter(q,ImageChops.offset(full,int(sh[0]*i),int(sh[1]*i)))
        put(q,sh[2])
    if st2: put(full,st2[1])
    if st: put(b,st[1])
    if c=='cv' or isinstance(c[0],(tuple,list)):
        G=Image.new('RGB',L.size,VIO)
        if c=='cv': G.paste(CYAN,(0,0,P,L.height)); G.paste(grad((w,L.height),CYAN,VIO),(P,0))
        else: t=np.clip((np.arange(L.height)-P)/h,0,1)[:,None,None]; G=Image.fromarray((np.array(c[0])*(1-t)+np.array(c[1])*t).astype('u1').repeat(L.width,1))
        im.paste(G.convert(im.mode),(px,py),L if a==255 else L.point(lambda v:v*a//255))
    else: put(L,c)
    return px+P,py+P,px+P+w,py+P+h
def new(w,h,c=WH): return Image.new('RGB',(int(w),int(h)),tuple(c))
def vgrad(w,h,a,b): t=np.linspace(0,1,int(h))[:,None,None]; return Image.fromarray((np.array(a)*(1-t)+np.array(b)*t).astype('u1').repeat(int(w),1))
def noise(w,h,s,seed,octs=4):
    r=np.random.default_rng(seed); o=np.zeros((h,w),'f4')
    for k in range(octs): q=s*2**k; o+=cv2.resize(r.normal(0,1,(max(2,int(h/w*q))+1,q+1)).astype('f4'),(w,h),interpolation=cv2.INTER_CUBIC)/1.6**k
    return (o-o.mean())/o.std()
def wear(im,k=1.,seed=1,dark=.94,streak=1.,edge=1.,sat=.90):
    """sun, dust, rain streaks and edge dirt so a fresh drawing sits in the game's world"""
    al=im.getchannel('A') if im.mode=='RGBA' else None; a=np.array(im.convert('RGB')).astype('f4'); h,w=a.shape[:2]; g=a.mean(2,keepdims=True); a=g+(a-g)*(1-(1-sat)*k); n=noise(w,h,5,seed)[...,None]; a*=1+.045*k*n; a+=np.random.default_rng(seed).normal(0,3.5*k,(h,w,1))
    s=cv2.GaussianBlur(np.random.default_rng(seed+5).normal(0,1,(h//60+2,w//6)).astype('f4'),(0,0),.8); s=cv2.resize(s/s.std(),(w,h),interpolation=cv2.INTER_LINEAR); s=np.clip(s-.8,0,2)[...,None]; a*=1-.13*k*streak*s
    y,x=np.mgrid[0:h,0:w].astype('f4'); e=np.minimum.reduce([x,w-1-x,y,h-1-y])/min(w,h); a*=1-.30*k*edge*np.exp(-e/.035)[...,None]*(1+.3*n).clip(.4,1.6); a=a*dark+(1-dark)*np.array((58,52,44))
    o=Image.fromarray(a.clip(0,255).astype('u1'))
    if al is not None: o=o.convert('RGBA'); o.putalpha(al)
    return o
def peel(im,seed=3,k=.5,under=(188,184,176),old=None):
    """torn, half washed-off poster: what is below shows through in patches and along the paper seams"""
    w,h=im.size; n=noise(w,h,7,seed,5)+.5*noise(w,h,40,seed+1,3); y,x=np.mgrid[0:h,0:w]; f=lambda t:np.minimum(t%1,1-t%1); seam=np.minimum(f(x/w*4),f(y/h*2)*.5); n=n+1.1*np.exp(-seam/.018); m=np.clip((n-(2.0-k*1.6))*5,0,1)[...,None]
    u=np.array(under,'f4')*(1+.07*noise(w,h,9,seed+2)[...,None])
    if old is not None: q=np.clip((noise(w,h,6,seed+9)-.1)*4,0,1)[...,None]; u=u*(1-q*.8)+np.array(old.resize((w,h)).convert('RGB')).astype('f4')*q*.8
    e=np.clip(cv2.GaussianBlur(m[...,0],(0,0),2.2)-m[...,0],0,1)[...,None]; a=np.array(im.convert('RGB')).astype('f4'); a=a*(1-m)+u*m; a*=1-.5*e; a*=1-.10*np.clip(noise(w,h,4,seed+4),0,2)[...,None]; return Image.fromarray(a.clip(0,255).astype('u1'))
def sheets(im,n=4,m=2,seed=0):
    """faint joints of the paper sheets on a billboard"""
    w,h=im.size; d=np.array(im).astype('f4'); r=np.random.default_rng(seed)
    for i in range(n):
        for j in range(m): d[h*j//m:h*(j+1)//m,w*i//n:w*(i+1)//n]*=r.uniform(.965,1.015)
    for i in range(1,n): d[:,w*i//n:w*i//n+3]*=.84
    for j in range(1,m): d[h*j//m:h*j//m+3]*=.86
    return Image.fromarray(d.clip(0,255).astype('u1'))
@functools.lru_cache(None)
def cut(n): im=Image.open(f'{H}/../ui/cut/{n}.png').convert('RGBA'); return im.crop(im.getchannel('A').point(lambda v:255*(v>20)).getbbox())
@functools.lru_cache(None)
def dogpic():
    import extra; return extra.dog().convert('RGBA')
def fig(im,n,x,y,h,flip=False,crop=None,sh=None,halo=None):
    """put a Topal picture: x = centre, y = bottom, h = height of the (cropped) figure"""
    f=(cut(n) if isinstance(n,str) else n).copy()
    if crop: f=f.crop([int(crop[0]*f.width),int(crop[1]*f.height),int(crop[2]*f.width),int(crop[3]*f.height)])
    if flip: f=f.transpose(Image.FLIP_LEFT_RIGHT)
    f=f.resize((max(1,int(f.width*h/f.height)),int(h)),Image.LANCZOS); A=f.getchannel('A'); X,Y=int(x-f.width/2),int(y-h); col=lambda q:tuple(q)+((255,) if im.mode=='RGBA' else ())
    if halo: r=int(halo[0]); q=Image.new('L',(f.width+4*r,f.height+4*r)); q.paste(A,(2*r,2*r)); q=grow(q,r); im.paste(Image.new(im.mode,q.size,col(halo[1])),(X-2*r,Y-2*r),q)
    if sh: im.paste(Image.new(im.mode,f.size,col(sh[2])),(X+int(sh[0]),Y+int(sh[1])),A)
    g=f.copy(); g.putalpha(255); im.paste(g.convert(im.mode),(X,Y),A); return X,Y,X+f.width,Y+f.height
def rays(im,cx,cy,n,c,a=255,rot=0):
    q=Image.new('L',im.size); d=ImageDraw.Draw(q); r=sum(im.size)
    for i in range(n): t=np.radians(rot+360*i/n); e=np.pi/n; d.polygon([(cx,cy),(cx+r*np.cos(t),cy+r*np.sin(t)),(cx+r*np.cos(t+e),cy+r*np.sin(t+e))],fill=a)
    im.paste(new(*im.size,c),(0,0),q)
def dots(im,c,a=120,step=26,fade='up'):
    q=Image.new('L',im.size); d=ImageDraw.Draw(q); w,h=im.size
    for j,y in enumerate(range(0,h+step,step)):
        for x in range((j%2)*step//2,w+step,step):
            t=y/h if fade=='up' else 1-y/h if fade=='down' else x/w; r=step*.62*t
            if r>1: d.ellipse([x-r,y-r,x+r,y+r],fill=a)
    im.paste(new(w,h,c),(0,0),q)
def R(im,box,c,r=0,o=None,w=6):
    f=lambda q:None if q is None else tuple(q)+((255,) if im.mode=='RGBA' and len(q)==3 else ()); ImageDraw.Draw(im).rounded_rectangle([int(v) for v in box],r,fill=f(c),outline=f(o),width=w)
def star(im,cx,cy,r,n,c,k=.72,rot=0,o=None):
    p=[(cx+r*(1 if i%2==0 else k)*np.cos(np.radians(rot)+np.pi*i/n),cy+r*(1 if i%2==0 else k)*np.sin(np.radians(rot)+np.pi*i/n)) for i in range(2*n)]; d=ImageDraw.Draw(im)
    if o: d.polygon([(cx+(x-cx)*(1+o[0]/r),cy+(y-cy)*(1+o[0]/r)) for x,y in p],fill=o[1])
    d.polygon(p,fill=c)
def base(n,k):
    """the original texture, enlarged and crisped"""
    im=Image.open(f'{H}/orig/{n}.png').convert('RGB'); im=im.resize((im.width*k,im.height*k),Image.BICUBIC); return im.filter(ImageFilter.UnsharpMask(k*1.2,90,2))
REG={}; ASP={}
def tex(name,w,h,alpha=False,asp=None):
    def q(f): REG[name]=(f,w,h,alpha); asp and ASP.__setitem__(name,asp); return f
    return q
def make(names,out=H+'/new'):
    for n in names:
        f,w,h,al=REG[n]; im=f(); im.convert('RGBA' if al else 'RGB').resize((w,h),Image.LANCZOS).save(f'{out}/{n}.png')
def sheet(names,fn,cols=3,cw=640,ch=330,bgc=(96,84,104),out=H+'/new'):
    r=-(-len(names)//cols); o=new(cols*cw,r*ch,bgc); d=ImageDraw.Draw(o)
    for i,n in enumerate(names):
        im=Image.open(f'{out}/{n}.png').convert('RGBA'); asp=ASP.get(n,im.width/im.height); w,h=cw-8,int((cw-8)/asp)
        if h>ch-20: h=ch-20; w=int(h*asp)
        im=im.resize((w,h),Image.LANCZOS); o.paste(im,(i%cols*cw+4,i//cols*ch+2),im); d.text((i%cols*cw+6,i//cols*ch+ch-15),n,fill=WH)
    o.save(fn)
def run(all_,fn,**k):
    from concurrent.futures import ProcessPoolExecutor
    ns=sys.argv[1:] or all_
    with ProcessPoolExecutor(6) as ex: list(ex.map(make,[[n] for n in ns]))
    sheet(all_,fn,**k)
