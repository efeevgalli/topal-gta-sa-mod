# -*- coding: utf-8 -*-
"""Grove Street in the stages of the story: every part around the point B (world coordinates inside this file)"""
exec(open('mkit.py',encoding='utf8').read())
import math; B=np.array([2488.,-1669.,12.4]); ZM=np.load('zem.npz'); IZ=np.load('izdus.npz'); COLS={}; LIGHTS={}; BULB=[]; HALO={}
def gz(x,y):
    i=(x-ZM['xs'][0])/.5; j=(y-ZM['ys'][0])/.5; a,b=int(i),int(j); f,g=i-a,j-b; q=ZM['g'][b:b+2,a:a+2]; q=np.where(np.isfinite(q),q,np.nanmin(q) if np.isfinite(q).any() else 12.4); return float((q[0,0]*(1-f)+q[0,1]*f)*(1-g)+(q[1,0]*(1-f)+q[1,1]*f)*g)
def solid(lo,hi,s=0): COLS.setdefault(CUR,[]).append((tuple(lo),tuple(hi),s))
def cyl(p,q,r0,r1,col,seg=8,kind=0,cap=False):
    p,q=np.array(p,'f8'),np.array(q,'f8'); d=(q-p)/np.linalg.norm(q-p); a=np.cross(d,(0,0,1) if abs(d[2])<.9 else (1,0,0)); a/=np.linalg.norm(a); b=np.cross(d,a); A=np.linspace(0,2*np.pi,seg+1); u=np.array(uvp(col)); P=[]
    for i in range(seg):
        e0,e1=a*np.cos(A[i])+b*np.sin(A[i]),a*np.cos(A[i+1])+b*np.sin(A[i+1]); w=[p+e0*r0,p+e1*r0,q+e1*r1,q+e0*r1]; P+=[[w[0],w[1],w[2]]]; r1>1e-6 and P.append([w[0],w[2],w[3]])
        if cap: P.append([q,q+e0*r1,q+e1*r1])
    P=np.array(P); n=np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]); m=P.mean(1); ax=p+np.outer((m-p)@d,d); f=((m-ax)*n).sum(1)<0 if not cap else None
    if f is not None: P[f]=P[f][:,::-1]
    else:
        for k in range(len(P)):
            o=m[k]-ax[k]; t=(n[k]@o) if np.linalg.norm(o)>1e-6 and abs(n[k]@d)<.9*np.linalg.norm(n[k]) else n[k]@d
            if t<0: P[k]=P[k][::-1]
    add('tev_renk',P,np.tile(u,(len(P),3,1)),kind)
def grid(G,tex,r=(0,0,1,1),kind=2):
    m,n=G.shape[0]-1,G.shape[1]-1; P=[];U=[]
    for j in range(m):
        for i in range(n):
            q=[G[j,i],G[j,i+1],G[j+1,i+1],G[j+1,i]]; t=[(r[0]+(r[2]-r[0])*(i+x)/n,r[3]+(r[1]-r[3])*(j+y)/m) for x,y in((0,0),(1,0),(1,1),(0,1))]; P+=[[q[0],q[1],q[2]],[q[0],q[2],q[3]]]; U+=[[t[0],t[1],t[2]],[t[0],t[2],t[3]]]
    add(tex,P,U,kind)
def bulb(p,c='gbright',r=.055,hal=.34):
    p=np.array(p,'f8'); V=[p+np.array(v)*r for v in((1,0,0),(0,1,0),(-1,0,0),(0,-1,0),(0,0,1),(0,0,-1.3))]; add('tev_renk',[[V[i],V[(i+1)%4],V[4]] for i in range(4)]+[[V[(i+1)%4],V[i],V[5]] for i in range(4)],np.tile(uvp(c),(8,3,1)),1); halo(p,hal,c); BULB.append((CUR,p,c,1.))
def halo(p,s,c):
    p=np.array(p,'f8'); HALO.setdefault(CUR+'h',[]).append((p,s,PAL[c]))
def wire(p,q,sag,step=1.25,cols=('gbright',),r=.012,skip=.6,hal=.34):
    p,q=np.array(p,'f8'),np.array(q,'f8'); L=np.linalg.norm(q-p); n=max(4,int(L/2.2)); f=lambda t:p+(q-p)*t-np.array([0,0,sag*4*t*(1-t)]); T_=np.linspace(0,1,n+1)
    for a,b in zip(T_[:-1],T_[1:]): cyl(f(a),f(b),r,r,'black',3)
    k=int((L-2*skip)/step)
    for i in range(k+1): t=(skip+i*(L-2*skip)/k)/L; bulb(f(t)-np.array([0,0,.07]),cols[i%len(cols)],hal=hal)
    return f
def flags(f,L,step=.62,w=.42,h=.5,off=0):
    n=int((L-1)/step)
    for i in range(n+1):
        t0=(.5+i*step)/L; t1=t0+w/L; a,b=f(t0),f(t1); c=(a+b)/2-np.array([0,0,h]); k=(i+off)%7; u0=(k*128+20)/1024; u1=(k*128+108)/1024; U=[(u0,775/1024),(u1,775/1024),((u0+u1)/2,888/1024)]; add('sk_bez',[[c,b,a],[c,a,b]],[[U[2],U[1],U[0]],[U[2],U[0],U[1]]],0)
def light(p,rgb,size=1.6,rng=9.,shad=6.,mode=0): LIGHTS.setdefault(CUR,[]).append((np.array(p)-B,rgb,size,rng,shad,mode)); BULB.append((CUR,np.array(p,'f8'),rgb,14.))
def put(n,x,y,yaw=0,s=1.,dz=0.,tilt=None,sink=0.,col=None):
    """a prop of the game standing on the ground"""
    o,_,_=prop(n); V=np.concatenate([v for v,_ in o]); R=rz(yaw)
    if tilt: q=np.radians(tilt); R=R@np.array([[1,0,0],[0,np.cos(q),-np.sin(q)],[0,np.sin(q),np.cos(q)]])
    W=V@R.T*s; c=(W.min(0)+W.max(0))/2; z=gz(x,y); at=(x-c[0],y-c[1],z-W[:,2].min()+dz-sink); place(n,at,yaw,s,R)
    if col: lo,hi=W.min(0),W.max(0); solid((x-(hi[0]-lo[0])/2*col,y-(hi[1]-lo[1])/2*col,z),(x+(hi[0]-lo[0])/2*col,y+(hi[1]-lo[1])/2*col,z+hi[2]-lo[2]+dz))
    return at
RB=('gbright','cbright','pink','green','orange','vbright')
# ================================================ 1  the lights come back: posts and strings of bulbs
CUR='isik'; PO=dict(A=(2469.5,-1652.4),B=(2480.5,-1652.3),C=(2494.,-1652.7),D=(2505.2,-1656.9),E=(2510.8,-1668.),F=(2503.6,-1682.6),G=(2486.9,-1685.1),H=(2471.4,-1678.3),I=(2467.9,-1669.2)); TOP={}
for k,(x,y) in PO.items():
    g=gz(x,y); cyl((x,y,g-.3),(x,y,g+5.3),.085,.06,'wood',8,cap=True); cyl((x,y,g-.02),(x,y,g+.34),.15,.12,'dark',8,cap=True); cyl((x,y,g+1.5),(x,y,g+1.62),.092,.092,'green',8); cyl((x,y,g+1.7),(x,y,g+1.82),.09,.09,'green',8); TOP[k]=np.array([x,y,g+5.2]); solid((x-.13,y-.13,g-.2),(x+.13,y+.13,g+5.3),43)
for a,b in zip('ABCDEFGHI','BCDEFGHI'): L=np.linalg.norm(TOP[a]-TOP[b]); wire(TOP[a],TOP[b],L*.045)
for a,b,s in(('B','G',.85),('A','F',1.0),('D','H',1.0)): wire(TOP[a],TOP[b],s,1.5)
for k in'BDFH': light(TOP[k]+np.array([0,0,.25]),(255,190,110),1.1,10.,7.); cyl(TOP[k]+np.array([0,0,.1]),TOP[k]+np.array([0,0,.36]),.05,.13,'gdark',8); bulb(TOP[k]+np.array([0,0,.42]),'gbright',.13,.9)
# ================================================ 0  neglect: rubbish on the ground
CUR='cop'
for n,x,y,a in(('BlackBag1',2474.6,-1653.2,20),('BlackBag2',2475.5,-1652.8,130),('cardboardbox2',2476.4,-1653.3,33),('BlackBag2',2510.3,-1671.4,75),('BlackBag1',2510.9,-1672.3,200),('BlackBag1',2482.2,-1685.0,10),('BlackBag2',2483.1,-1685.3,95),('cardboardbox4',2484.3,-1685.0,12),('BlackBag2',2468.6,-1671.8,140),('BlackBag1',2503.0,-1655.6,60)): put(n,x,y,a,sink=.03)
for n,x,y,a in(('PROC_RUBBISH_1',2473.,-1656.2,30),('PROC_RUBBISH_8',2480.5,-1658.8,75),('PROC_RUBBISH_6',2492.,-1656.5,10),('PROC_RUBBISH_4',2502.4,-1660.5,140),('PROC_RUBBISH_8',2506.6,-1670.,20),('PROC_RUBBISH_6',2499.5,-1680.,95),('PROC_RUBBISH_1',2489.,-1682.4,160),('PROC_RUBBISH_4',2478.4,-1679.6,50),('PROC_RUBBISH_8',2471.6,-1668.6,110),('PROC_RUBBISH_6',2486.5,-1667.,44),('PROC_RUBBISH_1',2495.6,-1670.4,200),('PROC_RUBBISH_6',2465.6,-1650.6,5),('PROC_RUBBISH_1',2476.3,-1650.4,80),('PROC_RUBBISH_4',2512.8,-1666.,10)): put(n,x,y,a,1.15)
put('junk_tyre',2504.3,-1682.0,0,.42); put('junk_tyre',2505.0,-1681.3,40,.42); put('junk_tyre',2466.4,-1678.6,70,.42); put('junk_tyre',2466.0,-1679.7,10,.42); put('CJ_SHTROLLY',2511.0,-1666.2,70,tilt=88); put('kb_couch06',2465.0,-1672.6,-62,col=.7); put('DYN_BOX_PILE_3',2465.3,-1652.6,4,col=.9); put('DYN_BOX_PILE_2',2508.5,-1678.4,48,col=.75); put('MED_HI_FI',2464.3,-1675.2,20,tilt=80)
# ================================================ 2  murals
CUR='resim'; grid(IZ['ev'],'sk_resim1'); grid(IZ['garaj'],'sk_resim2'); grid(IZ['kopru'],'sk_kopru',(.005,.02,.995,.98)); R_=IZ['yol']
def ring(tex,r=(0,0,1,1),turn=0):
    P=[];U=[]; M=R_[-1]; rad=np.linalg.norm(M[0][:2]-R_[0][0][:2]); f=lambda p:((p[0]-2489.5)/rad,(p[1]+1669)/rad)
    def uv(p): x,y=f(p); c,s=math.cos(math.radians(turn)),math.sin(math.radians(turn)); x,y=c*x+s*y,-s*x+c*y; return (r[0]+(r[2]-r[0])*(.5+.4995*x),r[1]+(r[3]-r[1])*(.5-.4995*y))
    for j in range(len(R_)-1):
        for i in range(R_.shape[1]-1):
            q=[R_[j,i],R_[j+1,i],R_[j+1,i+1],R_[j,i+1]]
            for t in((0,2,1),(0,3,2)):
                p=[q[k] for k in t]
                if np.linalg.norm(np.cross(p[1]-p[0],p[2]-p[0]))>1e-5:
                    if np.cross(p[1]-p[0],p[2]-p[0])[2]<0: p=p[::-1]
                    P.append(p); U.append([uv(k) for k in p])
    add(tex,P,U,2)
ring('sk_yol',turn=-90)
# ================================================ 5  the dark days: other names over the murals
CUR='kara'; Q=lambda a,b,c,d:(a/1024,b/1024,c/1024,d/1024); grid(IZ['ev'],'sk_kara',Q(8,660,1010,1014)); grid(IZ['garaj'],'sk_kara',Q(30,362,540,650)); grid(IZ['kopru'],'sk_kara',Q(8,664,1010,1010)); 
def road(x0,y0,w,h,yaw,tex,r,n=6,m=2):
    c,s=math.cos(math.radians(yaw)),math.sin(math.radians(yaw)); G=np.zeros((m+1,n+1,3))
    for j in range(m+1):
        for i in range(n+1): a,b=(i/n-.5)*w,(j/m-.5)*h; x,y=x0+a*c-b*s,y0+a*s+b*c; G[j,i]=(x,y,gz(x,y)+.05)
    grid(G,tex,r)
road(2489.5,-1669,11,3.8,-90,'sk_kara',Q(8,8,1012,356)); road(2478,-1662,5,2.6,-90,'sk_kara',Q(556,366,1004,646))
# ================================================ 3  the neighbourhood is together again: gate, tables, barbecue
CUR='tak'; X=2462.4; Y0,Y1=-1652.35,-1665.15
for y in(Y0,Y1):
    g=gz(X,y); box((X-.42,y-.42,g-.3),(X+.42,y+.42,g+.55),'grey'); box((X-.29,y-.29,g+.55),(X+.29,y+.29,g+6.35),'green',seg=1.2); box((X-.33,y-.33,g+2.6),(X+.33,y+.33,g+2.72),'gold'); box((X-.33,y-.33,g+4.4),(X+.33,y+.33,g+4.52),'gold'); box((X-.37,y-.37,g+6.35),(X+.37,y+.37,g+6.5),'gold'); solid((X-.42,y-.42,g-.3),(X+.42,y+.42,g+6.4),43)
    lathe((X,y,g+6.5),[(.10,0),(.16,.06),(.24,.22),(.20,.42),(.06,.52),(0,.52)],'gbright',12,kind=1); halo((X,y,g+6.76),1.5,'gbright'); light((X,y,g+6.76),(255,196,110),1.5,11.,8.)
g=max(gz(X,Y0),gz(X,Y1)); [box((X-.07,Y1+.29,g+z),(X+.07,Y0-.29,g+z+.10),'dark',seg=1.5) for z in(5.25,6.05)]
for i in range(13): y=Y1+.6+i*(Y0-Y1-1.2)/12; cyl((X,y,g+5.3),(X,y+(.42 if i%2 else -.42)*(1 if 0<i<12 else 0),g+6.1),.025,.025,'dark',4)
yc=(Y0+Y1)/2; w=3.3
for sx,(a,b) in((-1,(yc+w,yc-w)),(1,(yc-w,yc+w))): x=X+sx*.13; quad((x,a,g+4.95),(x,b,g+4.95),(x,a,g+6.52),'sk_bez',(.002,.006,.998,.243),8,2,1)
box((X-.12,yc-w-.06,g+4.89),(X+.12,yc+w+.06,g+4.95),'gold',skip='',seg=1.5); box((X-.12,yc-w-.06,g+6.52),(X+.12,yc+w+.06,g+6.58),'gold',seg=1.5); [box((X-.12,yc+s*w-(.06 if s<0 else 0),g+4.95),(X+.12,yc+s*w+(.06 if s>0 else 0),g+6.52),'gold') for s in(-1,1)]
for s in(-1,1): f=wire((X,yc+s*w,g+6.45),(X,(Y1 if s<0 else Y0)-s*.35,g+6.2),.35,.7); flags(f,abs((Y1 if s<0 else Y0)-s*.35-(yc+s*w)),off=2*s)
T1=dict(TOP); 
for a,b in(('A','I'),('B','H'),('C','F')): L=np.linalg.norm(T1[a]-T1[b]); p,q=T1[a]-np.array([0,0,.12]),T1[b]-np.array([0,0,.12]); f=lambda t,p=p,q=q,L=L:p+(q-p)*t-np.array([0,0,min(1.,L*.032)*4*t*(1-t)]); n=int(L/2.2); [cyl(f(i/n),f((i+1)/n),.010,.010,'black',3) for i in range(n)]; flags(f,L)
put('parktable1',2464.2,-1684.7,20,col=.62); put('DYN_BAR_B_Q',2461.0,-1684.0,200,col=.9); put('kb_couch02',2459.6,-1686.0,0) if 0 else None; put('LOW_HI_FI_3',2464.2,-1684.7,30,dz=.78); put('parkbench1',2513.9,-1673.6,8,col=.9); put('parkbench1',2499.5,-1651.0,-62,col=.8) if 0 else None; put('BBALL_ingame',2466.3,-1682.9,0,1.05)
g=gz(2461.6,-1683.2); wire((2468.0,-1682.0,gz(2468,-1682)+3.1),(2460.2,-1686.4,gz(2460.2,-1686.4)+3.1),.25,.6); [cyl((x,y,gz(x,y)-.1),(x,y,gz(x,y)+3.15),.05,.04,'wood',6,cap=True) for x,y in((2468.0,-1682.0),(2460.2,-1686.4))]; light((2464.,-1684.2,gz(2464,-1684.2)+3.),(255,190,110),.7,7.,5.)
# ================================================ 6  the party: stage, screen, kebab stall, colours everywhere
CUR='fest'; SX0,SX1,SY0,SY1=2454.6,2461.4,-1677.2,-1669.0; g=max(gz(x,y) for x in(SX0,SX1) for y in(SY0,SY1)); g0=min(gz(x,y) for x in(SX0,SX1) for y in(SY0,SY1)); H=g+1.0
box((SX0,SY0,g0-.2),(SX1,SY1,H),'vdark',seg=1.1); box((SX0-.02,SY0-.02,H-.07),(SX1+.03,SY1+.02,H+.02),'black',seg=1.1); solid((SX0,SY0,g0-.2),(SX1,SY1,H+.02),43); quad((SX1+.035,SY0,H-.20),(SX1+.035,SY1,H-.20),(SX1+.035,SY0,H-.10),'tev_renk',uvp('cbright')*2,8,1,1)
for i in range(3): z=H-.33*(i+1); box((2456.6,SY1+.34*i,g0-.2),(2458.2,SY1+.34*(i+1),z),'dark'); solid((2456.6,SY1+.34*i,g0-.2),(2458.2,SY1+.34*(i+1),z),43)
def truss(p,q,w=.16):
    p,q=np.array(p,'f8'),np.array(q,'f8'); L=np.linalg.norm(q-p); d=(q-p)/L; a=np.cross(d,(0,0,1) if abs(d[2])<.9 else (1,0,0)); a/=np.linalg.norm(a); b=np.cross(d,a); C_=[(a*s+b*t)*w for s,t in((1,1),(1,-1),(-1,-1),(-1,1))]; [cyl(p+c,q+c,.022,.022,'lgrey',4) for c in C_]; n=max(2,int(L/.55))
    for i in range(n): u,v=p+d*L*i/n,p+d*L*(i+1)/n; [cyl(u+C_[k],v+C_[(k+1)%4],.012,.012,'grey',3) for k in(range(4) if i%2 else (0,2))]
TX=SX0+.35; TZ=H+4.3
for y in(SY0+.25,SY1-.25): truss((TX,y,H),(TX,y,TZ)); truss((SX1-.35,y,H),(SX1-.35,y,TZ)); truss((TX,y,TZ),(SX1-.35,y,TZ)); solid((TX-.2,y-.2,H),(TX+.2,y+.2,TZ),43); solid((SX1-.55,y-.2,H),(SX1-.15,y+.2,TZ),43)
truss((SX1-.35,SY0+.25,TZ),(SX1-.35,SY1-.25,TZ)); truss((TX,SY0+.25,TZ),(TX,SY1-.25,TZ))
box((TX+.18,SY0+.85,H+.75),(TX+.34,SY1-.85,H+4.05),'black',seg=2.2); quad((TX+.35,SY0+.95,H+.85),(TX+.35,SY1-.95,H+.85),(TX+.35,SY0+.95,H+.85+3.1),'sk_bez',(.002,(262)/1024,.998,762/1024),6,3,1)
# the desk, the boxes
DX,DY=2458.6,(SY0+SY1)/2; box((DX-.42,DY-1.35,H),(DX+.42,DY+1.35,H+1.0),'black',seg=.7); quad((DX+.425,DY-1.32,H+.05),(DX+.425,DY+1.32,H+.05),(DX+.425,DY-1.32,H+.95),'sk_stand',(362/1024,424/512,1004/1024,502/512),4,2,1); solid((DX-.42,DY-1.35,H),(DX+.42,DY+1.35,H+1.0),43)
for s in(-1,1): lathe((DX-.02,DY+s*.62,H+1.0),[(.30,0),(.30,.05),(.27,.06),(0,.06)],'dark',18); lathe((DX-.02,DY+s*.62,H+1.06),[(.25,0),(.25,.012),(.09,.013)],'black',18); lathe((DX-.02,DY+s*.62,H+1.06),[(.09,.014),(0,.014)],'vbright',12,kind=1)
box((DX-.24,DY-.22,H+1.0),(DX+.24,DY+.22,H+1.08),'grey'); [box((DX-.18+.09*i,DY-.17+.12*j,H+1.08),(DX-.13+.09*i,DY-.11+.12*j,H+1.10),('cbright','gbright','pink','green')[(i+j)%4],kind=1) for i in range(4) for j in range(3)]
for y in(SY0+.75,SY1-.75):
    for k,(w,h) in enumerate(((.95,1.15),(.95,1.0),(.75,.7))):
        z=H+(0,1.15,2.15)[k]; x=SX1-.95; box((x-.36,y-w/2,z),(x+.36,y+w/2,z+h),'black',seg=.7); box((x+.36,y-w/2+.03,z+.03),(x+.375,y+w/2-.03,z+h-.03),'dark',seg=.7); r=min(w,h)*.36; lathe((x+.375,y,z+h/2),[(r+.03,0),(r+.03,.02),(r,.03),(r*.5,-.05),(r*.22,0),(0,.02)],'grey',18,ax='x'); lathe((x+.378,y,z+h/2),[(r+.045,0),(r+.03,.012)],'vbright',18,ax='x',kind=1)
    solid((SX1-1.31,y-.48,H),(SX1-.57,y+.48,H+2.85),43)
# moving lights on the truss: lamps, beams, colours
FC=(('pink',(255,70,170)),('cyan',(60,200,255)),('green',(80,255,120)),('orange',(255,150,40)),('vbright',(190,80,255)),('gbright',(255,220,110)))
for i in range(6):
    y=SY0+.9+i*(SY1-SY0-1.8)/5; p=np.array([SX1-.35,y,TZ-.28]); d=np.array([.62,(i-2.5)*.16,-.78]); d/=np.linalg.norm(d); cyl(p-d*.18,p+d*.18,.08,.13,'black',8); cyl(p+d*.18,p+d*.19,.12,.0,FC[i][0],8,kind=1); light(p+d*.25,FC[i][1],1.0,9.,0.,(3,5,4,6,3,5)[i]); HALO.setdefault('festh',[]).append((p+d*.2,'isin',d,PAL[FC[i][0]]))
for i in range(4):
    y=SY0+1.1+i*(SY1-SY0-2.2)/3; p=np.array([TX+.35,y,TZ+.2]); d=np.array([.55,(i-1.5)*.28,.8]); d/=np.linalg.norm(d); cyl(p-d*.1,p+d*.22,.09,.14,'black',8); HALO.setdefault('festh',[]).append((p+d*.2,'isin2',d,PAL[FC[(i*2+1)%6][0]]))
# kebab stall on the east side
KX0,KX1,KY0,KY1=2514.5,2516.7,-1669.3,-1666.1; g=max(gz(x,y) for x in(KX0,KX1) for y in(KY0,KY1)); g0=min(gz(x,y) for x in(KX0,KX1) for y in(KY0,KY1))
box((KX0,KY0,g0-.25),(KX0+.5,KY1,g+1.02),'red',seg=.8); box((KX0-.10,KY0-.05,g+1.02),(KX0+.55,KY1+.05,g+1.09),'wood',seg=.8); box((KX0+.5,KY0,g0-.25),(KX1,KY1,g+.04),'grey',seg=.8); box((KX1-.08,KY0,g),(KX1,KY1,g+2.5),'cream',seg=.8); solid((KX0-.1,KY0-.05,g0-.25),(KX0+.55,KY1+.05,g+1.09),43); solid((KX0+.5,KY0,g0-.25),(KX1,KY1,g+.04),43); solid((KX1-.08,KY0,g),(KX1,KY1,g+2.5),43)
quad((KX0-.012,KY1-.12,g+.12),(KX0-.012,KY0+.12,g+.12),(KX0-.012,KY1-.12,g+.86),'sk_stand',(16/1024,14/512,1008/1024,146/512),4,2,0)
for x in(KX0+.04,KX1-.08):
    for y in(KY0+.04,KY1-.04): cyl((x,y,g),(x,y,g+2.62),.035,.035,'lgrey',6)
def slope(x0,z0,x1,z1,y0,y1,r): quad((x0,y1,z0),(x0,y0,z0),(x1,y1,z1),'sk_bez',r,5,2,0); quad((x0,y0,z0-.01),(x0,y1,z0-.01),(x1,y0,z1-.01),'sk_bez',r,5,2,0)
slope(KX0-.75,g+2.32,KX1+.1,g+2.85,KY0-.15,KY1+.15,(0,902/1024,1,1.0)); quad((KX0-.76,KY1+.15,g+2.30),(KX0-.76,KY0-.15,g+2.30),(KX0-.76,KY1+.15,g+2.94),'sk_stand',(6/1024,6/512,1018/1024,202/512),5,1,1); box((KX0-.75,KY0-.15,g+2.29),(KX0-.70,KY1+.15,g+2.95),'red',seg=.9)
quad((KX1-.09,KY1-.35,g+1.25),(KX1-.09,KY1-1.45,g+1.25),(KX1-.09,KY1-.35,g+2.2),'sk_stand',(10/1024,214/512,336/1024,502/512),3,2,1)
# grill, skewers and the tall doner
box((KX0+.05,KY0+.35,g+1.09),(KX0+.45,KY0+1.45,g+1.22),'dark',seg=.6); quad((KX0+.08,KY0+1.42,g+1.225),(KX0+.08,KY0+.38,g+1.225),(KX0+.42,KY0+1.42,g+1.225),'tev_renk',uvp('orange')*2,3,1,1)
for i in range(7): y=KY0+.45+i*.15; cyl((KX0-.02,y,g+1.27),(KX0+.52,y,g+1.27),.010,.010,'lgrey',4); cyl((KX0+.08,y,g+1.27),(KX0+.40,y,g+1.27),.035,.035,'rdark',6,cap=True)
lathe((KX0+.27,KY1-.55,g+1.09),[(.16,0),(.16,.04),(.03,.05),(.03,.10),(.12,.12),(.17,.35),(.15,.62),(.08,.78),(.02,.80),(.02,.92),(0,.92)],'gdark',14); [cyl((KX0+.12,KY1-1.05-.11*i,g+1.09),(KX0+.12,KY1-1.05-.11*i,g+1.29),.035,.03,c,8,cap=True) for i,c in enumerate(('white','white','red','rdark'))]
wire((KX0-.74,KY1+.1,g+2.27),(KX0-.74,KY0-.1,g+2.27),.05,.4,RB,hal=.26); light((KX0+.4,(KY0+KY1)/2,g+2.2),(255,200,120),.5,7.,4.)
# colours across the street and balloons
for a,b,s in(('A','D',.9),('I','E',1.3),('C','H',1.1),('G','D',1.1)): p,q=TOP[a]-np.array([0,0,.25]),TOP[b]-np.array([0,0,.25]); f=wire(p,q,s,1.6,RB,hal=.36)
for j,(x,y,h) in enumerate(((2462.4,-1652.35,5.),(2462.4,-1665.15,5.),(2510.8,-1668.,3.6),(2503.6,-1682.6,3.6),(2494.,-1652.7,3.6),(2471.4,-1678.3,3.6))):
    r=np.random.default_rng(j); z=gz(x,y)+h
    for i in range(5):
        a=i*2*np.pi/5+j; p=np.array([x+.34*np.cos(a),y+.34*np.sin(a),z+.35+r.uniform(-.12,.25)]); cyl((x,y,z-.4),p-np.array([0,0,.2]),.004,.004,'white',3); lathe(p,[(0,-.24),(.06,-.19),(.17,-.04),(.185,.07),(.13,.19),(0,.235)],('green','gold','vbright','orange','cbright')[(i+j)%5],10)
if __name__=='__main__':
    o={}; keys=[]
    for i,((m,t,k),L) in enumerate(G3.items()): o[f'P{i}']=np.concatenate([p for p,_ in L]); o[f'U{i}']=np.concatenate([u for _,u in L]); keys.append(f'{m}|{t}|{k}')
    o['keys']=np.array(keys); np.savez('mah.npz',**o); import pickle; pickle.dump(dict(cols=COLS,lights=LIGHTS,bulb=[(a,b,PAL[c] if isinstance(c,str) else c,w) for a,b,c,w in BULB],halo=HALO,top=TOP),open('mah.pkl','wb'))
    T={}; 
    for i,k in enumerate(keys): T[k.split('|')[0]]=T.get(k.split('|')[0],0)+len(o[f'P{i}'])
    print(T,{k:len(v) for k,v in LIGHTS.items()},'bulbs',len(BULB),{k:len(v) for k,v in COLS.items()})
