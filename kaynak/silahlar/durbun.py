# -*- coding: utf-8 -*-
"""scope pictures of the two long guns: one quarter, the game mirrors it four times; the centre is bottom right. 1 unit = 1/128 of the quarter"""
from PIL import Image,ImageDraw,ImageFilter; import math,numpy as np
S=512; K=12; n=128*K
def pol(a,r): a=math.radians(a); return n-math.cos(a)*r*K,n-math.sin(a)*r*K                       # a: 0 = left, 90 = up
def base(edge,glow):
    """black around the lens, a soft dark edge inside it, a faint colour on the glass"""
    y,x=np.mgrid[0:n:1,0:n:1].astype('f4'); r=np.hypot(n-x-.5,n-y-.5)/K; al=np.clip((r-edge)*K,0,1); sh=np.clip((r-86)/(edge-86),0,1)**2.2*.80; a=np.maximum(al,sh); g=np.clip((r-100)/(edge-100),0,1)**2*(1-al)
    c=np.zeros((n,n,4),'f4'); c[...,:3]=np.array((5,3,10))*(1-g[...,None]*.6)+np.array(glow)*g[...,None]*.6; c[...,3]=a*255; return Image.fromarray(c.clip(0,255).astype('u1'),'RGBA')
def lay(im,fn,sh=.9):
    """drawing with a dark soft outline, so it reads on snow and at night"""
    q=Image.new('RGBA',(n,n),(0,0,0,0)); fn(ImageDraw.Draw(q)); a=q.getchannel('A').filter(ImageFilter.GaussianBlur(sh*K)).point(lambda v:min(255,int(v*1.5))); d=Image.new('RGBA',(n,n),(6,4,12,0)); d.putalpha(a.point(lambda v:int(v*.75))); im.alpha_composite(d); im.alpha_composite(q)
def ring(d,r0,r1,c,a0=0,a1=90): d.arc((n-r1*K,n-r1*K,n+r1*K,n+r1*K),180+a0,180+a1,fill=c,width=max(1,int(round((r1-r0)*K))))
def H(d,r0,r1,t,c): d.rectangle((n-r1*K,n-t*K/2,n-r0*K,n),fill=c)                                 # along the left half axis (half its thickness is in the mirrored quarter)
def V(d,r0,r1,t,c): d.rectangle((n-t*K/2,n-r1*K,n,n-r0*K),fill=c)
def simsek():
    CY=(120,236,255,255); MO=(176,92,255,255); WH=(244,246,255,255); RED=(255,64,82,255); im=base(121,(120,50,220))
    def out(d):
        ring(d,119.6,122.4,MO); ring(d,115.2,116.1,(*CY[:3],150),6,84)
        for a in range(3,90,3): r=112.5 if a%15 else 109; d.line((*pol(a,115.2),*pol(a,r)),fill=(*CY[:3],200),width=int((.55 if a%15 else 1.1)*K))
        for r,q in((104,3.4),(99,2.6)): d.line([pol(45-q,r-2.6),pol(45,r),pol(45+q,r-2.6)],fill=MO,width=int(1.3*K),joint='curve')      # two chevrons on the diagonal
    def cross(d):
        H(d,70,113,2.0,WH); V(d,70,113,2.0,WH); H(d,12,70,.75,CY); V(d,12,70,.75,CY)
        for i in range(1,9):
            r=12+i*7.25; l=2.1 if i%2 else 3.8; d.rectangle((n-(r+.32)*K,n-l*K,n-(r-.32)*K,n),fill=CY); d.rectangle((n-l*K,n-(r+.32)*K,n,n-(r-.32)*K),fill=CY)
        ring(d,9.2,10.3,MO,24,66); H(d,5.5,8.2,.7,WH); V(d,5.5,8.2,.7,WH)
        d.ellipse((n-1.25*K,n-1.25*K,n+1.25*K,n+1.25*K),fill=RED)
    lay(im,out); lay(im,cross); return im
def kilim():
    GO=(255,196,84,255); CR=(255,240,208,255); KI=(214,52,48,255); TU=(44,190,186,255); im=base(121,(190,90,20))
    def out(d):
        ring(d,119.4,122.6,GO); N_=15
        for i in range(N_):                                                                        # the border of a rug, bent round the lens
            a=(i+.5)*90/N_; w=90/N_/2; d.polygon([pol(a-w*.92,119),pol(a+w*.92,119),pol(a,111.2)],fill=KI if i%2 else TU); d.polygon([pol(a-w*.42,119),pol(a+w*.42,119),pol(a,115.6)],fill=CR)
        ring(d,108.6,109.6,(*GO[:3],210))
        def dia(r,a,s,c): x,y=pol(a,r); d.polygon([(x,y-s*K),(x+s*K,y),(x,y+s*K),(x-s*K,y)],fill=c)
        dia(100.5,45,4.6,GO); dia(100.5,45,3.2,KI); dia(100.5,45,1.6,CR)
    def cross(d):
        for f in(0,1):                                                                             # thick posts that end in a point, thin wire inside
            P=[(106,0),(106,1.7),(44,1.7),(36,0)]; q=[(n-u*K,n-v*K) if not f else (n-v*K,n-u*K) for u,v in P]; d.polygon(q,fill=CR)
        H(d,5,38,.7,GO); V(d,5,38,.7,GO)
        for r in(14,22,30): s=1.25; d.polygon([(n-(r-s)*K,n),(n-r*K,n-s*K),(n-(r+s)*K,n)],fill=CR); d.polygon([(n,n-(r-s)*K),(n-s*K,n-r*K),(n,n-(r+s)*K)],fill=CR)
        s=3.1; d.polygon([(n,n-s*K),(n-s*K,n),(n,n)],fill=GO); s=1.9; d.polygon([(n,n-s*K),(n-s*K,n),(n,n)],fill=KI)
    lay(im,out); lay(im,cross); return im
def crosshair(w):
    im={'sniper':simsek,'cuntgun':kilim}[w](); a=np.array(im).astype('f4'); al=a[...,3:]/255; p=Image.fromarray((np.concatenate([a[...,:3]*al,a[...,3:]],2)).astype('u1'),'RGBA').resize((S,S),Image.LANCZOS); q=np.array(p).astype('f4'); k=np.maximum(q[...,3:],1)/255; q[...,:3]=np.where(q[...,3:]>1,q[...,:3]/k,(5,3,10)); return Image.fromarray(q.clip(0,255).astype('u1'),'RGBA')
def full(im,bg,h=1000,w=1500):
    q=im.resize((int(h*.47),)*2,Image.LANCZOS); m=q.width; o=bg.resize((w,h)).convert('RGBA'); b=Image.new('RGBA',(w,h),(0,0,0,255)); b.paste((0,0,0,0),(w//2-m,h//2-m,w//2+m,h//2+m)); o.alpha_composite(b); f=Image.new('RGBA',(2*m,2*m)); f.paste(q,(0,0)); f.paste(q.transpose(0),(m,0)); f.paste(q.transpose(1),(0,m)); f.paste(q.transpose(3),(m,m)); o.alpha_composite(f,(w//2-m,h//2-m)); return o.convert('RGB')
if __name__=='__main__':
    bg=Image.open('ui/pv/uzi.png').convert('RGB').crop((900,120,1500,520)); o=Image.new('RGB',(1500,500))
    for i,w in enumerate(('sniper','cuntgun')): im=crosshair(w); im.save(f'rn/dur_{w}.png'); o.paste(full(im,bg).resize((750,500),Image.LANCZOS),(i*750,0))
    o.save('rn/p_durbun.png')
