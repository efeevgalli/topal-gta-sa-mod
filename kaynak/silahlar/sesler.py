# Topal silah sesleri - butun tasarimlar. D[(banka,numara)] = (fonksiyon, hz, tepe)
from snt import *
D={}
def s(b,i,hz=32000,pk=.92):
    def w(f): D[(b,i)]=(f,hz,pk); return f
    return w
SP=lambda *g:list(zip((60,120,250,500,1000,2000,4000,8000,16000),g))
def grains(d,k,n,hz,tau,q=1.5,spread=.5,t0=0,amp=1): # sacilan taneler (moloz, kivilcim)
    r=rng(k); y=np.zeros(N(d)); 
    for i in range(n):
        t=t0+r.exponential(tau); 
        if t<d-.02: c=click((k,i),hz*2**r.normal(0,spread),.018,.0012+.002*r.random(),q); y=put(y,nrm(c),t,amp*r.uniform(.2,1)*np.exp(-t/tau/2))[:N(d)]
    return y
def shot(k,d=.42,crack=.8,chz=4200,ct=.0016,sp=SP(-10,0,1,0,-3,-5,-8,-14,-26),tau=.045,a=.45,th=(190,60,.022,.06),tg=.9,dv=3.2,bg=1.,l=.55,r=((.011,-9,5200),(.023,-13,3600),(.041,-17,2600)),hd=(.045,.075)):
    c=nrm(hp(rng((k,'c')).standard_normal(N(.02))*env(N(.02),.0001,ct),900,2)+click((k,'c2'),chz,.02,ct)*1.5,crack)
    b=nrm(exn(d,k,sp,tau,a,128)*env(N(d),.0006,9)); s0=sweep(d,*th); y=mix((b,.0004,bg),(s0,.0006,tg),(c,0,1))
    y=drive(y,dv); y=refl(y,r)[:N(d)]; return fade(son(yum(nrm(y),1.5),*hd),0,.05)
# mekanik parcalar
def clack(k,hz=2600,f=900,g=.5,d=.07): # surgu/kapak: iki tik + govde
    return mix((nrm(click((k,1),hz*1.5,.02,.0012)),0,1),(nrm(metal(d,f*1.9,.012,(k,2),10)),.0006,g),(nrm(wood(d,f*.55,(k,3),.008)),.0004,g*.9),(nrm(click((k,4),hz,.03,.003)),.011,.55))
def slide(k,d=.12,f0=1800,f1=4200): # metal surtunme
    t=T(N(d)); u=t/d; return nrm(tfn(d,lambda t,f:np.exp(-((np.log2(f)-np.log2(f0+(f1-f0)*np.minimum(t/d,1)))/.55)**2),k,256)*np.sin(np.pi*np.clip(u,0,1))**.6)
def swish(k,d,f0,f1,bw=.7,p=.45,g=1.6): # savurma: tepesi p'de
    n=N(d); t=T(n)/d; e=np.exp(-((t-p)/(.17+.10*(t>p)))**2)
    y=tfn(d,lambda t,f:np.exp(-((np.log2(f)-np.log2(f0+(f1-f0)*np.exp(-((t/d-p)/.2)**2)))/bw)**2),k,512); return fade(nrm(y*e**g),.004,.02)
def thud(k,f0=150,f1=55,tau=.055,d=.22,nz=.5,fc=900): return nrm(mix((sweep(d,f0,f1,.018,tau),0,1),(nrm(lp(rng(k).standard_normal(N(d))*env(N(d),.0004,tau*.45),fc,2)),0,nz)))
def slap(k,fc=1400,tau=.02,d=.16): return nrm(exn(d,k,SP(-20,-8,0,3,4,1,-6,-14,-26),tau,.3,128))
def squish(k,d=.16,fc=900): 
    n=N(d); r=rng(k); m=np.abs(lp(r.standard_normal(n),70,2)); m=(m/m.max())**1.4; t=T(n); return nrm(bp(r.standard_normal(n),fc,.9)*m*np.exp(-t/(d*.30))*np.minimum(1,t/.004)*np.minimum(1,(d-t)/(d*.4)).clip(0))
def bone(k,hz=1700): return nrm(grains(.07,k,9,hz,.012,2.5,.35)+wood(.07,hz*.6,k,.006)*.8)
def zap(k,d=.18,f=110,br=5200): # elektrik
    n=N(d); t=T(n); r=rng(k); g=(np.sin(2*np.pi*f*t+3*np.sin(2*np.pi*31*t))>.55)*1.0; g*=r.random(n)**.3; return nrm(hp(bp(r.standard_normal(n)*g,br,.6)+.5*np.sign(np.sin(2*np.pi*f*t))*g*r.random(n),700)*np.exp(-t/(d*.40))*np.minimum(1,(d-t)/(d*.4)).clip(0))
# ================= ATISLAR (her silah tek) =================
@s(143,0x34)
def topal01(): # sert, tok, altin tabanca; surgu tikirtisi
    y=shot('t01',.40,.95,4600,.0014,SP(-9,1,1,-1,-2,-4,-7,-13,-25),.040,.5,(210,64,.020,.055),.95,3.6)
    return mix((y,0,1),(nrm(modes(.12,[(3180,1,.03),(4770,.5,.022),(6410,.3,.015)],'altin')),.006,.09),(clack('t01s',3000,1300),.066,.20),(clack('t01t',3600,1500),.098,.13))
@s(143,0x4D)
def fisilti(): # bogulmus "pfft" + fisilti kuyrugu
    p=nrm(tfn(.20,lambda t,f:np.exp(-((np.log2(f)-np.log2(700+2600*np.exp(-t/.028)))/.95)**2)*np.exp(-t/.032),'fis',256)); a=nrm(exn(.22,'fis2',SP(-30,-14,-6,0,1,-2,-7,-14,-24),.034,.2))
    return mix((lim(drive(p,1.8),.6),0,.85),(a,.004,.35),(sweep(.12,130,70,.02,.028),0,.55),(clack('fs',2400,1100),.052,.22),(clack('fs2',3000,1350),.081,.15))
@s(143,0x35)
def yedibela(): # agir toplu: patlama + alt gurleme + topun cinlamasi
    y=shot('yb',.62,1,3000,.0022,SP(-3,4,3,0,-3,-6,-9,-15,-27),.070,.5,(165,41,.034,.125),1.15,4.6,1,.6,((.013,-8,4200),(.029,-11,2800),(.052,-14,2000),(.083,-18,1500)),hd=(.09,.12))
    return mix((y,0,1),(nrm(metal(.45,2050,.12,'yb',9)),.010,.10),(clack('yb2',2200,800),.150,.14))
@s(143,0x49)
def pompa(): # genis sacma patlamasi
    y=shot('pm',.55,.9,2600,.0030,SP(-4,3,4,2,-1,-4,-8,-14,-26),.075,.42,(150,48,.03,.10),1.05,4.2,1.1,.6,((.015,-8,4000),(.031,-11,3000),(.058,-15,2000)),hd=(.075,.095))
    return mix((y,0,1),(nrm(grains(.18,'pmg',26,3800,.035)),.012,.12))
@s(143,0x4A)
def uclu(): # uc namlu pes pese, cig
    a=[shot(('uc',i),.42,1,3200+500*i,.0024,SP(-5,3,4,3,0,-3,-7,-13,-24),.055,.4,(170-12*i,50,.026,.08),1,4.8,hd=(.04,.075)) for i in range(3)]
    return drive(mix((a[0],0,.85),(a[1],.017,.9),(a[2],.036,1)),1.8)
@s(143,0x1E)
def davul(): # gercek davul: "dum" zar kipleri + "tek"
    r=[(92,1,.16),(92*1.59,.55,.10),(92*2.14,.42,.075),(92*2.30,.33,.07),(92*2.65,.26,.055),(92*3.5,.16,.04)]; z=nrm(modes(.55,r,'dv')*1.0+.9*sweep(.55,150,88,.03,.12))
    tk=nrm(wood(.10,1150,'dv',.010)+click('dvt',2900,.10,.004)*.8); y=shot('dv',.50,.8,3000,.002,SP(-8,1,3,2,-1,-4,-8,-14,-26),.050,.45,(140,60,.03,.07),.6,3.4,hd=(.05,.07))
    return drive(mix((y,0,.85),(z,.001,.85),(tk,.003,.45)),2.0)
@s(143,0x1D)
def ari(): # ari: kisa atis + 230 hz vizilti
    y=shot('ari',.26,.9,5200,.0011,SP(-14,-3,0,1,0,-2,-5,-10,-21),.026,.4,(240,95,.012,.030),.7,3.4,1,.6,hd=(.03,.045))
    n=N(.16); t=T(n); f=232+26*np.sin(2*np.pi*38*t)-160*t; v=lp(hp(saw(.16,f),350),4200)*env(n,.003,.040); return mix((y,0,1),(nrm(v),.004,.30),(clack('ar',4200,1900,.4,.04),.030,.12))
@s(143,0x11)
def cekirge(): # cekirge: kuru tik + 4.3 khz cirlama
    y=shot('cek',.24,1,6000,.0009,SP(-18,-6,-1,2,1,0,-3,-8,-18),.021,.35,(270,120,.010,.022),.55,3.8,1,.6,hd=(.025,.04))
    n=N(.15); t=T(n); c=np.sin(2*np.pi*4350*t)*np.maximum(0,np.sin(2*np.pi*92*t))**2*env(n,.002,.045); return mix((y,0,1),(c,.006,.16),(clack('ck',5200,2300,.4,.04),.028,.15))
@s(143,0x12)
def poyraz(): # yumusak, tok, ruzgarli
    y=shot('poy',.30,.75,3900,.0014,SP(-10,0,2,1,-1,-4,-8,-14,-24),.032,.45,(200,72,.016,.042),.95,3.0,1,.6,hd=(.035,.055))
    return mix((y,0,1),(swish('poy',.24,900,3000,.8,.25),.008,.16),(clack('py',3300,1200,.4,.05),.036,.12))
@s(143,0x41)
def iznik(): # agir kalasnikof + cini cinlamasi
    y=shot('izn',.46,1,3300,.0021,SP(-6,2,4,3,1,-2,-6,-12,-23),.052,.42,(185,55,.022,.072),1.0,4.6,1,.62,hd=(.055,.085))
    c=nrm(modes(.30,[(1960,1,.06),(3120,.8,.05),(4490,.6,.04),(5870,.45,.03),(7650,.3,.022)],'cini')); return mix((y,0,1),(c,.005,.13),(clack('iz',2100,900,.6,.08),.048,.24),(clack('iz2',2700,1100),.078,.14))
@s(143,0x19)
def tr1(): # modern, sikı: sentetik alt + net catlak
    y=shot('tr1',.40,1,5400,.0013,SP(-8,1,2,1,1,0,-3,-9,-20),.038,.42,(230,58,.016,.060),1.1,4.4,1,.62)
    n=N(.09); t=T(n); z=np.sin(2*np.pi*np.cumsum(1500*np.exp(-t/.016)+180)/SR)*env(n,.0005,.018); return mix((y,0,1),(z,.0008,.28),(clack('tr',4000,1700,.4,.05),.040,.15))
@s(143,0x1A)
def osmanli(): # tufek: dolgun "pat" + agac govde
    y=shot('osm',.60,1,2800,.0026,SP(-4,3,4,2,0,-3,-6,-12,-23),.068,.42,(170,46,.030,.105),1.1,4.4,1,.6,((.016,-8,4200),(.036,-10,3000),(.067,-13,2200),(.105,-17,1600)),hd=(.075,.11))
    return mix((y,0,1),(nrm(wood(.14,520,'osm',.024)),.004,.22))
@s(143,0x1B)
def simsek(): # yildirim: yirtilma + elektrik + gok gurlemesi
    n=N(.075); r=rng('sm'); u=np.sort(r.uniform(0,.06,34)); cr=np.zeros(N(.09))
    for i,x in enumerate(u): cr=put(cr,nrm(click(('sm',i),r.uniform(2500,9000),.02,r.uniform(.0006,.002),.8)),x,r.uniform(.25,1)*(1-.5*x/.06))[:N(.09)]
    y=shot('sim',.72,1,4800,.0020,SP(-2,4,3,1,0,-1,-3,-7,-16),.075,.45,(150,36,.040,.150),1.15,5.0,1,.62,((.018,-7,5000),(.040,-9,3500),(.075,-12,2500),(.120,-15,1800)),hd=(.09,.14))
    return mix((y,.004,1),(nrm(cr),0,.55),(zap('sim',.26,140,6200),.030,.16))
# --- genis (sol/sag) govdeler
def genis(k,sp,tau,d,dv=2.6,th=(170,60,.02,.05)): return lambda:fade(son(drive(mix((nrm(exn(d,k,sp,tau,.42,128)),.0008,1),(sweep(d,*th),.001,.5)),dv),tau*1.1,tau*1.7),0,.04)
for i,(k,sp,tau,d,hz,th) in enumerate((('g0',SP(-12,-2,1,2,0,-3,-7,-13,-25),.026,.20,26000,(220,90,.012,.03)),('g1',SP(-7,1,3,3,0,-3,-6,-12,-23),.045,.30,26000,(180,60,.02,.055)),('g2',SP(-9,1,2,1,-1,-4,-8,-14,-26),.040,.28,26000,(200,66,.018,.05)),('g3',SP(-3,4,4,2,-1,-5,-9,-15,-27),.080,.45,24000,(140,44,.03,.10)))):
    a,b=((0,1),(3,4),(6,7),(0x15,0x16))[i]; D[(143,a)]=(genis((k,'L'),sp,tau,d,2.6,th),hz,.78); D[(143,b)]=(genis((k,'R'),sp,tau,d,2.6,th),hz,.78)
# --- uzak yankilar
@s(143,2,22050,.62)
def y_smg(): return tail(.70,'e0',SP(-12,-2,2,1,-3,-8,-15,-26,-44),.13,.5,.012,((.085,.55,.05),(.19,.35,.06),(.31,.2,.07)))
@s(143,5,22050,.60)
def y_tufek(): return tail(1.7,'e1',SP(-6,1,3,1,-3,-8,-15,-27,-46),.30,.45,.015,((.11,.6,.07),(.24,.45,.09),(.43,.33,.11),(.71,.2,.14)))
@s(143,8,22050,.60)
def y_tabanca(): return tail(1.15,'e2',SP(-9,0,3,1,-3,-8,-15,-27,-46),.20,.45,.014,((.10,.6,.06),(.22,.4,.08),(.39,.24,.1)))
@s(143,0x17,22050,.60)
def y_agir(): return tail(2.4,'e3',SP(0,4,3,0,-5,-11,-19,-31,-50),.46,.45,.018,((.13,.6,.09),(.29,.5,.12),(.52,.4,.15),(.88,.28,.18),(1.35,.16,.2)))
# --- mekanik katmanlar
D[(143,0x4E)]=(lambda:mix((clack('m1',3000,1250),.045,.8),(clack('m1b',3700,1500),.085,.7),(nrm(modes(.10,[(5200,1,.02),(7300,.6,.015)],'kv')),.13,.12)),32000,.8)
D[(143,0x4F)]=(lambda:mix((clack('m2',4100,1700,.5,.04),.022,1),(clack('m2b',4800,2000,.4,.04),.048,.6)),32000,.7)
D[(143,0x50)]=(lambda:mix((clack('m3',2300,900,.7),.034,1),(slide('m3',.04,2200,3600),.044,.25),(clack('m3b',2900,1100,.6),.074,.8)),32000,.8)
D[(143,0x4C)]=(lambda:mix((clack('m4',3800,1600,.6,.05),.040,1),(clack('m4b',4400,1900,.5,.05),.072,.8)),32000,.8)
D[(143,0x21)]=(lambda:mix((clack('m5',2000,700,.8,.10),.045,1),(slide('m5',.07,1500,2600),.060,.3),(clack('m5b',2500,820,.7,.10),.120,.8)),32000,.9)
@s(143,0x18,32000,.7)
def serbest(): return mix((nrm(exn(.14,'sb',SP(-20,-8,0,2,1,-2,-7,-13,-22),.022,.3)),0,1))
# --- isabet onayi (dongu bayragini eklenti kaldirir)
@s(143,0x13,32000,.8)
def isabet(): return mix((nrm(click('is',4200,.02,.0012)),0,.7),(modes(.05,[(1900,1,.009),(2850,.6,.007),(5700,.25,.004)],'is'),0,.55),(sweep(.05,420,240,.008,.010),0,.35))
@s(143,0x14,32000,.8)
def bitirdi(): # muzikli "cin": iki nota + pat
    f=1174.7; y=modes(.62,[(f,1,.16),(f*2.0,.35,.10),(f*2.76,.22,.06),(f*5.4,.08,.03)],'bt'); z=modes(.62,[(f*1.5,1,.20),(f*3.0,.3,.12),(f*4.14,.18,.07)],'bt2'); return mix((nrm(y),0,.7),(nrm(z),.062,.8),(thud('bt',180,70,.03,.1),0,.5),(nrm(click('bt',5200,.02,.0015)),0,.35))
# ================= MINIGUN / ATES / GAZ =================
MR=.72; MS=22 # dongu suresi, atis sayisi
def mdongu(k,tek,off,hz): # atislari dongu boyunca diz, sarmala
    def f():
        n=N(MR); y=np.zeros(n); r=rng(k)
        for i in range(MS):
            x=tek(i%5)*r.uniform(.82,1); j=(np.arange(len(x))+N(i*MR/MS+r.uniform(0,.0015)))%n; np.add.at(y,j,x)
        y=lim(np.concatenate([y,y,y]),.0+.55*np.abs(y).max(),.03)[n:2*n]; o=int(off/hz*SR+.5); return np.concatenate([y[-o:],y]) if o else y
    return f
mt=lambda q:(lambda i:shot((q,i),.10,1,4300,.0013,SP(-8,1,3,3,1,-2,-6,-11,-21),.022,.4,(210,85,.010,.026),.9,3.8,1,.6,()))
mg=lambda q:(lambda i:genis((q,i),SP(-8,1,3,2,-1,-4,-8,-14,-26),.028,.11,2.6,(170,75,.012,.03))())
D[(143,0x0F)]=(mdongu('mA',mt('mA'),0,32000),32000,.85)
D[(143,0x10)]=(mdongu('mB',lambda i:sweep(.09,150,58,.012,.030)+.3*nrm(lp(rng(('mB',i)).standard_normal(N(.09))*env(N(.09),.001,.02),500)),389,16000),16000,.85)
D[(143,0x0B)]=(mdongu('mC',mg('mC'),699,24000),24000,.78); D[(143,0x0C)]=(mdongu('mD',mg('mD'),699,24000),24000,.78)
D[(143,0x0D)]=(mdongu('mE',lambda i:nrm(exn(.30,('mE',i),SP(-6,1,3,1,-4,-10,-18,-30,-46),.10,.4,512)*np.minimum(1,T(N(.30))/.02)),699,22050),22050,.72)
def motor(d,f,k): # disli + ruzgar
    n=N(d); ph=np.cumsum(np.broadcast_to(f,n))/SR*2*np.pi; y=sum(g*np.sin(h*ph+h) for h,g in ((1,.7),(2,.5),(3,.35),(6,.5),(12,.30),(18,.22),(24,.12),(31,.10))); return y
@s(143,0x0E,28000,.72)
def mdon(): d=.6; y=motor(d,95.0,'md'); w=loop(nrm(tfn(d+.1,lambda t,f:np.exp(-((np.log2(f)-11.2)/1.1)**2),'md',512)),.1); return y/3+w*.35
@s(143,0x3F,24000,.80)
def mdur(): d=1.5; t=T(N(d)); f=95*np.exp(-t/.55)+4; y=motor(d,f,'md')*np.exp(-t/.6); c=np.zeros(N(d)); 
@s(143,0x3F,24000,.80)
def mdur():
    d=1.5; t=T(N(d)); y=motor(d,95*np.exp(-t/.55)+3,'md')*np.exp(-t/.55)/3; w=nrm(tfn(d,lambda t,f:np.exp(-((np.log2(f)-9-2.2*np.exp(-t/.5))/1.0)**2)*np.exp(-t/.5),'mr',512)); L=[(y,0,1),(w,0,.35)]
    x=.55
    for i in range(7): L.append((clack(('mk',i),2600,1000,.6,.05),x,.22*.86**i)); x+=.075*1.25**i
    return fade(mix(*L)[:N(d)],0,.05)
@s(143,0x53,28000,.9)
def mangal(): # alev puskurmesi + cizirti
    d=.34; y=nrm(tfn(d,lambda t,f:db(np.interp(np.log2(f),np.log2([40,120,300,900,2500,7000,16000]),[-12,0,2,-2,-9,-15,-26]))*(1-np.exp(-t/.02))*np.exp(-np.maximum(0,t-.12)/.07),'mg',512)); n=N(d); m=1+.5*lp(rng('mgm').standard_normal(n),38,2)/.03; return fade(mix((drive(y*np.clip(m,.2,2),2),0,1),(grains(d,'mgc',34,5200,.12,1.2,.6),0,.28)),0,.04)
@s(143,0x0A,24000,.75)
def koz(): # mangal kozu: hafif ates + citirti (dongu)
    d=1.5; x=.12; y=nrm(tfn(d+x,lambda t,f:db(np.interp(np.log2(f),np.log2([40,120,300,900,2500,7000,16000]),[-6,0,-1,-8,-16,-20,-28])),'kz',1024)); n=len(y); y*=1+.45*np.clip(lp(rng('kzm').standard_normal(n),9,2)*28,-1,1); r=rng('kzc'); g=np.zeros(n)
    for i in range(38): g=put(g,nrm(click(('kz',i),r.uniform(1800,7000),.02,r.uniform(.0006,.003))),r.uniform(0,d+x-.03),r.uniform(.1,.6))[:n]
    return loop(y*.55+g*.5,x)
@s(143,0x09,28000,.82)
def ayran(): # kopuklu puskurme: hisirti + fokurdama. dongu noktasi 2827
    d=1.0; x=.1; n=N(d+x); r=rng('ay'); h=nrm(tfn(d+x,lambda t,f:db(np.interp(np.log2(f),np.log2([100,400,1200,3500,8000,16000]),[-14,-4,0,1,-4,-14])),'ay',512)); g=np.zeros(n)
    for i in range(90): f=r.uniform(350,1500); m=N(.035); t=T(m); g=put(g,np.sin(2*np.pi*(f*t+f*9*t*t))*env(m,.002,.009),r.uniform(0,d+x-.04),r.uniform(.2,.9))[:n]
    y=loop(h*(.75+.25*np.clip(lp(r.standard_normal(n),24,2)*25,-1,1))+nrm(g)*.38,x); o=int(2827/28000*SR+.5); a=y[-o:]*np.minimum(1,np.arange(o)/N(.03)); return np.concatenate([a,y])
@s(143,0x1C,32000,.8)
def sprey(): # hisirti + bilya tikirtisi yok; sadece hava (dongu)
    d=.9; x=.1; n=N(d+x); y=nrm(tfn(d+x,lambda t,f:np.exp(-((np.log2(f)-12.55)/.85)**2)+.18*np.exp(-((np.log2(f)-10.6)/.5)**2),'sp',256)); return loop(y*(.85+.15*np.clip(lp(rng('spm').standard_normal(n),17,2)*25,-1,1)),x)
@s(143,0x44,28000,.95)
def firlat(): # roket cikisi: gum + yirtan islik
    d=.85; t=T(N(d)); y=nrm(tfn(d,lambda t,f:np.exp(-((np.log2(f)-np.log2(420+2600*np.exp(-t/.10)))/1.25)**2)*(np.exp(-t/.23)),'fr',512)); w=np.sin(2*np.pi*np.cumsum(620+1500*np.exp(-t/.16))/SR)*env(N(d),.02,.16); return fade(lim(drive(mix((y,0,1),(sweep(d,120,38,.05,.17),0,.9),(w,.01,.12)),3.2),.6),0,.06)
@s(143,0x31,22050,.85)
def dugme(): # jetonlu makine: buton + iki kare dalga
    q=lambda f,d:np.sign(np.sin(2*np.pi*f*T(N(d))))*env(N(d),.001,d*.6); return fade(lp(mix((clack('dg',2600,1100),0,.8),(q(987.8,.06),.045,.28),(q(1318.5,.20),.105,.28)),7000),0,.03)
@s(143,0x2D,28000,.85)
def makine(): # anlik fotograf: deklansor + ayna + kagit motoru
    d=.95; m=motor(.52,np.linspace(150,190,N(.52)),'mk')/3; m*=np.minimum(1,T(N(.52))/.03)*np.minimum(1,(.52-T(N(.52)))/.05); return mix((clack('mk',3600,1700,.5,.05),0,1),(clack('mk2',2600,1100,.6,.06),.055,.8),(m,.20,.42),(slide('mkk',.5,2600,5200),.21,.22),(clack('mk3',3000,1300),.74,.5))
@s(143,0x40,24000,.8)
def gozluk(): # acilis: yukselen sinus + cin
    d=1.15; t=T(N(d)); f=320*2**(2.3*np.minimum(t/.42,1)); y=np.sin(2*np.pi*np.cumsum(f)/SR)*np.minimum(1,t/.02)*np.exp(-np.maximum(0,t-.38)/.10); z=modes(.7,[(1568,1,.22),(3136,.4,.14),(2352,.35,.18)],'gz'); return fade(mix((clack('gz',2800,1300),0,.7),(y,.03,.32),(slide('gz',.40,900,6500),.03,.16),(z,.43,.30),(nrm(lp(tfn(.6,lambda t,f:np.exp(-((np.log2(f)-8)/.6)**2)*np.exp(-t/.25),'gzh',1024),400)),.05,.35)),0,.08)
# ================= SARJOR / KURMA =================
def srj(*L): return lambda:mix(*L)
D[(143,0x37)]=(lambda:mix((clack('r1',2700,1000,.7),0,1),(slide('r1',.07,1500,3000),.012,.35)),30000,.8)
D[(143,0x42)]=(lambda:mix((slide('r2',.06,2500,4600),0,.4),(clack('r2',3300,1200,.7),.055,1),(nrm(modes(.12,[(3180,1,.03),(4770,.5,.02)],'altin')),.058,.12)),30000,.85)
D[(143,0x33)]=(lambda:mix(*[(clack(('tp',i),3400,1700,.6,.05),.028*i,.55+.06*(i%2)) for i in range(7)],(nrm(metal(.25,2050,.07,'yb',8)),.21,.30),(clack('tpk',2100,800,.8,.09),.235,1)),30000,.9)   # topun donusu
D[(143,0x47)]=(lambda:mix((clack('p1',1900,620,.9,.09),0,1),(slide('p1',.09,900,2300),.010,.55)),28000,.92)   # pompa geri
D[(143,0x48)]=(lambda:mix((slide('p2',.08,2300,1100),0,.55),(clack('p2',2300,700,.9,.10),.075,1),(nrm(wood(.08,380,'p2',.014)),.076,.35)),28000,.92)  # ileri
D[(143,0x45)]=(lambda:mix((clack('u1',2300,900,.8),0,.9),(nrm(metal(.2,1500,.05,'u1',8)),.004,.25),*[(nrm(modes(.12,[(2500+260*i,1,.03),(4100+300*i,.6,.02)],('kv',i))),.10+.055*i,.35) for i in range(3)]),28000,.85)  # kirma + uc kovan
D[(143,0x46)]=(lambda:mix(*[(clack(('u2',i),2600,760,.7,.05),.05*i,.5) for i in range(3)],(clack('u2k',1900,640,1,.10),.185,1)),28000,.9)
D[(143,0x54)]=(lambda:mix((clack('s1',3000,1300,.6,.06),0,1),(slide('s1',.05,2000,3400),.01,.3)),30000,.8)
D[(143,0x55)]=(lambda:mix((slide('s2',.05,3000,4800),0,.35),(clack('s2',3500,1500,.6,.06),.045,1),(clack('s2b',4000,1700,.5,.05),.085,.6)),30000,.85)
D[(143,0x1F)]=(lambda:mix((clack('a1',2200,820,.9,.09),0,1),(slide('a1',.10,1300,2600),.02,.35),(clack('a1b',2500,900,.7),.16,.7)),30000,.85)
D[(143,0x20)]=(lambda:mix((slide('a2',.08,1800,3800),0,.45),(clack('a2',2500,950,.9,.09),.072,1),(nrm(metal(.12,2300,.03,'a2',8)),.074,.18)),30000,.9)
# ================= YAKIN DOVUS =================
D[(143,0x57)]=(lambda:swish('v1',.24,380,1500,.9,.42),24000,.8)
D[(143,0x56)]=(lambda:mix((swish('v2',.30,240,1050,.9,.48),0,1),(swish('v2b',.30,700,2600,.6,.48),0,.25)),24000,.85)
D[(143,0x58)]=(lambda:mix((swish('v3',.22,1200,6200,.6,.40),0,1),(nrm(modes(.22,[(4120,1,.05),(6230,.7,.04),(8900,.4,.03)],'cel')),.075,.16)),32000,.8)
D[(143,0x2F)]=(lambda:swish('v4',.20,700,3300,.6,.42),28000,.8)
for i in range(4):
    q=(i*37%7-3)/20
    D[(143,0x24+i)]=((lambda i,q:lambda:drive(mix((thud(('g',i),175*(1+q),52,.050,.22,.6,700),0,1),(slap(('g',i),900,.013),.0008,.42)),2.4))(i,q),26000,.88)      # govde
    D[(143,0x28+i)]=((lambda i,q:lambda:drive(mix((slap(('y',i),1600,.017),0,1),(thud(('y',i),210*(1+q),70,.034,.18,.4,1100),.0005,.85),(bone(('y',i),1650*(1+q)),.004,.38)),2.2))(i,q),28000,.88) # yuz
    D[(143,0x3B+i)]=((lambda i,q:lambda:drive(mix((thud(('b',i),150*(1+q),42,.085,.32,.7,600),0,1),(slap(('b',i),1100,.022),.001,.55),(bone(('b',i),1250*(1+q)),.010,.45),(squish(('b',i),.16,800),.018,.22)),2.8))(i,q),26000,.92) # tekme/ezme
D[(143,0x3A)]=(lambda:mix((nrm(click('yk',1900,.05,.004)),0,1),(slap('yk',1300,.010,.08),0,.7)),28000,.8)
D[(143,0x2C)]=(lambda:mix((nrm(metal(.16,1850,.022,'mst',9)),0,.55),(bone('mst',2100),.001,.8),(thud('mst',240,90,.022,.1),0,.7)),32000,.88)     # musta
D[(143,0x30)]=(lambda:mix((nrm(modes(.50,[(2093,1,.15),(5650,.5,.08),(4186,.3,.10),(9800,.2,.04)],'cay')),0,.62),(slap('cay',2000,.010),0,.8),(thud('cay',220,90,.02,.1),0,.4)),32000,.85) # cay kasigi "cinn"
D[(143,0x23)]=(lambda:mix((zap('cop',.26,118,4800),.002,.85),(thud('cop',170,70,.04,.2),0,.8),(slap('cop',1500,.012),0,.5)),32000,.9)  # elektrikli cop
D[(143,0x39)]=(lambda:mix((nrm(modes(.18,[(5200,1,.03),(7900,.6,.02),(3300,.4,.02)],'zrh')),0,.22),(squish('zrh',.17,1700),.004,.9),(slap('zrh',2600,.010),0,.7)),32000,.85)  # bicak
D[(143,0x22)]=(lambda:drive(mix((nrm(metal(.35,410,.05,'grz',12)),0,.45),(thud('grz',135,40,.10,.35,.7,700),0,1),(bone('grz',1200),.004,.6)),2.6),28000,.94)  # gurz
D[(143,0x4B)]=(lambda:mix((nrm(metal(.55,620,.13,'pzk',16,1,.86)),0,.75),(slap('pzk',1200,.016),0,.8),(thud('pzk',190,70,.04,.2),0,.6)),30000,.9)   # pizza kuregi "tannn"
D[(143,0x43)]=(lambda:mix((nrm(modes(.24,[(3600,1,.05),(5900,.6,.03),(8300,.3,.02)],'sis')),0,.35),(slap('sis',2400,.011),0,.9),(squish('sis',.13,1300),.006,.5)),32000,.86) # sis
D[(143,0x38)]=(lambda:mix((slide('yat',.10,3200,7800),0,.55),(nrm(modes(.32,[(3050,1,.08),(5230,.7,.06),(7710,.5,.04)],'yat')),.01,.24),(squish('yat',.2,1500),.022,.95),(thud('yat',170,70,.03,.14),.012,.5)),32000,.88) # yatagan
D[(143,0x32)]=(lambda:mix((nrm(wood(.14,720,'okl',.020)),0,1),(slap('okl',1500,.010),0,.6),(thud('okl',200,80,.025,.12),0,.45)),28000,.88)   # oklava / terlik
D[(143,0x36)]=(lambda:mix(*[(swish(('lal',i),.10,2300,6500,.8,.3),.022*i,.5+.1*i) for i in range(4)],(slap('lal',2600,.012),.05,.5)),30000,.8)  # laleler
D[(143,0x2E)]=(lambda:mix((nrm(wood(.12,1180,'bst',.016)),0,1),(nrm(modes(.14,[(4300,1,.03),(6100,.5,.02)],'bst')),.001,.2),(slap('bst',1800,.009),0,.55)),32000,.86)  # Topal'in bastonu
D[(143,0x51)]=(lambda:mix((slide('giz',.12,2400,6500),0,.35),(squish('giz',.26,1000),.10,1),(squish('giz2',.2,650),.20,.6),(thud('giz',140,60,.04,.2),.10,.5)),28000,.85)
D[(143,0x52)]=(lambda:mix((squish('kes',.20,1300),0,1),(slap('kes',2200,.012),0,.7),(thud('kes',150,60,.035,.18),0,.55)),28000,.88)
