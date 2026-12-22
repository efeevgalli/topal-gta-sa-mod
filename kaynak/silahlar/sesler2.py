# mermi isabeti (banka 27), patlama (52), donerci (36)
from sesler import *
def tok(k,fc,tau,d=.25,sp=None): return nrm(exn(d,k,sp or SP(-14,-3,2,3,2,0,-3,-8,-18),tau,.4,128))
def seken(k,d=.5,f0=3400,f1=1300,w=.03): # sekme isligi (doppler)
    n=N(d); t=T(n); f=f1+(f0-f1)*np.exp(-t/(d*.35)); f*=1+.02*np.sin(2*np.pi*(26+20*t)*t); y=np.sin(2*np.pi*np.cumsum(f)/SR)*(.7+.3*np.sin(2*np.pi*47*t)); return fade(nrm(y*np.minimum(1,t/w)*np.exp(-t/(d*.2))),0,.08)
D[(27,0)]=(lambda:mix((nrm(metal(.5,1400,.05,'sk0',10)),0,.4),(seken('sk0',.55),.004,.6),(nrm(click('sk0',5200,.03,.003)),0,.8)),30000,.82)
for i in range(3):
    r=.92+.09*i
    D[(27,1+i)]=((lambda i,r:lambda:mix((tok(('tpr',i),700,.018,.24,SP(-8,2,4,2,-2,-7,-13,-20,-32)),0,1),(thud(('tpr',i),190*r,70,.022,.12),0,.7),(grains(.24,('tpr',i),22,2400*r,.045),.012,.28)))(i,r),26000,.86) # toprak
    D[(27,4+i)]=((lambda i,r:lambda:mix((nrm(metal(.34,980*r,.055,('mt',i),13)),0,.85),(nrm(click(('mt',i),4600,.03,.002)),0,.8),(thud(('mt',i),330*r,150,.018,.08),0,.45)))(i,r),32000,.86)   # sac "tang"
    D[(27,7+i)]=((lambda i,r:lambda:drive(mix((thud(('et',i),210*r,62,.036,.18,.5,900),0,1),(slap(('et',i),1700*r,.014),0,.75),(squish(('et',i),.16,1250*r),.006,.7),(nrm(click(('et',i),3300,.02,.0015)),0,.35)),2.3))(i,r),28000,.94)  # et: tok + islak
    D[(27,10+i)]=((lambda i,r:lambda:mix((nrm(metal(.4,1500*r,.045,('sk',i),11)),0,.45),(seken(('sk',i),.46,3000+700*i,1100+250*i),.004,.7),(nrm(click(('sk',i),5400,.03,.0025)),0,.85)))(i,r),32000,.84)  # sekme
    D[(27,13+i)]=((lambda i,r:lambda:mix((tok(('bt',i),1500,.016,.42,SP(-16,-5,0,3,4,3,0,-5,-14)),0,1),(nrm(click(('bt',i),3800,.03,.002)),0,.8),(thud(('bt',i),260*r,110,.015,.08),0,.4),(grains(.42,('bt',i),46,4300*r,.085,1.6,.6),.010,.36)))(i,r),32000,.86)  # beton + moloz
    D[(27,16+i)]=((lambda i,r:lambda:mix((nrm(exn(.36,('su',i),SP(-20,-8,-1,2,2,0,-3,-9,-20),.045,.25)),0,.9),*[(np.sin(2*np.pi*(f*T(N(.07))+f*6*T(N(.07))**2))*env(N(.07),.003,.018),t,g) for f,t,g in ((420*r,.03,.6),(690*r,.075,.45),(980*r,.12,.3))]))(i,r),26000,.8) # su
    D[(27,19+i)]=((lambda i,r:lambda:mix((nrm(wood(.16,430*r,('odn',i),.020)),0,1),(tok(('odn',i),1500,.010,.12),0,.6),(grains(.22,('odn',i),16,2600,.05,2.2),.012,.3)))(i,r),30000,.88) # tahta
D[(27,0x16)]=(lambda:mix((nrm(modes(.18,[(6100,1,.03),(8900,.6,.022),(11800,.4,.015)],'kvn')),0,1)),32000,.75)
D[(27,0x17)]=(lambda:mix((nrm(modes(.12,[(5700,1,.025),(8300,.6,.02)],'kv2')),0,1),(nrm(modes(.12,[(6500,1,.02),(9400,.5,.015)],'kv3')),.07,.6)),32000,.75)
# ---- patlama
@s(52,1,27000,.95)
def pat_ana():
    d=2.9; y=nrm(exn(d,'pa',SP(4,6,3,0,-4,-10,-17,-26,-40),.34,.55,1024)); b=nrm(exn(.6,'pb',SP(0,4,5,4,2,-2,-7,-14,-26),.10,.4,128)); g=grains(d,'pg',90,2600,.55,1.2,.8,.12)
    return fade(lim(drive(mix((b,0,1),(y,.004,.9),(sweep(1.2,105,27,.10,.32),0,1.0),(g,0,.16)),3.0),.6),0,.2)
D[(52,2)]=(lambda:fade(drive(mix((sweep(1.0,88,24,.12,.30),0,1),(nrm(lp(rng('p2').standard_normal(N(1.0))*env(N(1.0),.002,.2),130)),0,.5)),2.6),0,.1),16000,.95)
D[(52,3)]=(lambda:fade(lim(drive(mix((nrm(exn(.9,'p3',SP(-4,3,5,3,0,-3,-8,-15,-28),.13,.4,128)),.001,1),(nrm(click('p3',2400,.03,.004)),0,.7),(sweep(.7,160,40,.05,.14),0,.8)),4.0),.6),0,.1),24000,.95)
D[(52,4)]=(lambda:fade(mix((lim(drive(nrm(exn(.8,'p4',SP(-10,0,3,4,2,0,-4,-10,-20),.09,.35,128)),3.4),.6),.012,1),(nrm(hp(rng('p4').standard_normal(N(.05))*env(N(.05),.0002,.006),600)),0,.8),(grains(.8,'p4g',60,3800,.20,1.4,.6),.05,.35)),0,.1),27000,.95)
@s(52,0,22050,.8)
def yangin(): # dongu: harlama + citirti
    d=1.9; x=.2; y=nrm(tfn(d+x,lambda t,f:db(np.interp(np.log2(f),np.log2([40,90,200,600,2000,6000,11000]),[0,2,0,-7,-15,-20,-28])),'yn',1024)); n=len(y); y*=1+.5*np.clip(lp(rng('ynm').standard_normal(n),6,2)*40,-1,1); r=rng('ync'); g=np.zeros(n)
    for i in range(60): g=put(g,nrm(click(('yn',i),r.uniform(1400,6000),.02,r.uniform(.0008,.004))),r.uniform(0,d+x-.03),r.uniform(.08,.6)*r.random())[:n]
    return loop(y*.7+g*.4,x)
# ---- donerci: elektrikli bicak
def dmotor(d,f,k,ph=0): # 100 hz ailesi, vizilti
    n=N(d); F=np.broadcast_to(f,n); p=np.cumsum(F)/SR; y=.6*(2*(p%1)-1)+.4*np.sign(np.sin(2*np.pi*p*2))+.35*np.sin(2*np.pi*p*7)+.28*np.sin(2*np.pi*p*13)*(1+.5*np.sin(2*np.pi*p*.5))+.2*np.sin(2*np.pi*p*31); return y
def ciz(d,k,br): return nrm(tfn(d,lambda t,f:np.exp(-((np.log2(f)-np.log2(br))/.9)**2),k,512))
@s(36,1,24000,.55)
def d_rolanti(): d=1.0; x=.1; y=lp(dmotor(d,84.0,'d'),2600); return nrm(y)*.8+loop(ciz(d+x,'dr',3000),x)*.10
@s(36,0,24000,.85)
def d_kesim(): # 7532 ornek kalkis, sonra dongu
    o=int(7532/24000*SR+.5); d=1.2; x=.1; f=132.5; y=lp(dmotor(d,f,'d'),5200)*(.85+.15*np.sin(2*np.pi*T(N(d))*17.5)); z=loop(ciz(d+x,'dk',3600)*(.6+.4*np.clip(lp(rng('dkm').standard_normal(N(d+x)),30,2)*22,-1,1)),x); L=nrm(y)*.75+z*.5
    ff=84+(f-84)*np.minimum(1,(T(o)/(o/SR))**.6); p=dmotor(o/SR,ff+np.linspace(0,0,o),'d'); a=nrm(lp(p,4200))*.75*np.linspace(.6,1,o); b=np.concatenate([a,L]); k=N(.03); w=np.linspace(0,1,k); b[o-k:o]=b[o-k:o]*(1-w)+L[-k:]*w; return b
@s(36,2,24000,.7)
def d_dur(): d=1.1; t=T(N(d)); y=lp(dmotor(d,132*np.exp(-t/.5)+8,'d'),3800)*np.exp(-t/.38); return fade(mix((nrm(y),0,1),(clack('dd',2000,800),.70,.3)),0,.08)
