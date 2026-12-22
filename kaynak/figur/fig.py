# -*- coding: utf-8 -*-
"""the hidden collector figures: a toy Topal with a big head, five series in the five outfits. Everything is made here from simple shapes; faces +y, stands on z=0"""
import numpy as np; from PIL import Image,ImageDraw,ImageFont,ImageFilter
SK=(214,160,128); HR=(34,29,27); W,H=1024,512; SS=3
PALN=dict(skin=SK,hair=HR,black=(18,16,22),white=(244,244,246),green=(38,122,62),beige=(188,160,116),orange=(236,108,28),purple=(96,44,172),navy=(26,30,54),gold=(244,190,64),cyan=(72,214,240),violet=(176,66,232),dark=(34,30,44),lip=(150,84,74),lgreen=(110,230,120),lorange=(255,160,70),grey=(120,118,130),rose=(198,140,110))
PK=list(PALN)
def uvp(c): i=PK.index(c); return (512+24+(i%10)*48)/W,(24+(i//10)*48)/H
CELL=dict(face=(0,0,256,256),mask=(256,0,256,256)); CELL.update({f's{k}':(k*200,256,200,200) for k in range(5)})
def fnt(s,b='impact.ttf'): return ImageFont.truetype('C:/Windows/Fonts/'+b,s*SS)
def atlas():
    im=Image.new('RGB',(W*SS,H*SS),(0,0,0)); d=ImageDraw.Draw(im); S=lambda *a:[v*SS for v in a]
    for i,c in enumerate(PK): x,y=512+(i%10)*48,(i//10)*48; d.rectangle(S(x,y,x+48,y+48),fill=PALN[c])
    # face: 256 square is the head seen from the front, eyes a little below the middle
    d.rectangle(S(0,0,255,255),fill=SK)
    def el(cx,cy,rx,ry,c): d.ellipse(S(cx-rx,cy-ry,cx+rx,cy+ry),fill=c)
    BR=(44,34,30); sh=Image.new('L',(256*SS,256*SS),0); q=ImageDraw.Draw(sh); q.ellipse(S(52,140,204,262),fill=130); q.rectangle(S(0,0,255,150),fill=0); q.ellipse(S(88,150,168,196),fill=0); sh=sh.filter(ImageFilter.GaussianBlur(6*SS)); im.paste(Image.new('RGB',sh.size,(92,66,56)),(0,0),sh)   # shadow of a beard
    for s in(-1,1):
        cx=128+s*42; el(cx,138,20,17,(250,250,250)); el(cx+(-s)*3,139,11.5,12.5,(74,44,26)); el(cx-s*3,139,6.5,7.5,(12,8,8)); el(cx-s*3+4,134,3,3,(255,255,255)); d.arc(S(cx-22,118,cx+22,158),190,350,fill=(30,20,18),width=5*SS)
        d.line(S(cx-26,104+(4 if s>0 else 9)*(-s*.6+.6),cx,98,cx+26,104+(9 if s>0 else 4)*(s*.6+.6)),fill=BR,width=10*SS,joint='curve'); el(cx+s*22,172,15,8,(226,148,124))
    d.polygon(S(96,190,112,181,128,185,144,181,160,190,150,193,128,191,106,193),fill=BR); d.arc(S(108,184,148,212),20,160,fill=(120,56,50),width=5*SS); el(128,226,20,14,BR); d.polygon(S(100,193,108,212,116,228,140,228,148,212,156,193,164,196,152,222,138,238,118,238,104,222,92,196),fill=BR)
    # masked face
    o=256; d.rectangle(S(o,0,o+255,255),fill=(240,240,244)); G=(238,184,58); K=(20,16,24)
    for s in(-1,1):
        cx=o+128+s*42; T=lambda P:[v*SS for x,y in P for v in(o+128+s*x,y)]
        d.polygon(T([(6,60),(30,84),(66,92),(92,70),(84,110),(80,150),(58,172),(26,168),(10,150)]),fill=K); d.polygon(T([(12,72),(32,96),(62,104),(80,92),(72,126),(50,116),(22,120)]),fill=(240,240,244)); d.polygon(T([(16,84),(34,102),(60,109),(74,102),(68,116),(48,111),(24,112)]),fill=G)
        el(cx,140,20,17,(250,250,250)); el(cx-s*3,140,11.5,12.5,(74,44,26)); el(cx-s*3,140,6.5,7.5,(12,8,8)); el(cx-s*3+4,135,3,3,(255,255,255)); d.polygon(T([(92,60),(112,90),(108,150),(88,206),(70,226),(84,190),(92,150),(96,110)]),fill=G)
    d.polygon(S(o+128,30,o+140,62,o+128,96,o+116,62),fill=G); d.ellipse(S(o+92,176,o+164,236),fill=K); d.ellipse(S(o+99,182,o+157,230),fill=SK); d.polygon(S(o+106,196,o+128,190,o+150,196,o+128,200),fill=BR); d.arc(S(o+110,194,o+146,214),20,160,fill=(120,56,50),width=4*SS); el(o+128,221,11,8,BR)
    # shirts, 200 px: the front of the body
    BG=[(38,122,62),(236,108,28),(96,44,172),(92,40,158),(26,30,54)]
    dog=Image.open('D:/GTASA_Yedek/Topal_model_kaynak/kiyafet/dog.png').convert('RGBA')
    def dg(cx,cy,w): t=dog.resize((w*SS,int(w*dog.height/dog.width)*SS),Image.LANCZOS); im.paste(t,(int(cx*SS-t.width/2),int(cy*SS-t.height/2)),t)
    def tx(cx,cy,s,sz,c,e=(16,12,24)): f=fnt(sz); b=d.textbbox((0,0),s,font=f,stroke_width=2*SS); d.text((cx*SS-(b[0]+b[2])/2,cy*SS-(b[1]+b[3])/2),s,font=f,fill=c,stroke_width=2*SS,stroke_fill=e)
    for k in range(5): d.rectangle(S(k*200,256,k*200+199,455),fill=BG[k])
    x=0; tx(x+100,352,'GROVE',46,(230,255,232)); [d.line(S(x+100+s*14,264,x+100+s*17,322),fill=(235,240,235),width=5*SS) for s in(-1,1)]; d.rounded_rectangle(S(x+50,396,x+150,452),12*SS,outline=(26,92,46),width=5*SS)
    x=200; tx(x+100,330,'ADANA',44,(255,255,255),(150,50,10)); tx(x+100,392,'01',62,(255,255,255),(150,50,10)); d.polygon(S(x+72,256,x+100,290,x+128,256),fill=(250,250,250))
    x=400; d.rectangle(S(x,256,x+199,306),fill=(244,244,246)); d.rectangle(S(x,306,x+199,316),fill=(72,214,240)); tx(x+100,350,'SULTAN',42,(255,255,255)); d.line(S(x+100,256,x+100,455),fill=(30,20,50),width=3*SS); d.rectangle(S(x,428,x+199,444),fill=(20,16,28))
    x=600; [d.polygon(S(x+a*40,256,x+a*40+40,256,x+a*40+20,300),fill=(244,190,64)) for a in range(5)]; dg(x+100,352,86); d.rectangle(S(x,414,x+199,455),fill=(20,16,24)); d.ellipse(S(x+68,404,x+132,458),fill=(244,190,64)); d.ellipse(S(x+80,414,x+120,448),fill=(176,66,232))
    x=800; d.polygon(S(x+62,256,x+100,372,x+138,256),fill=(246,246,248)); d.polygon(S(x+90,262,x+110,262,x+114,340,x+100,362,x+86,340),fill=(140,50,210)); [d.polygon(S(x+100+s*36,256,x+100+s*58,256,x+100+s*54,300,x+100,384),fill=(44,48,80)) for s in(-1,1)]; d.line(S(x+100,384,x+100,455),fill=(14,16,32),width=3*SS); [d.ellipse(S(x+103,z,x+111,z+8),fill=(200,200,214)) for z in(396,424)]
    return im.resize((W,H),Image.LANCZOS)
class M:
    def __init__(s): s.V=[];s.N=[];s.U=[];s.F=[];s.n=0;s.G=[]
    def add(s,V,N,U,F,glow=0): s.V.append(V); s.N.append(N/np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9)); s.U.append(U); s.F.append(np.asarray(F)+s.n); s.n+=len(V); s.G.append(np.full(len(V),glow))
def rx(a): c,s=np.cos(a),np.sin(a); return np.array([[1,0,0],[0,c,-s],[0,s,c]])
def ry(a): c,s=np.cos(a),np.sin(a); return np.array([[c,0,s],[0,1,0],[-s,0,c]])
def sup(m,c,r,col,e=(1.,1.),nu=14,nv=9,cell=None,box=None,taper=0.,R=np.eye(3),glow=0):
    """rounded shape; cell: the front half shows a picture seen from the front, box = (half width, z0, z1) of it"""
    v=np.linspace(-np.pi/2,np.pi/2,nv); u=np.linspace(0,2*np.pi,nu,endpoint=False)+np.pi/2; P=lambda a,p:np.sign(a)*np.abs(a)**p
    vv,uu=np.meshgrid(v,u,indexing='ij'); cv,sv,cu,su=np.cos(vv),np.sin(vv),np.cos(uu),np.sin(uu); X=P(cv,e[0])*P(cu,e[1]); Y=P(cv,e[0])*P(su,e[1]); Z=P(sv,e[0]); n=np.stack([P(cv,2-e[0])*P(cu,2-e[1])/r[0],P(cv,2-e[0])*P(su,2-e[1])/r[1],P(sv,2-e[0])/r[2]],-1).reshape(-1,3); k=1+taper*Z
    V=np.stack([X*r[0]*k,Y*r[1]*k,Z*r[2]],-1).reshape(-1,3)@R.T+np.array(c); n=n@R.T; F=[]
    for j in range(nv-1):
        for i in range(nu):
            a,b,c_,d=j*nu+i,j*nu+(i+1)%nu,(j+1)*nu+(i+1)%nu,(j+1)*nu+i
            if j>0: F.append((a,b,c_))
            if j<nv-2: F.append((a,c_,d))
    F=np.array(F); U=np.tile(uvp(col) if col else (0,0),(len(V),1))
    if cell:
        x,y,w,h=CELL[cell]; f=V[F]; front=(f[...,1].mean(1)>c[1]+.0*r[1]); hw,z0,z1=box; m.add(V,n,U,F[~front],glow); q=F[front]; u_=np.clip(.5+(-V[:,0]+c[0])/(2*hw)*1.,.01,.99); v_=np.clip(1-(V[:,2]-z0)/(z1-z0),.01,.99); m.add(V,n,np.c_[(x+u_*w)/W,(y+v_*h)/H],q,glow); return
    m.add(V,n,U,F,glow)
def cap(m,a,b,ra,rb,col,nu=9): # an arm: rounded at both ends
    a,b=np.array(a,float),np.array(b,float); d=b-a; L=np.linalg.norm(d); d/=L; s=np.cross(d,[0,1,0]); s/=np.linalg.norm(s); t=np.cross(d,s); pr=[(-ra*.95,ra*.25),(-ra*.6,ra*.8),(0,ra),(L*.5,(ra+rb)/2),(L,rb),(L+rb*.6,rb*.8),(L+rb*.95,rb*.25)]; V=[];N=[];F=[]
    for h,r in pr:
        for i in range(nu): q=2*np.pi*i/nu; w=s*np.cos(q)+t*np.sin(q); V.append(a+d*h+w*r); N.append(w+d*(-.8 if h<0 else .8 if h>L else 0))
    for j in range(len(pr)-1):
        for i in range(nu): p=[j*nu+i,j*nu+(i+1)%nu,(j+1)*nu+(i+1)%nu,(j+1)*nu+i]; F+=[(p[0],p[2],p[1]),(p[0],p[3],p[2])]
    m.add(np.array(V),np.array(N),np.tile(uvp(col),(len(V),1)),F)
def lathe(m,pr,col,nu=24,glow=0,c=(0,0,0)):
    V=[];N=[];F=[]
    for (r0,z0),(r1,z1) in zip(pr,pr[1:]):
        k=len(V); nz,nr=(r0-r1),(z1-z0)
        for i in range(nu): q=2*np.pi*i/nu; V+=[(r0*np.cos(q)+c[0],r0*np.sin(q)+c[1],z0+c[2]),(r1*np.cos(q)+c[0],r1*np.sin(q)+c[1],z1+c[2])]; N+=[(nr*np.cos(q),nr*np.sin(q),nz)]*2
        for i in range(nu): a,b,c_,d=k+2*i,k+2*((i+1)%nu),k+2*((i+1)%nu)+1,k+2*i+1; F+=[(a,b,c_)]*(r0>1e-6)+[(a,c_,d)]*(r1>1e-6)
    m.add(np.array(V,float),np.array(N,float)+1e-9,np.tile(uvp(col),(len(V),1)),F,glow)
def tube(m,P,r,col,nu=6,closed=True):
    P=np.array(P,float); n=len(P); V=[];N=[];F=[]
    for i in range(n):
        d=P[(i+1)%n]-P[i-1] if closed or 0<i<n-1 else (P[1]-P[0] if i==0 else P[-1]-P[-2]); d/=np.linalg.norm(d); s=np.cross(d,[0,1,0] if abs(d[1])<.9 else [0,0,1]); s/=np.linalg.norm(s); t=np.cross(d,s)
        for j in range(nu): q=2*np.pi*j/nu; w=s*np.cos(q)+t*np.sin(q); V.append(P[i]+w*r); N.append(w)
    for i in range(n if closed else n-1):
        for j in range(nu): a,b,c,d=i*nu+j,i*nu+(j+1)%nu,((i+1)%n)*nu+(j+1)%nu,((i+1)%n)*nu+j; F+=[(a,c,b),(a,d,c)]
    m.add(np.array(V),np.array(N),np.tile(uvp(col),(len(V),1)),F)
def toy(k):
    m=M(); RING=['lgreen','lorange','cyan','gold','violet'][k]; lathe(m,[(0,0),(.098,0),(.098,.022),(.090,.030),(0,.030)][1:],'black',26); lathe(m,[(.0985,.007),(.0985,.017)],RING,26,1); b=.030
    SH=['white','black','black','white','black'][k]; LG=['beige','orange','purple','black','navy'][k]
    for s in(-1,1):
        sup(m,(s*.036,.014,b+.018),(.028,.046,.020),SH,(.7,.9),12,7)
        if k==1: sup(m,(s*.035,0,b+.052),(.022,.024,.030),'orange',(.6,1),10,6); sup(m,(s*.036,0,b+.088),(.032,.034,.028),'white',(.5,.8),12,6)
        elif k==3: sup(m,(s*.035,0,b+.050),(.025,.027,.030),'white',(.6,1),10,6); sup(m,(s*.036,0,b+.088),(.030,.031,.030),'black',(.6,.9),12,6)
        else: sup(m,(s*.036,0,b+.068),(.030,.031,.046),LG,(.5,.9),12,7)
    TZ=b+.146; sup(m,(0,0,TZ),(.066,.046,.052),['green','orange','purple','purple','navy'][k],(.55,.75),20,10,f's{k}',(.066,TZ-.052,TZ+.052),-.06)
    AR=['green','orange','purple','purple','navy'][k]; HD=['skin','skin','black','white','skin'][k]; P=[((.066,.0,TZ+.030),(.100,.012,TZ-.034)),((.066,0,TZ+.030),(.106,.020,TZ-.020)),((.066,0,TZ+.030),(.092,.030,TZ-.036)),((.064,0,TZ+.032),(.118,.004,TZ+.078)),((.066,0,TZ+.030),(.098,.008,TZ-.036))][k]
    for s in(-1,1):
        a,e=[np.array(q)*[s,1,1] for q in P]
        if k==2 and s<0 or k==0 and s<0: e=np.array([-.112,.012,TZ+.074])           # one arm greets
        if k==1: mid=a+(e-a)*.42; cap(m,a,mid,.022,.023,AR); cap(m,mid,e,.015,.014,'skin')
        else: cap(m,a,e,.022,.019,AR)
        d=(e-a)/np.linalg.norm(e-a); sup(m,e+d*.020,(.021,.021,.021),HD,(1,1),10,7)
        if k==3: cap(m,e-d*.012,e-d*.004,.0215,.0215,'gold')
    if k==0: sup(m,(0,-.034,TZ+.050),(.058,.032,.024),'green',(1,1),14,7)
    HZ=b+.272; HR_=(.098,.086,.084); MK=k==3
    sup(m,(0,0,TZ+.056),(.026,.026,.022),'skin' if not MK else 'white',(1,1),10,5)
    sup(m,(0,0,HZ),HR_,'white' if MK else 'skin',(.82,.86),28,16,'mask' if MK else 'face',(.1015,HZ-.086,HZ+.086)); sup(m,(0,.088,HZ-.016),(.013,.012,.012),'white' if MK else 'rose',(1,1),9,6)
    for s in(-1,1): sup(m,(s*.098,-.004,HZ-.010),(.010,.017,.021),'gold' if MK else 'skin',(1,1),9,6)
    if MK:
        for s in(-1,1): tube(m,[(s*.10*np.cos(q),-.002-.02*np.sin(q*2),HZ+.095*np.sin(q)) for q in np.linspace(-.35,1.05,9)],.0075,'gold',6,False)
        tube(m,[(0,.088*np.cos(q)*.98,HZ+.088*np.sin(q)) for q in np.linspace(.75,2.5,9)],.006,'gold',6,False)
    else:
        rg=np.random.default_rng(4); L=[]             # curls: a cap of hair and round tufts on it
        sup(m,(0,-.010,HZ+.024),(.103,.086,.078),'hair',(.85,.9),20,11)
        for i in range(260):
            z=rg.uniform(-.45,1); q=rg.uniform(0,2*np.pi); w=np.sqrt(max(0,1-z*z)); p=np.array([w*np.cos(q),w*np.sin(q),z])
            if p[1]>.30 and p[2]<.50-.10*(abs(p[0])>.55): continue
            if p[1]>-.2 and p[2]<.12: continue
            if all(np.linalg.norm(p-o)>.36 for o in L): L.append(p)
        for p in L: r=.021+.006*rg.random(); sup(m,(p[0]*.098,-.012+p[1]*.082,HZ+.022+p[2]*.076),(r,r,r*.95),'hair',(1,1),8,5)
        for s in(-1,1):         # glasses
            cx=s*.0405; O=[]
            for q in np.linspace(0,2*np.pi,14,endpoint=False): x=cx+.0325*np.sign(np.cos(q))*abs(np.cos(q))**.6; z=HZ-.0035+.0255*np.sign(np.sin(q))*abs(np.sin(q))**.6; O.append((x,.0985-.55*(abs(x)/.098)**2.6*.086-.0,z))
            tube(m,O,.0046,'black',6); tube(m,[(s*.0735,.075,HZ+.006),(s*.094,.045,HZ+.006),(s*.104,.000,HZ+.004)],.0040,'black',6,False)
        tube(m,[(-.009,.0985,HZ+.002),(0,.100,HZ+.005),(.009,.0985,HZ+.002)],.0042,'black',6,False)
    if k==4: sup(m,(0,.047,TZ+.047),(.017,.008,.009),'violet',(1,1),10,6)
    V,N_,U,F,Gl=[np.concatenate(x) for x in(m.V,m.N,m.U,m.F,m.G)]; f=V[F]; n=np.cross(f[:,1]-f[:,0],f[:,2]-f[:,0]); bad=(n*N_[F].mean(1)).sum(1)<0; F[bad]=F[bad][:,[0,2,1]]; ok=np.linalg.norm(n,axis=1)>1e-12; F=F[ok]
    l=np.array([.35,.55,.76]); l/=np.linalg.norm(l); d=np.clip(N_@l,0,1); up=N_[:,2]*.5+.5; c=.46+.20*up+.44*d; c*=.80+.20*np.clip((V[:,2]-.02)/.12,0,1); c=np.where(Gl>0,1,np.minimum(c,1))
    return V,U,F,c
if __name__=='__main__':
    atlas().save('tfg_figur.png'); o={}
    for k in range(5): V,U,F,c=toy(k); o[f'P{k}'],o[f'U{k}'],o[f'C{k}']=V[F],U[F],c[F]; print(k,len(V),'points',len(F),'triangles',V.min(0).round(3),V.max(0).round(3))
    np.savez('fig.npz',**o)
