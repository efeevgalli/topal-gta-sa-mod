from kiyafet import *
E_=E; BASE=np.array(E.BASE,float); PUR=(74,30,140); VIO=(176,66,232); CYA=(60,205,235); GOLD=np.array((214,160,52.)); INK=(14,11,20)
def mix(C,m,c): m=np.clip(np.asarray(m,float),0,1)[...,None]; return C*(1-m)+np.asarray(c,float)*m
def ln(d,w,px=.0012): return np.clip((w-np.abs(d))/px+.5,0,1)          # a line of half width w at distance d
def ge(d,px=.0012): return np.clip(d/px+.5,0,1)
def box2(y,z,y0,y1,z0,z1,r=.008):     # signed distance of a rounded rectangle
    qx=np.abs(y-(y0+y1)/2)-(y1-y0)/2+r; qz=np.abs(z-(z0+z1)/2)-(z1-z0)/2+r; return np.hypot(np.maximum(qx,0),np.maximum(qz,0))+np.minimum(np.maximum(qx,qz),0)-r
def stitch(C,d,l=1.): C=mix(C,ln(d,.0013)*.55,(8,6,10)); return mix(C,ln(d-.0042,.0008)*.30,(255,250,240))
def hmap(m):
    """depth of the front of the body: x at (y,z)"""
    V,F=m['V'],m['F']; N=out_n(V,F); q=(N[F].mean(1)[:,0]>.05)&(m['a'][F].mean(1)<.55); uv=np.stack([.5+V[F[q]][...,1]/.7,(.58-V[F[q]][...,2])/.80],2); A,Mk,_=ST.raster(F[q],uv,np.column_stack([V[:,0],N]),400); A=ST.fill(A,Mk,20); return lambda y,z:samp(A,.5+np.asarray(y)/.7,(.58-np.asarray(z))/.80)
def strip(hm,yl,yr,z0,z1,n=22,off=.006,cols=(0,.06,.5,.94,1),more=()):
    z=np.array(sorted(set(np.linspace(z0,z1,n).round(5))|set(more),reverse=z0>z1)); n=len(z); L=[]
    for c in cols: y=yl(z)*(1-c)+yr(z)*c; h=hm(y,z); o=off if 0<c<1 else .0005; L.append(np.column_stack([h[:,0],y,z])+un(h[:,1:4])*o)
    L=np.array(L); m=ringmesh(L,False); m['uv']=m['uv'][:,::-1].copy(); c=np.array(cols); m['uv'][:,0]=np.repeat(c,n); m['uv'][:,1]=np.tile((z-z0)/(z1-z0),len(c)); return orient(m,np.tile([1.,0,0],(len(m['V']),1)))
def ring(m,z0,z1,off,n=56,rows=(0,.12,.5,.88,1)):
    V=m['V'][m['a']<.3]; c=np.array([.012,0]); th=np.arctan2(V[:,1],V[:,0]-c[0]); R=np.hypot(V[:,0]-c[0],V[:,1]); ang=np.linspace(-np.pi,np.pi,n,endpoint=False); L=[]
    for f in rows:
        z=z0+(z1-z0)*f; d=np.abs((ang[:,None]-th[None]+np.pi)%(2*np.pi)-np.pi); w=np.exp(-(d/.10)**2-((V[:,2]-z)/.016)[None]**2)*np.exp((R-.15)/.01)[None]+1e-12; r=(w*R[None]).sum(1)/w.sum(1)+(off if 0<f<1 else -.002); L.append(np.column_stack([c[0]+np.cos(ang)*r,np.sin(ang)*r,np.full(n,z)]))
    q=ringmesh(L); q['uv'][:,1]=1-np.repeat(np.array(rows),n+1); return orient(q,un((q['V']-[c[0],0,0])*[1,1,0])),ang
def cuff(t0,t1,off,armm):
    """ring round both wrists"""
    P=armm[0]; t,ax,ph=armc(P); o=[]
    for s,k in((1,30),(-1,20)):
        b,c=J[k+3],J[k+4]; v=un(c-b); e1=un(np.array([1.,0,0])-v*v[0]); e2=np.cross(v,e1); q=(P[:,1]*s>0)&(np.abs(t-t1+.02)<.06); r=np.linalg.norm(P[q]-ax[q],axis=1); a=np.arctan2((P[q]-ax[q])@e2,(P[q]-ax[q])@e1); an=np.linspace(-np.pi,np.pi,16,endpoint=False); d=np.abs((an[:,None]-a[None]+np.pi)%(2*np.pi)-np.pi); w=np.exp(-(d/.4)**2)+1e-9; rr=(w*r[None]).sum(1)/w.sum(1); L=[]
        for tt,g in((t0,off),(t1,off),(t1+.006,off-.003),(t1-.02,.000)): L.append(b+v*FL*(tt-1)+np.outer((rr+g)*np.cos(an),e1)+np.outer((rr+g)*np.sin(an),e2))
        m=ringmesh(L); n_=len(m['V']); axp=b+np.outer((m['V']-b)@v,v); o.append(orient(m,un(m['V']-axp)))
    return dict(V=np.vstack([x['V'] for x in o]),N=np.vstack([x['N'] for x in o]),uv=np.vstack([x['uv'] for x in o]),F=np.vstack([o[0]['F'],o[1]['F']+len(o[0]['V'])]))
hand_only=None
def hands():
    """only the hands and a little of the wrist, for long sleeves"""
    V,N,U,F,Wt=E.M['arms']; t,_,_=armc(V); q=(t[F]>1.70).any(1); u,iv=np.unique(F[q],return_inverse=True); return [V[u],N[u],U[u],iv.reshape(-1,3),Wt[u]]
neckW=None
SET=[]
def ribs(C,x,n,k): return C*(1-.30*k*(np.sin(x*n)<-.2))[...,None]
# ================================================================================================ 1 Grove hoodie
def o1():
    m=lip(top(1.93,-.15,(.030,.030,.024,.017,.011),((0,.5,1,1.6,1.84,1.93),(.014,.024,.026,.026,.021,.009)),bump=.004),.14,0,lambda P:np.abs(P[:,1])>.30); G0=np.array((44,98,54.)); wd=word('GROVE STREET','got',(236,232,214),(16,34,20),9); lg=word('topal','gta',(236,232,214),(16,34,20),9); st=word('4 LIFE','impact.ttf',(236,232,214))
    def p(G):
        C=G0*G['l'][...,None]**1.35; b=~G['arm']; y,z,t=G['y'],G['z'],G['t']; th=np.arctan2(y,G['x']-.012); hem=b*ge(G['hb']+.050-z); C=ribs(C,th,150,hem); C=stitch(C,np.where(b,z-G['hb']-.050,9)); cu=G['arm']*ge((t-1.80)*FL); C=ribs(C,G['ph'],34,cu); C=stitch(C,np.where(G['arm'],(1.80-t)*FL,9))
        f=b&G['fr']; pk=box2(y,z,-.128,.128,-.085,.075,.012); cut=(np.abs(y)-(.128-.055*sm(z,-.03,.075))); d=np.maximum(pk,cut); C=np.where(f[...,None],mix(C,ge(-d)*.16,(120,190,130)),C); C=np.where(f[...,None],stitch(C,d),C)
        for s in(1,-1): e=y-s*(.030+.012*np.sin((z-.30)*9)); on=f*(z>.30)*(z<.50); C=mix(C,ln(e-.004*s,.0065)*on*.35,(6,14,8)); C=mix(C,ln(e,.0036)*on,(232,228,210)); C=mix(C,(np.hypot(e,z-.302)<.0065)*f,(190,186,170))
        C=stitch(C,np.where(b&~G['fr']|G['arm'],9,9)); C=decal(C,G,wd,0,.245,.285,1,.054); C=decal(C,G,lg,0,.235,.27,-1); return decal(C,G,st,0,.150,.10,-1)
    A_=np.linspace(0,2*np.pi,13)
    hood=collar(lambda a,b:[( (.010+.030*b)*(.95+np.cos(q)), .006-.026*b+(.013+.050*b)*np.sin(q)) for q in A_]); hood=orient(hood,un(hood['V']-(C0+0)) if 0 else hood['N']); im=np.zeros((64,64,3)); v=np.linspace(0,1,64)[:,None]; inn=np.exp(-((v-.5)/.13)**2); r=np.random.default_rng(4); im[:]=G0; im*=(1+.10*np.sin(np.arange(64)/64*2*np.pi*3)[None]*np.sin(v*9)+r.normal(0,.03,(64,64)))[...,None]; im*=(1-.62*inn)[...,None]
    P,at=topparts(m,p,[(hood,im,NW)],G0); lg_=legs()
    def q(G):
        C=np.array((156,132,94.))*G['l'][...,None]**1.1; an,z=G['an'],G['z']; ou=an*.078; d=box2(ou,z,-.062,.062,-.60,-.415,.008); C=mix(C,ge(-d)*.18,(196,170,126)); C=stitch(C,d); C=stitch(C,np.where(np.abs(ou)<.066,z+.452,9)); C=mix(C,(np.hypot(ou,z+.472)<.006),(70,56,38)); C=stitch(C,np.where((z<-.05),(np.abs(an)-np.pi)*.08+.004,9)); fr=np.abs(an-np.pi/2)*.08; C=stitch(C,np.where((z>-.235)&(z<-.06),(an-1.05)*.085-(z+.06)*.35,9)); bk=box2((an+np.pi/2)*.09,z,-.045,.045,-.27,-.14,.01); C=stitch(C,bk); C=stitch(C,z-G['z1']-.018); return C
    L,al=legparts(lg_,q,(150,126,90),shoeim((236,238,236),(214,216,214),(44,128,66),(130,136,130),(250,250,250),(44,128,66))); return dict(top=(P,at,m),legs=(L,al,lg_),arms='hands')
def NW(V): return near(V,E.M['collar'][0],E.M['collar'][4])
# ================================================================================================ 2 the football kit of Adana
def bridge():
    """Taskopru: the old stone bridge over the Seyhan, as a flat shape"""
    im=Image.new('L',(1200,300),0); d=ImageDraw.Draw(im); d.polygon([(0,96),(600,40),(1200,96),(1200,300),(0,300)],fill=255)
    for k in range(9):
        c=600+(k-4)*132; r=52-abs(k-4)*2; tp=120+abs(k-4)*10; d.pieslice([c-r,tp,c+r,tp+2*r],180,360,fill=0); d.rectangle([c-r,tp+r,c+r,300],fill=0)
        if k<8: q=c+66; d.pieslice([q-10,128,q+10,150],180,360,fill=0); d.rectangle([q-10,139,q+10,170],fill=0)
    return im
def o2():
    m=top(.66,-.140); OR=np.array((236,112,28.)); NA=np.array((22,32,70.)); wa=word('ADANA','impact.ttf',(250,250,250),NA,10); w0=word('01','impact.ttf',(250,250,250),NA,12); wt=word('TOPAL','impact.ttf',(250,250,250),NA,10); br=bridge(); brc=Image.merge('RGBA',[Image.new('L',br.size,c) for c in(168,58,14)]+[br.filter(ImageFilter.GaussianBlur(1))]); w1=word('01','impact.ttf',NA)
    def p(G):
        y,z,t=G['y'],G['z'],G['t']; g=np.clip((z+.14)/.6,0,1)[...,None]; C=(OR*g+np.array((214,74,18.))*(1-g))*G['l'][...,None]; b=~G['arm']; C=C*(1-.07*(np.sin(y*2*np.pi/.030)>0)*b)[...,None]; C=decal(C,G,brc,0,-.045,.56,1,.17); C=decal(C,G,brc,0,-.045,.56,-1,.17)
        sd=np.abs(np.abs(np.arctan2(y,G['x']-.012))-1.571); C=mix(C,b*ge((.30-sd)*.15)*ge(.33-z),NA); C=mix(C,b*ln((sd-.33)*.15,.0022)*ge(.33-z),(250,250,250)); C=mix(C,b*ln((z-G['hb']-.012),.006),NA)
        a=G['arm']; C=mix(C,a*ge((t-.30)*UL),np.array((246,246,248))*1.); C=np.where((a&(t>.30))[...,None],C*np.clip(G['l'],.75,1.1)[...,None],C); C=mix(C,a*ln((t-.30)*UL,.004),NA); C=mix(C,a*ln((t-.59)*UL,.007),NA); C=mix(C,a*ln((t-.50)*UL,.004),OR)
        v=np.abs(y)-(z-.400)*.62; f=b&G['fr']&(z>.36); C=mix(C,f*ge(.011-np.abs(v+.006))*(z>.395),NA); C=mix(C,f*ge(-(v+.012))*(z>.40),(250,250,250))
        C=decal(C,G,wa,0,.240,.25,1); C=decal(C,G,w1,-.095,.325,.036,1); C=decal(C,G,wt,0,.365,.19,-1); return decal(C,G,w0,0,.185,.215,-1)
    col=collar([(.0085,-.008),(.0085,.004),(.003,.011),(-.0045,.010),(-.0075,-.006)]); cim=np.zeros((20,20,3)); cim[:]=(248,248,250); cim[:7]=NA; P,at=topparts(m,p,[(col,cim,NW)],OR); s=lip(legs(0,-.435,.020),.05,0,lambda P:P[:,2]<-.40); sh=shins()
    s['an']=np.arctan2(s['V'][:,0]-np.interp(s['V'][:,2],[-.934,-.453,0],[-.004,.020,.012]),np.abs(s['V'][:,1])-np.interp(s['V'][:,2],[-.934,-.453,0],[.170,.140,.112]))
    def q(G):
        C=np.array((244,244,248.))*np.clip(G['l'],.7,1.08)[...,None]; ou=G['an']*.09; C=mix(C,ge(.024-np.abs(ou)),NA); C=mix(C,ge(.011-np.abs(ou)),OR); C=mix(C,ln(G['z']-G['z1']-.010,.005),NA); d=(G['an']-np.pi/2)*.09; u=.5+(d-.0)/.07; v=.5-(G['z']+.335)/.07; k=(u>0)&(u<1)&(v>0)&(v<1); im=np.asarray(w1.resize((120,120)),float); qq=samp(im,np.clip(1-u,0,1),np.clip(v,0,1)); return C
    def leg(at):
        V,F,N=sh['V'],sh['F'],sh['N']; sg=np.where(V[:,1]>=0,1,-1); cz=np.interp(V[:,2],[-.99,-.934,-.453,-.30],[.170,.170,.140,.130]); cx=np.interp(V[:,2],[-.99,-.934,-.453,-.30],[.0,-.004,.030,.030]); an=np.arctan2(V[:,0]-cx,V[:,1]*sg-cz); u=an[F]/(2*np.pi)+.5; wr=np.ptp(u,axis=1)>.5; qv=u[wr]; u[wr]=np.where(qv<.5,qv+1,qv); z0,z1=V[:,2].max(),V[:,2].min(); y0,hh=216,290; uvf=np.stack([(4+np.clip(u/1.12,0,1)*500)/512,(y0+(z0-V[F][...,2])/(z0-z1)*hh)/512],2); A,M=at.maps(F,uvf,np.column_stack([V,N])); z=A[...,2]; r=np.random.default_rng(6); S=ST.noise(r,512,512,18,18); S2=ST.noise(r,512,512,90,90); ix=np.arange(512)[None].repeat(512,0); a=((ix-4)/500*1.12-.5)*2*np.pi
        C=BASE*(1+.012*S+.012*S2-.035*np.exp(-((z+.455)/.030)**2)*(np.sin(a)>.2))[...,None]+np.array((4,-3,-3))*(np.exp(-((z+.455)/.03)**2)*(np.sin(a)>0))[...,None]
        im=Image.new('L',(2048,2048),0); D=ImageDraw.Draw(im); n=int(2600)
        for _ in range(n):
            x,yy=r.uniform(8,500),r.uniform(y0+18,y0+170); L=r.uniform(5,9); th=np.pi/2+r.normal(0,.35); D.line([(x*4,yy*4),((x+np.cos(th)*L*.5)*4,(yy+np.sin(th)*L*.5)*4),((x+np.cos(th+.2)*L)*4,(yy+np.sin(th+.2)*L)*4)],fill=int(r.uniform(60,130)),width=3)
        hr=np.asarray(im.resize((512,512),Image.BOX),float)/255; C=mix(C,hr*.8*ge(z+.595,.02),(52,36,27)); so=ge(-.60-z); K_=OR*(1-.10*(np.sin(a*46)>0))[...,None]*(1+.03*S)[...,None]; K_=mix(K_,ln(z+.622,.008),(250,250,250)); K_=mix(K_,ln(z+.650,.005),NA); K_=mix(K_,ge(z+.612),NA); C=C*(1-so[...,None])+K_*so[...,None]; at.put(M,C); V2,W2,uv,F2,i=split_uv(V,sh['W'],F,uvf); return (V2,N[i],uv,F2,W2)
    P2,al=legparts_box(s,q,(240,240,244),shoeim((26,34,72),(240,240,244),(246,126,40),(10,14,34),(250,250,250),(246,126,40)),[leg],204); return dict(top=(P,at,m),legs=(P2,al,s),arms=None)
def legparts_box(m,paint,bg,shoe,extra,hh):
    """like legparts, but the trousers use only the upper part of the picture"""
    global _hh
    V=m['V']; import kiyafet as k0; o=k0.Atlas.maps
    def mp(s,F,uvf,attr):
        if mp.n==0: uvf[...,1]=(4+(uvf[...,1]*512-4)/504*(hh-4))/512
        mp.n+=1; return o(s,F,uvf,attr)
    mp.n=0; k0.Atlas.maps=mp
    try: return legparts(m,paint,bg,shoe,extra)
    finally: k0.Atlas.maps=o
# ================================================================================================ 3 the driver of the Sultan
def o3():
    m=lip(top(1.93,-.070,(.010,.010,.011,.010,.009),((0,.5,1,1.6,1.93),(.009,.013,.015,.013,.006)),hang=.986,wave=.5,bump=.003),.10,0,lambda P:np.abs(P[:,1])>.30); P0=np.array((82,34,156.)); BK_=(20,18,26); WH=(240,240,246); su=word('SULTAN','impact.ttf',WH,BK_,8); tp=word('topal','gta',(90,215,240),BK_,9,(190,70,235)); no=word('01','impact.ttf',(20,18,26)); ad=word('ADANA','impact.ttf',(236,120,20)); tu=word('TURBO','impact.ttf',(82,34,156))
    def p(G):
        y,z,t=G['y'],G['z'],G['t']; L=G['l'][...,None]; C=P0*L**1.2; b=~G['arm']; ay=np.abs(y); 
        yk=.315+ay*.28; C=mix(C,b*ge(z-yk),np.array(WH)); C=mix(C,b*ln(z-yk,.006),BK_); C=mix(C,b*ln(z-yk+.016,.004),CYA)
        sd=ay-(.105+.055*np.clip((z+.02)/.30,0,1)); C=mix(C,b*ge(sd)*ge(yk-.016-z),(28,24,36)); C=mix(C,b*ln(sd,.0035)*ge(yk-.016-z),CYA); C=np.where(b[...,None]&(z>yk)[...,None],C*np.clip(L,.8,1.1),C)
        a=G['arm']; C=mix(C,a*ge(.55-np.abs(G['ph']),.03),(28,24,36)); C=mix(C,a*ln(np.abs(G['ph'])-.55,.075,.03),CYA); C=mix(C,a*ge((.26-t)*UL),np.array(WH)); C=mix(C,a*ln((t-.26)*UL,.005),BK_); C=mix(C,a*ge((t-1.76)*FL),BK_); C=mix(C,a*ln((t-1.76)*FL,.004),WH); q=a*np.exp(-((t-1.02)/.22)**2)*(np.sin(t*95)>0); C=C*(1-.22*q)[...,None]
        f=b&G['fr']; C=mix(C,f*ln(y,.0065),BK_); C=mix(C,f*ln(y,.0022)*(np.sin(z*1400)>-.2),(190,190,200)); C=mix(C,b*ge(-(z+.030)),P0*.95)
        C=decal(C,G,su,0,.265,.23,1); C=decal(C,G,ad,.092,.385,.062,1); C=decal(C,G,tu,-.092,.385,.062,1)
        r=np.hypot(y,z-.195); k=b&~G['fr']; C=mix(C,k*ge(.082-r),WH); C=mix(C,k*ln(r-.082,.005),BK_); C=decal(C,G,no,0,.195,.095,-1); return decal(C,G,tp,0,.395,.19,-1)
    co=collar([(.006,-.012),(.0055,.020),(.001,.040),(-.0045,.041),(-.009,.0)]); ci=np.zeros((32,32,3)); ci[:]=(26,22,34); ci[15:20]=CYA; be,an=ring(m,-.079,-.034,.009); bi=np.zeros((40,240,3)); bi[:]=(24,22,28); bi[[3,4,35,36]]=(70,64,84); bi[4:36,106:134]=(176,178,188); bi[9:31,112:128]=(60,58,70); bi[:,104:106]=8; bi[:,134:136]=8; 
    P,at=topparts(m,p,[(co,ci,NW),(be,shrink(bi,200,34),None)],P0); lg_=legs(.62,boot=-.70)
    def q(G):
        L=G['l'][...,None]; an,z=G['an'],G['z']; C=P0*L**1.2; C=mix(C,ge((.62-np.abs(an))*.08),(28,24,36)); C=mix(C,ln((np.abs(an)-.62)*.08,.0045),CYA); d=box2((an-np.pi/2)*.075,z,-.052,.052,-.54,-.36,.02); K_=np.array((30,26,38.))*L*(1+.35*(np.sin(z*300)>.3))[...,None]; e=ge(-d)[...,None]; C=C*(1-e)+K_*e; C=mix(C,ln(d,.0025),CYA); u=.5-((an-1.05)*.08)/.10; bt=ge(-.745-z); B=np.array((24,22,30.))*np.clip(L,.6,1.3); B=mix(B,ln(z+.765,.008),WH); B=mix(B,ln((an-np.pi/2)*.07,.012)*(np.sin(z*330)>-.1),(150,150,165)); return C*(1-bt[...,None])+B*bt[...,None]
    L,al=legparts(lg_,q,P0,shoeim((26,24,32),(232,232,240),(120,60,210),(8,8,12),(200,200,212),(70,205,235))); return dict(top=(P,at,m),legs=(L,al,lg_),arms='glove')
def shrink(a,w,h): return np.asarray(Image.fromarray(np.asarray(a).clip(0,255).astype('u1')).resize((w,h),Image.LANCZOS),float)
# ================================================================================================ 4 evening suit
def o4():
    m=lip(top(1.90,-.185,(.024,.017,.015,.013,.014),((0,.2,.6,1,1.5,1.90),(.019,.020,.018,.018,.017,.015)),hang=.988,wave=.35,bump=.0014),.10,0,lambda P:np.abs(P[:,1])>.30); D0=np.array((34,31,44.)); vw=lambda z:np.interp(z,[.150,.30,.44,.50],[.001,.040,.066,.075])
    def p(G):
        y,z,t=G['y'],G['z'],G['t']; L=(1+(G['l']-1)*.75)[...,None]; C=D0*L; b=~G['arm']; f=b&G['fr']; ay=np.abs(y); r=np.random.default_rng(9); C=C*(1+.05*(np.sin(y*2*np.pi/.018)>.96))[...,None]
        v=ay-vw(z); S=np.array((232,230,238.))*np.clip(1+(G['l']-1)*.5,.8,1.06)[...,None]; S=mix(S,ln(v+.004,.010,.012)*.35,(120,116,136)); e=(f*ge(-v)*ge(z-.150))[...,None]; C=C*(1-e)+S*e
        ed=y-.006-.055*np.clip((-.02-z)/.165,0,1)**2; C=np.where((f&(z<.152))[...,None],stitch(C,ed),C); 
        for zz in(.128,.040): d=np.hypot(y+.014,z-zz); C=mix(C,f*ge(.0085-d),(12,10,16)); C=mix(C,f*ln(d-.0062,.0012)*.8,(120,112,140))
        pk=box2(ay,z,.070,.150,-.058,-.030,.004); C=np.where(f[...,None],stitch(mix(C,ge(-pk)*.10,(120,116,140)),pk),C); bp=box2(y,z,.068,.128,.268,.285,.003); C=np.where(f[...,None],stitch(C,bp),C); sq=np.maximum(-(z-.283),z-.283-.026*(1-np.abs((y-.098)/.024)%1)); C=mix(C,f*(np.abs(y-.098)<.024)*ge(-sq),(150,60,214)); k=b&~G['fr']; C=np.where((k&(z<-.03))[...,None],stitch(C,y),C); C=np.where(k[...,None],mix(C,ln(y,.001)*.4,(8,6,10)),C)
        a=G['arm']; 
        for q in range(3): d=np.hypot((t-1.80+.045*q)*FL,(G['ph']+2.0)*.036); C=mix(C,a*ge(.0055-d),(110,102,128))
        return C
    hm=hmap(m); lw=lambda z:np.interp(z,[.150,.24,.335,.3385,.352,.40,.47],[.004,.036,.063,.063,.055,.050,.034]); T=[]
    li=np.zeros((60,24,3)); li[:]=D0*1.42+np.array((8,3,14)); li[:,[0,23]]=D0*.6; li[24:25,:]=D0*.95
    for s in(1,-1): T.append((strip(hm,lambda z:s*(vw(z)-.004),lambda z:s*(vw(z)+lw(z)-.020*np.exp(-((z-.343)/.0022)**2)),.470,.150,24,.0065,more=(.3385,.343,.3475,.352)),li,None))
    ti=np.zeros((90,30,3)); yy,xx=np.mgrid[:90,:30]; ti[:]=(112,44,178); ti[((yy+xx)%18)<4]=(206,150,240); ti[:12]=(96,36,156); ti[12:14]=(48,16,84); ti*=(1.08-.35*np.abs(xx/29-.5)*2)[...,None]; tw=lambda z:np.interp(z,[.165,.22,.444,.448,.485],[.018,.0225,.0115,.0135,.0225]); T.append((strip(hm,lambda z:-tw(z),lambda z:tw(z),.487,.160,20,.0060,more=(.444,.448)),ti,None))
    for s in(1,-1): T.append((strip(hm,lambda z:s*(.014+.22*(.493-z)),lambda z:s*(.066-.62*(.493-z)),.493,.432,7,.0095),flatim((236,234,242),12,12,5,.01),None))
    sc=collar([(.0085,-.006),(.001,.022),(-.0055,.024),(-.0085,.018),(-.006,-.012)]); T.append((sc,flatim((236,234,242),12,12,1,.01),NW)); jc=collar(lambda a,b:[(.006,-.012),(.003,.004+.013*b),(.007,.009+.012*b),(.014,.004+.010*b),(.026,-.016-.006*b),(.024,-.022-.006*b)][::-1],lambda a:(a>.95)&(a<2*np.pi-.95)); T.append((orient(jc,jc['N']),flatim(D0*1.25,12,12,2),NW)); T.append((cuff(1.86,1.965,.0065,E.M['arms']),flatim((236,234,242),12,12,3,.01),lambda V:near(V,E.M['arms'][0],E.M['arms'][4])))
    P,at=topparts(m,p,T,D0); lg_=legs(.22)
    def q(G):
        L=(1+(G['l']-1)*.7)[...,None]; an,z=G['an'],G['z']; C=D0*.98*L; C=mix(C,ln((an-np.pi/2)*.08,.0016,.002)*.35,(120,112,140)); C=mix(C,ln((an-np.pi/2)*.08-.004,.0022,.003)*.4,(8,6,10)); return stitch(C,np.where((z>-.235)&(z<-.06),(an-1.05)*.085-(z+.06)*.35,9))
    so=shoeim((44,26,24),(22,14,14),None,(16,8,8),(70,44,40),None,True); a=np.asarray(so,float); yy=np.linspace(-1,1,a.shape[0])[:,None]; a=a*(1+.0*yy[...,None]); L,al=legparts(lg_,q,D0,Image.fromarray(a.clip(0,255).astype('u1'))); return dict(top=(P,at,m),legs=(L,al,lg_),arms='hands')
# ================================================================================================ 5 the masked legend
def flame(u,h,k=7,seed=0): 
    """height of a row of flames at u (0..1)"""
    s=(u*k)%1; j=np.floor(u*k); r=np.random.default_rng(seed).uniform(.62,1,64)[(j.astype(int))%64]; return h*r*(.22+.78*np.where(s<.62,(s/.62)**1.6,((1-s)/.38)**1.2))
def o5():
    m=top(.46,-.096,(.006,.006,.006,.006,.006),((0,.46),(.006,.007)),hang=.97,wave=0.); P0=np.array((70,28,138.)); dog=Image.open(H+'/dog.png'); tp=word('topal','gta',(255,226,130),INK,10,(214,140,40)); ef=word('EFSANE','impact.ttf',(240,240,246),INK,8)
    dm=dog.getchannel('A'); bg=Image.new('RGBA',(dog.width+80,dog.height+80)); e=Image.new('L',bg.size); e.paste(dm,(40,40)); bg.paste(Image.new('RGBA',bg.size,(255,206,96,255)),(0,0),e.filter(ImageFilter.MaxFilter(31))); bg.paste(Image.new('RGBA',bg.size,INK+(255,)),(0,0),e.filter(ImageFilter.MaxFilter(17))); bg.alpha_composite(dog.convert('RGBA'),(40,40))
    def p(G):
        y,z,t=G['y'],G['z'],G['t']; l=G['l']; th=np.arctan2(y,G['x']-.012); C=P0*(1+(l-1)*.6)[...,None]*(1+.10*np.clip(G['n'][...,2],-1,1))[...,None]; b=~G['arm']; u=(th+np.pi)/(2*np.pi); f1=flame(u,.20,11,1)-.05; d=z-f1; k=np.clip((z+.05)/.20,0,1)[...,None]; FL_=np.array((255,214,96.))*k+np.array((196,112,28.))*(1-k); C=mix(C,b*ge(-d+.008),INK); e=(b*ge(-d))[...,None]; C=C*(1-e)+FL_*e
        C=mix(C,b*ge(np.abs(y)-.150-.03*(z<.30)*0)*ge(z-.30)*0,INK); a=G['arm']; C=mix(C,a*ge((t-.33)*UL),INK); C=mix(C,a*ge((t-.355)*UL),GOLD*1.1); C=mix(C,a*ln((t-.20)*UL,.004),GOLD)
        s=np.abs(y)-.128; C=mix(C,b*ln(s-(z-.33)*.35,.0055)*ge(z-.18),GOLD); C=mix(C,b*ln(s-(z-.33)*.35-.0075,.0022)*ge(z-.18),INK)
        C=decal(C,G,bg,0,.255,.215,1); C=decal(C,G,tp,0,.325,.27,-1); return decal(C,G,ef,0,.215,.15,-1)
    col=collar([(.007,-.010),(.0075,.002),(.003,.009),(-.004,.008),(-.0075,-.006)]); be,ang=ring(m,-.105,-.030,.008); bi=np.zeros((60,600,3)); bi[:]=(26,18,30); bi[[3,4,55,56]]=GOLD*.8; 
    for k in range(24): x=int((k+.5)*25); yy,xx=np.mgrid[:60,:600]; bi[np.hypot(yy-30,xx-x)<5]=GOLD
    hm=ringmap(be); pl,pm=plate(be)
    P,at=topparts(m,p,[(col,flatim(GOLD,10,10,1),NW),(be,shrink(bi,200,22),None),(pl,pm,None)],P0); lg_=legs(.96,boot=-.665)
    def q(G):
        L=(1+(G['l']-1)*.5)[...,None]; an,z=G['an'],G['z']; C=np.array((32,24,44.))*L; f1=-.50+flame(an/(2*np.pi)+.5,.36,7,3)*(1-.35*np.clip(np.abs(an)/3.14,0,1)); d=z-f1; k=np.clip((z+.62)/.35,0,1)[...,None]; FL_=(np.array((255,214,96.))*k+np.array((176,60,220.))*(1-k))*np.clip(L,.8,1.1); C=mix(C,ge(-d+.010),P0*1.2); e=ge(-d)[...,None]; C=C*(1-e)+FL_*e; kp=box2((an-np.pi/2)*.07,z,-.050,.050,-.53,-.385,.022); e=ge(-kp)[...,None]; C=C*(1-e)+np.array((226,226,234.))*L*e; C=mix(C,ln(kp,.004),INK)
        bt=ge(-.685-z)[...,None]; B=np.array((230,230,238.))*np.clip(L,.8,1.05); fr=(an-np.pi/2)*.065; B=mix(B,ge(.016-np.abs(fr)),(30,24,40)); B=mix(B,ln(np.abs(((z*36)%1)-.5)*.028-np.abs(fr)*.25,.0022)*ge(.017-np.abs(fr)),GOLD*1.1); B=mix(B,ge(z+.715),GOLD); B=mix(B,ln(z+.715,.003),INK); fb=-.93+flame(an/(2*np.pi)+.5,.13,6,5); B=mix(B,ge(fb-z)*ge(.024-np.abs(fr))*0+ge(fb-z)*ge(np.abs(fr)-.018),GOLD); return C*(1-bt)+B*bt
    L,al=legparts(lg_,q,(30,24,40),shoeim((230,230,238),(24,20,30),(214,160,52),(40,34,50),(214,160,52),(214,160,52))); return dict(top=(P,at,m),legs=(L,al,lg_),arms='tape',mask=1)
def ringmap(b): return None
def plate(be):
    """the champion's plate on the front of the belt"""
    V=be['V']; q=np.abs(V[:,1])<.16; q&=V[:,0]>0; n=26; k=11; ys=np.linspace(-.118,.118,n); zs=np.linspace(-.132,.004,k); zc=(zs[0]+zs[-1])/2; fx=np.array([V[q][np.argsort(np.abs(V[q][:,1]-y))[:6],0].max() for y in ys]); fx=np.convolve(np.pad(fx,2,'edge'),np.ones(5)/5,'valid'); L=[]
    for z in zs:
        f=1-.42*np.abs((z-zc)/(zs[-1]-zc))**3.; edge=np.abs(ys/ys[-1]); L.append(np.column_stack([np.interp(ys*f,ys,fx)+.011-.006*edge**6-.006*np.abs((z-zc)/(zs[-1]-zc))**8,ys*f,np.full(n,z)]))
    m=ringmesh(np.array(L),False); m['uv'][:,1]=1-m['uv'][:,1]; m=orient(m,np.tile([1.,0,0],(len(m['V']),1)))
    W_,H_=400,232; im=Image.new('RGB',(W_,H_),(150,96,24)); a=np.asarray(im,float).copy(); yy,xx=np.mgrid[:H_,:W_]; g=.5+.5*np.sin(xx/38+yy/60); a=np.array((206,150,46.))*(1-g[...,None])+np.array((255,226,130.))*g[...,None]; im=Image.fromarray(a.astype('u1')); d=ImageDraw.Draw(im); d.rounded_rectangle([5,5,W_-6,H_-6],34,outline=(92,56,14),width=6); d.rounded_rectangle([20,20,W_-21,H_-21],26,outline=(120,76,20),width=3); d.ellipse([W_/2-84,28,W_/2+84,H_-28],fill=(60,24,120),outline=(92,56,14),width=6)
    dg=Image.open(H+'/dog.png').convert('RGBA'); dg=dg.resize((124,int(124*dg.height/dg.width)),Image.LANCZOS); im=im.convert('RGBA'); im.alpha_composite(dg,(W_//2-62,H_//2-dg.height//2)); im=im.convert('RGB')
    for s in(-1,1):
        t=word('ŞAMPİYON' if s<0 else 'TOPAL','impact.ttf',(60,34,8)); w=92; t=t.resize((w,int(t.height*w/t.width*1.5)),Image.LANCZOS); im.paste(t.convert('RGB'),(int(W_/2+s*138-w/2),H_//2-t.height//2),t.getchannel('A'))
    return m,im.resize((200,72),Image.LANCZOS)
def mflame(x,ay,z,ok):
    cx=np.interp(z,[.575,.61,.65,.70,.745,.80],[.074,.060,.046,.034,.022,-.030]); jag=.013*np.abs(((z*40)%1)-.35); hw=np.interp(z,[.572,.60,.65,.70,.75,.80],[.002,.012,.0170,.0175,.0140,.001]); dl=np.where(x-cx>0,np.abs(x-cx)-hw,np.abs(x-cx)-hw-jag); side=(ay>.030)&(z>.570)&(z<.802)&ok; return side,ge(-dl)*side,ln(dl-.002,.0032)*side
def shell():
    """the closed back of the mask: a smooth cap over the skull with its own picture (256x512)"""
    d=np.load(f'{H}/bl/prep.npz'); V=d['cap_P'].astype(float); F=d['cap_F']; W_=d['cap_W']; k=np.round(V,5); _,iv=np.unique(k,axis=0,return_inverse=True); iv=iv.ravel(); n=iv.max()+1; c=np.bincount(iv); w=np.stack([np.bincount(iv,V[:,i])/c for i in range(3)],1); G=iv[F]; w=tau(w,G,4); N=out_n(w,G); q=np.sort(np.concatenate([G[:,[0,1]],G[:,[1,2]],G[:,[2,0]]]),1); u,ct=np.unique(q,axis=0,return_counts=True); rim=np.zeros(n); rim[u[ct==1].ravel()]=1; w=w+N*(.0045-.0050*rim)[:,None]; V=w[iv]; N=N[iv]
    at=Atlas(256,512,(206,206,216)); a=np.arctan2(V[F][...,1],-(V[F][...,0]-.01)); s=.5+a/(2*np.pi); uvf=np.stack([V[F][...,1]/.24+.5,np.zeros(a.shape)],2); up=N[F].mean(1)[:,2]>.62; back=(~up)&(V[F].mean(1)[:,0]<.02); uvf[...,1]=np.where(up[:,None],(4+(.16-V[F][...,0])/.29*116)/512,(126+(.85-V[F][...,2])/.26*200)/512); uvf[...,0]=(4+uvf[...,0]*248)/256; si=(~up)&~back; uvf[si,:,0]=((4+(V[F][...,0]+.12)/.29*248)/256)[si]; uvf[si,:,1]=((334+(.85-V[F][...,2])/.26*138)/512)[si]
    # sides get their own strip on the right part of the back picture: they are plain, so sharing the colour is enough
    A,M=at.maps(F,uvf,np.column_stack([V,N])); x,y,z=A[...,0],A[...,1],A[...,2]; ay=np.abs(y); r=np.random.default_rng(4); C=np.array((206,206,216.))*(1+.02*ST.noise(r,256,512,20,40))[...,None]; b=(np.arange(512)[:,None]>122)&(np.arange(512)[:,None]<331); sd_=np.arange(512)[:,None]>=331
    la=b&(z<.80); C=mix(C,la*ln(y,.0085),(30,24,40)); C=mix(C,la*ln(np.abs(((z*46)%1)-.5)*.021-ay*.55,.0017)*(ay<.0095),(240,240,246)); C=mix(C,la*ln(ay-.0095,.0016),GOLD); C=mix(C,ln(ay-.040-.25*np.clip(z-.70,0,1)*b,.0016)*.35,(90,88,104))
    _,gm,ge_=mflame(x,ay,z,sd_); C=mix(C,ge_,INK); q=gm[...,None]; C=C*(1-q)+GOLD*1.08*(1+.16*np.sin(z*190+ay*90))[...,None]*q
    t=(~b)&~sd_; C=mix(C,t*ln(ay-.0115,.0025)*(x>.0),INK); C=mix(C,t*ge(.0095-ay)*(x>.0),GOLD*1.08); at.put(M,C); V2,W2,uv,F2,i=split_uv(V,W_,F,uvf); return (V2,N[i],uv,F2,W2),at
def gloves():
    a=np.array(E.A['arms'].convert('RGB'),float); L=a.mean(2); h=np.zeros(L.shape,bool); h[:,584:]=True; lum=L/np.median(L[h]); r=np.random.default_rng(5); c=np.array((30,27,38.))*np.clip(lum,.4,1.35)[...,None]**1.6*(1+r.normal(0,.05,L.shape))[...,None]; h[:,(np.arange(1024)-4)/576*(E.S1-E.S0)+E.S0>E.WR-.045]=True; a[h]=c[h]; return Image.fromarray(np.dstack([a.clip(0,255),np.full(L.shape,255)]).astype('u1'),'RGBA')
def tape():
    a=np.array(E.A['arms'].convert('RGB'),float); x=(np.arange(1024)-4)/576*(E.S1-E.S0)+E.S0; k=((x>E.WR-.075)&(np.arange(1024)<584))[None].repeat(512,0); yy=np.arange(512)[:,None]; s=(1-.10*(np.sin((x[None]*1000+yy*.045)*.62)>.55))[...,None]; w=np.array((236,234,240.))*s; a=np.where(k[...,None],w,a); e=(np.abs(x-(E.WR-.075))<.002)&(np.arange(1024)<584); a[:,e]=GOLD*.8; return Image.fromarray(np.dstack([a.clip(0,255),np.full(k.shape,255)]).astype('u1'),'RGBA')
def mask():
    """wrestling mask like the one in the channel's logo, painted on Topal's own head; eyes, mouth and beard stay free"""
    V,N,U,F,_=E.M['head']; a=np.array(E.A['head'].convert('RGB'),float); uv=E.mp['head'](U); A,M,_=ST.raster(F,uv[F],np.column_stack([V,N,U[:,2]]),512); x,y,z=A[...,0],A[...,1],A[...,2]; ay=np.abs(y); r=np.random.default_rng(3); C=np.array((206,206,216.))*(1+.02*ST.noise(r,512,512,40,40)+.05*A[...,5])[...,None]
    front=x>.02; e1=(ay-.0315)/.0235; e2=(z-.6785-.10*(ay-.031)*1.6)/.0135; eye=(np.hypot(e1,e2*(1+.25*np.sign(-e2)*0))-1)*.0150          # almond opening round the eye
    lo=np.interp(ay,[0,.012,.022,.034,.047,.060,.075],[.6525,.651,.638,.619,.600,.575,.545]); mo=z-lo          # below this line the face is free
    neck=z-np.interp(x,[-.08,-.02,.04,.07],[.535,.530,.540,.545])
    bl=np.maximum(ge(.0055-np.abs(eye-.0030))*front,0)
    # black strokes above the eyes and along the nose
    n1=ln(ay-.0050-.020*np.clip((z-.690)/.05,0,1)**1.5,.0030)*(z>.648)*(z<.735); s1=ln(z-.700-.30*(ay-.012),.0038)*(ay>.012)*(ay<.062); s2=ln(z-.7165-.42*(ay-.016),.0030)*(ay>.016)*(ay<.054)
    bl=np.maximum.reduce([bl,n1*front,s1*front,s2*front])
    # gold flame down the side of the face
    side,gm,ge_=mflame(x,ay,z,np.arange(512)[None]<298)
    top_=ge(.0095-ay)*(z>.735)*front; te=ln(ay-.0115,.0025)*(z>.735)*front; cr=ge(.007-np.abs(z-.757))*(ay<.030)*front; ce=ln(np.abs(z-.757)-.009,.0022)*(ay<.033)*front; bl=np.maximum.reduce([bl,te*(1-cr),ce*(1-top_)])
    G_=GOLD*1.08*(1+.16*np.sin(z*190+ay*90)+.10*np.sin(z*61))[...,None]; C=mix(C,bl,INK); C=mix(C,ge_,INK); q=np.clip(gm+np.maximum(top_,cr),0,1)[...,None]; C=C*(1-q)+G_*q
    free=np.maximum(ge(-eye)*front,ge(-mo)*(x>.045)*(ay<.075)); ed=np.maximum(ln(mo-.0022,.0026)*(x>.043)*(ay<.077),0); C=mix(C,ed,INK); C=mix(C,ln(neck-.003,.003),GOLD); g=Image.fromarray((free*255).astype('u1')); g=g.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.MinFilter(9)).filter(ImageFilter.MinFilter(5)).filter(ImageFilter.MaxFilter(5)); free=np.asarray(g,float)/255; on=M*ge(neck)*(1-free); on=on[...,None]; a=np.where(M[...,None],a*(1-on)+C*on,a); return Image.fromarray(np.dstack([a.clip(0,255),np.full(M.shape,255)]).astype('u1'),'RGBA')
FILES={1:dict(shirt=('neck2_bb','bandanablu'),legs=('neck_bb','bandanaflag'),arms=('neck2_hoodya','cappolice')),2:dict(shirt=('neck2_field','bandanagang'),legs=('neck_field','bandanaleaf'),arms=('cappolice','cappolice')),3:dict(shirt=('neck2_pimp','bandanared'),legs=('neck_pimp','bandanaskull'),arms=('neck2_hoodya','capgrey')),4:dict(shirt=('neck2_shirt','capgreyback'),legs=('neck_shirt','capgreyup'),arms=('neck2_hoodya','cappolice')),5:dict(shirt=('neck_hoodya','capknitblk'),legs=('neck_tracky','capnband'),arms=('cappolice','capnbandgang'),head=('timber','capovergang'),hair=('watch_hoody','capoverred'))}
def fixwind(p):
    V,N,uv,F,Wt=p; F=np.array(F); fn=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]); b=(fn*N[F].sum(1)).sum(1)<0; F[b]=F[b][:,::-1]; g=np.linalg.norm(fn,axis=1)>1e-12; return V,N,uv,F[g],Wt
def write(name,P,uvmap=False):
    P=[fixwind(p) for p in P]; V=np.vstack([p[0] for p in P]); N=np.vstack([p[1] for p in P]); U=np.vstack([p[2] for p in P]); o=0; T=[]; B=[]
    for p in P: T.append(p[3]+o); o+=len(p[0]); w=np.maximum(p[4],0); B.append(('x',w/w.sum(1,keepdims=True)))
    E.join=lambda slot,cs:(V,N,U,np.vstack(T),B); b,nv,nt=E.dff('x','head'); assert np.isfinite(V).all() and np.isfinite(N).all(); open(f'{OUT}/{name}.dff','wb').write(b); return nv,nt,len(b)
def soft(P,PX,PW,sg=.034):
    d=P[:,None]-PX[None]; w=np.exp(-(d[...,0]**2+d[...,1]**2+(d[...,2]*.8)**2)/(2*sg*sg))+1e-12; w/=w.sum(1,keepdims=True); return w@PW
def make(k):
    o=[None,o1,o2,o3,o4,o5][k](); f=FILES[k]; r={}; P,at,m=o['top']; L,al,ml=o['legs']; P=[list(p) for p in P]
    for p in P:          # the lower edge moves exactly like the trousers underneath
        q=np.clip((.02-p[0][:,2])/.07,0,1)*(np.abs(p[0][:,1])<.29); s=q>0
        if s.any(): w=p[4].copy(); w[s]=w[s]*(1-q[s,None])+q[s,None]*soft(p[0][s],ml['V'],ml['W']); p[4]=w
    r['shirt']=write(f['shirt'][0],P); im=at.done(); im.save(f'{OUT}/{k}_ust.png'); open(f'{OUT}/{f["shirt"][1]}.txd','wb').write(E.txd('topal_shirt',im)); r['legs']=write(f['legs'][0],L); im=al.done(); im.save(f'{OUT}/{k}_alt.png'); open(f'{OUT}/{f["legs"][1]}.txd','wb').write(E.txd('topal_legs',im))
    ar=o['arms']
    if ar in('hands','glove'): h=hands(); h[2]=E.mp['arms'](h[2]); r['hands']=write(f['arms'][0],[h])
    if ar in('glove','tape'): open(f'{OUT}/{f["arms"][1]}.txd','wb').write(E.txd('topal_arms',gloves() if ar=='glove' else tape()))
    if o.get('mask'):
        im=mask(); im.save(f'{OUT}/maske.png'); open(f'{OUT}/{f["head"][1]}.txd','wb').write(E.txd('topal_head',im)); g=E.M['glass']; F=np.array(g[3]); q=(g[0],g[1],np.tile([.5,.5],(len(g[0]),1)),F,g[4]); sp,at=shell(); at.swatch(228,480,flatim((22,20,26),14,14,1,.0)); q[2][:]=[(235)/256,487/512]; r['glass']=write(f['hair'][0],[sp,q,(g[0],-g[1],q[2],F[:,::-1],g[4])]); im=at.done(); im.save(f'{OUT}/5_sapka.png'); open(f'{OUT}/{f["hair"][1]}.txd','wb').write(E.txd('topal_hair',im))
    return k,r
def base_hem():
    """the first T-shirt with the same, smooth lower edge (it had a small step at the back)"""
    d=np.load(f'{H}/bl/prep.npz'); S,T=E.M['shirt'],E.M['pants']; P=S[0]; k=np.clip((.02-P[:,2])/.07,0,1)[:,None]; S[4]=d['shirt_W']*(1-k)+k*soft(P,T[0],T[4]); b,nv,nt=E.dff('shirt','head'); open(f'{OUT}/chinos.dff','wb').write(b); return 0,(nv,nt,len(b))
if __name__=='__main__':
    if len(sys.argv)<2: print(base_hem())
    from concurrent.futures import ProcessPoolExecutor
    w=[int(c) for c in sys.argv[1]] if len(sys.argv)>1 else [1,2,3,4,5]
    with ProcessPoolExecutor(5) as ex: [print(x) for x in ex.map(make,w)]
