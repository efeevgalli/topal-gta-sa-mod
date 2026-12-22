# -*- coding: utf-8 -*-
"""patterns that repeat (tiles, kilim, honeycomb, carbon, wood, grip) and the prints of each weapon"""
import numpy as np,math; from PIL import Image,ImageDraw,ImageFont,ImageFilter
rng=np.random.default_rng(5); SS=3
def new(w,h,c): im=Image.new('RGB',(w*SS,h*SS),c); return im,ImageDraw.Draw(im)
def out(im,n): im=im.resize((im.width//SS,im.height//SS),Image.LANCZOS); im.save(f'tx/{n}.png')
def cini():
    n=512; im,d=new(n,n,(236,240,238)); S=n*SS; T=(18,132,158); K=(20,52,120); R=(196,52,40); G=(210,160,50)
    def star(cx,cy,r,c,k=8,q=.62,a0=0): d.polygon([(cx+math.cos(a0+math.pi*i/k)*r*(1 if i%2==0 else q),cy+math.sin(a0+math.pi*i/k)*r*(1 if i%2==0 else q)) for i in range(2*k)],fill=c)
    for cx in(0,S/2,S):
        for cy in(0,S/2,S):
            star(cx,cy,S*.245,K,8,.72); star(cx,cy,S*.218,T,8,.72); star(cx,cy,S*.165,(240,244,242),8,.6); star(cx,cy,S*.12,R,8,.55,math.pi/8); star(cx,cy,S*.062,G,8,.6); d.ellipse((cx-S*.018,cy-S*.018,cx+S*.018,cy+S*.018),fill=K)
    for cx in(S/4,S*.75):
        for cy in(S/4,S*.75):
            star(cx,cy,S*.105,K,4,.42); star(cx,cy,S*.082,G,4,.42); star(cx,cy,S*.045,(240,244,242),4,.5)
    for k in range(5): d.line([(0,S*k/4),(S,S*k/4)],fill=(200,206,206),width=2*SS) if k%2 else None
    out(im,'p_cini')
def kilim():
    n=512; im,d=new(n,n,(140,24,34)); S=n*SS; C=[(140,24,34),(22,30,70),(222,196,140),(196,92,30),(20,92,84),(240,226,196)]
    def zig(y,h,c,k=8,a=1.):
        q=S/k; P=[(0,y)]+[(q*(i*.5),y+(a*h if i%2 else 0)) for i in range(2*k+1)]+[(S,y+h*2),(0,y+h*2)]; d.polygon(P,fill=c)
    def dia(cx,cy,r,c):
        st=8
        for i in range(-st,st+1):
            w=(st-abs(i))/st*r; h=r/st; d.rectangle((cx-w,cy+i*h-h*.5,cx+w,cy+i*h+h*.5),fill=c)
    for y,c in((0,1),(.02,2),(.03,1),(.46,1),(.48,2),(.49,1),(.5,4),(.52,2),(.53,4),(.96,4),(.98,2),(.99,4)): d.rectangle((0,y*S,S,(y+.012)*S),fill=C[c])
    d.rectangle((0,.53*S,S,.97*S),fill=C[1])
    for i in range(5):
        x=S*i/4; dia(x,S*.245,S*.118,C[2]); dia(x,S*.245,S*.098,C[1]); dia(x,S*.245,S*.074,C[3]); dia(x,S*.245,S*.046,C[5]); dia(x,S*.245,S*.022,C[0])
        x+=S/8; dia(x,S*.12,S*.034,C[4]); dia(x,S*.37,S*.034,C[4]); dia(x,S*.75,S*.118,C[5]); dia(x,S*.75,S*.098,C[0]); dia(x,S*.75,S*.068,C[2]); dia(x,S*.75,S*.04,C[4]); dia(x-S/8,S*.63,S*.034,C[3]); dia(x-S/8,S*.87,S*.034,C[3])
    a=np.array(im.resize((n,n),Image.LANCZOS)).astype('f4'); yy,xx=np.mgrid[:n,:n]; a*=(.88+.12*np.sin(xx*math.pi/2)[...,None])*(.90+.10*np.sin(yy*math.pi/1.5)[...,None]); a+=rng.normal(0,7,(n,n,1)); Image.fromarray(a.clip(0,255).astype('u1')).save('tx/p_kilim.png')
def petek():
    w,h=444,512; im,d=new(w,h,(24,20,16)); q=w*SS/6; r=q/math.sqrt(3)
    im=Image.new('RGB',(w*SS,h*SS),(24,20,16)); d=ImageDraw.Draw(im); rows=int(round(h*SS/(1.5*r)))//2*2; ry=h*SS/rows/1.5
    for j in range(-1,rows+2):
        for i in range(-1,8):
            cx=q*(i+.5*(j%2)); cy=1.5*ry*j; k=((i%6)*7+(j%rows)*13)%5; c=[(250,190,20),(255,205,46),(236,168,10),(250,196,30),(28,24,20)][k]; d.polygon([(cx+math.sin(math.pi/3*a)*r*.9,cy+math.cos(math.pi/3*a)*ry*.9) for a in range(6)],fill=c)
    im.resize((512,512),Image.LANCZOS).save('tx/p_petek.png')
def karbon():
    n=256; a=np.zeros((n,n,3),'f4'); yy,xx=np.mgrid[:n,:n]; c=16; i,j=xx//c,yy//c; t=((i-j)%4)<2; g=np.where(t,np.sin((xx%(c*2))/(c*2)*math.pi),np.sin((yy%(c*2))/(c*2)*math.pi)); a[...]=(28+38*g)[...,None]*np.array((1,1,1.12)); a+=rng.normal(0,2,(n,n,1)); Image.fromarray(a.clip(0,255).astype('u1')).save('tx/p_karbon.png')
def ahsap(nm,c0,c1,seed,k=1.):
    n=512; r=np.random.default_rng(seed); yy,xx=np.mgrid[:n,:n]/n; f=np.zeros((n,n))
    for o in range(1,6): p=r.random(4)*6.28; f+=np.sin(2*math.pi*(xx*r.integers(1,3)+yy*0)+p[0]+1.6*np.sin(2*math.pi*yy*o+p[1]))/o*.5
    g=np.sin(2*math.pi*(yy*9+f*.34*k)); g2=np.sin(2*math.pi*(yy*34+f*.9*k)); fib=r.normal(0,1,(n,n)); F=np.fft.fft2(fib); fx=np.fft.fftfreq(n)[None,:]; fy=np.fft.fftfreq(n)[:,None]; fib=np.real(np.fft.ifft2(F*np.exp(-(fx*70)**2-(fy*3)**2))); fib/=fib.std(); v=(.5+.26*g+.10*g2+.10*fib).clip(0,1)[...,None]; a=np.array(c0)*(1-v)+np.array(c1)*v; Image.fromarray(a.clip(0,255).astype('u1')).save(f'tx/{nm}.png')
def grip():
    n=256; yy,xx=np.mgrid[:n,:n]; u,v=(xx+yy)%16,(xx-yy)%16; h=np.minimum(np.minimum(u,16-u),np.minimum(v,16-v))/8; a=(34+46*h)[...,None]*np.array((1,.97,1.08)); a=a+rng.normal(0,3,(n,n,1)); Image.fromarray(a.clip(0,255).astype('u1')).save('tx/p_grip.png')
def pizza():
    n=512; im,d=new(n,n,(0,0,0)); S=n*SS; c=S/2; r0=np.random.default_rng(3)
    def blob(cx,cy,r,col,k=.06,m=40): d.polygon([(cx+math.cos(2*math.pi*i/m)*r*(1+k*math.sin(i*1.7+cx)+k*.6*math.sin(i*3.1+cy)),cy+math.sin(2*math.pi*i/m)*r*(1+k*math.sin(i*1.7+cx)+k*.6*math.sin(i*3.1+cy))) for i in range(m)],fill=col)
    d.rectangle((0,0,S,S),fill=(196,132,62)); blob(c,c,S*.47,(214,150,70),.012); blob(c,c,S*.42,(176,44,24),.012); blob(c,c,S*.40,(240,190,84),.03)
    for i in range(60): a,r=r0.random()*6.28,S*.37*math.sqrt(r0.random()); blob(c+math.cos(a)*r,c+math.sin(a)*r,S*(.02+.03*r0.random()),[(250,214,120),(232,168,66),(222,120,50)][i%3],.2)
    for i in range(11): a=i*2.399; r=S*.085*math.sqrt(i+.4); x,y=c+math.cos(a)*r,c+math.sin(a)*r; blob(x,y,S*.052,(120,22,18),.03); blob(x,y,S*.044,(186,44,34),.04); blob(x-S*.01,y-S*.01,S*.016,(214,90,70),.2)
    for i in range(16): a=i*2.399+1; r=S*.088*math.sqrt(i+.6); x,y=c+math.cos(a)*r,c+math.sin(a)*r; d.ellipse((x-S*.016,y-S*.016,x+S*.016,y+S*.016),fill=(40,40,38) if i%2 else (60,130,50)); d.ellipse((x-S*.006,y-S*.006,x+S*.006,y+S*.006),fill=(230,180,90))
    out(im,'p_pizza')
def govde():     # speckled dark coat
    n=256; a=np.full((n,n,3),1.)*np.array((44,44,52)); a+=rng.normal(0,6,(n,n,1)); Image.fromarray(a.clip(0,255).astype('u1')).save('tx/p_kum.png')
if __name__=='__main__':
    cini(); kilim(); petek(); karbon(); ahsap('p_ceviz',(52,26,14),(128,74,38),1); ahsap('p_acik',(150,104,60),(212,166,108),2,.7); ahsap('p_koyu',(26,14,12),(70,38,28),4); grip(); pizza(); govde()
    L=['p_cini','p_kilim','p_petek','p_karbon','p_ceviz','p_acik','p_koyu','p_grip','p_pizza']; o=Image.new('RGB',(5*260,520))
    for i,n in enumerate(L): o.paste(Image.open(f'tx/{n}.png').resize((256,256)),(i%5*260,i//5*260))
    o.save('tx/_desen.png')
