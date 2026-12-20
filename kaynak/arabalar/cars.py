# -*- coding: utf-8 -*-
"""liveries of the story vehicles"""
import os,sys; HERE=os.path.dirname(os.path.abspath(__file__)); PED=os.path.join(os.path.dirname(HERE),'ped'); sys.path[:0]=[PED,os.path.dirname(HERE),os.path.join(os.path.dirname(HERE),'city')]
_c=os.getcwd(); os.chdir(PED); from pk import *; from friends import ic; os.chdir(_c); sys.path.insert(0,HERE)
from carlib import *
J={}
def car(f): J[f.__name__]=f; return f
LAC=(26,26,32); CR=(238,230,206)
class P(Car):
    two=Ped.two; lin=Ped.lin; hexa=Ped.hexa; camo=Ped.camo; leo=Ped.leo; tile=Ped.tile; plaid=Ped.plaid
    def start(s,h=1024,name=None):
        s.unfold(1024,h,name=name); s.rng=np.random.default_rng(sum(map(ord,s.m))); s.q=dict(near=s.cov>0); sd=s.side; s.L_=np.isin(sd,('L','R')); s.Tp=sd=='T'; s.E=np.isin(sd,('F','B'))
        s.c=np.where(s.L_|s.Tp,s.Y,s.X); s.z=np.where(s.Tp,s.X+s.hi[2],s.Z); s.a=np.zeros((h,1024,3),'f4'); s.a[:]=(200,200,200); s.ph=s.part; s.zz=(s.Z-s.lo[2])/(s.hi[2]-s.lo[2]); return s
    def obstacles(s):
        """handles, mirrors, vents: parts that sit on top of the bodywork"""
        O=np.zeros((s.h,s.w),'u1'); dn=set()
        for n,R,p,g in s.at:
            if not s.shown(n) or id(g) in dn or 'rotor' in n: continue
            dn.add(id(g)); q=(g.V@R+p)[g.tri]; nr=np.cross(q[:,1]-q[:,0],q[:,2]-q[:,0]); ax=np.abs(nr).argmax(1)
            for i,k in enumerate(g.mat):
                if g.M[k][2]==s.tex.lower() or g.M[k][1][3]<200: continue
                c=q[i].mean(0)
                for sd,v in (('L',-c[0]),('R',c[0]),('T',c[2]),('F',c[1]),('B',-c[1])):
                    cx,cy,_,_=s.ch[sd]; u,w=s.un[sd](q[i]); A=np.stack([(cx+u)*s.k,(cy+w)*s.k],1); x,y=A.mean(0).astype(int)
                    if not(0<=x<s.w and 0<=y<s.h): continue
                    a=s.dep[max(0,y-6):y+7,max(0,x-6):x+7]; a=a[a>-9]
                    if len(a)==0 or v>np.median(a)-.015: cv2.fillPoly(O,[np.round(A).astype('i4')],1)
        return cv2.dilate(O,np.ones((3,3),'u1'))>0
    def find(s,im,side,M=None,**k):
        if not hasattr(s,'obs'): s.obs=s.obstacles()
        a=s.find_(im,side,M=M,**k); b=s.find_(im,side,M=~s.obs if M is None else M&~s.obs,**k); return b if b and b[3]>a[3]*.72 else a
    def col(s,c,M=None):
        C=np.asarray(c,'f4'); C=C if C.ndim==3 else np.broadcast_to(C,s.a.shape); m=np.ones(s.a.shape[:2],'f4') if M is None else np.asarray(M,'f4'); s.a=s.a*(1-m[...,None])+C*m[...,None]; return s
    def soft(s,v,w=.006): return (v/w+.5).clip(0,1).astype('f4')
    def below(s,z): return s.soft(z-s.Z)*(~s.Tp)
    def band(s,z,w): return s.soft(w/2-np.abs(s.Z-z))*(~s.Tp)
    def isp(s,*n): k=[i for i,x in enumerate(s.names) if x.startswith(n)]; return np.isin(s.part,k)
    def find_(s,im,side,M=None,at=None,mx=9.,mn=.12,pad=.03,face=None,close=.03):
        """biggest free place for this picture on one side: every point of it lies on bodywork"""
        if face=='front': im=im.rotate(-90,expand=True)
        if face=='back': im=im.rotate(90,expand=True)
        f=4; q_=int(close*s.k)|1; ok=(cv2.morphologyEx(s.cov,cv2.MORPH_CLOSE,np.ones((q_,q_),'u1'))>0)&(s.side==side); ok=ok if M is None else ok&M; g=(cv2.resize(ok.astype('f4'),(s.w//f,s.h//f),interpolation=cv2.INTER_AREA)>.97).astype('f8'); I=cv2.integral(g); ar=im.height/im.width
        x,y,a,b=s.ch[side]; w=min(mx,a); k=s.k/f
        while w>mn:
            W,H=int((w+2*pad)*k),int((w*ar+2*pad)*k)
            if 2<W<g.shape[1] and 2<H<g.shape[0]:
                S=I[H:,W:]-I[:-H,W:]-I[H:,:-W]+I[:-H,:-W]; V_=S>=W*H*.995; V_=V_&(np.abs((np.arange(S.shape[0])+H/2)*f/s.k-y-a*0-b/2)<.05)[:,None] if side=='T' else V_; V_=V_&(np.abs((np.arange(S.shape[1])+W/2)*f/s.k-x-a/2)<.05)[None] if side in 'FB' else V_; yy,xx=np.nonzero(V_)
                if len(yy):
                    cx,cy=(xx+W/2)*f,(yy+H/2)*f
                    if at is None: t=((ok.nonzero()[1].mean()),(ok.nonzero()[0].mean()))
                    else: t=((x+at[0]*a)*s.k,(y+at[1]*b)*s.k)
                    i=np.argmin((cx-t[0])**2+2*(cy-t[1])**2); return im,cx[i],cy[i],w*s.k,w*ar*s.k
            w*=.96
        return None
    def put(s,im,side,al=1.,**k):
        r=s.find(im,side,**k)
        if r is None: print(s.m,'no place',side); return s
        im,cx,cy,w,h=r; x0,y0=int(cx-w/2),int(cy-h/2); t=np.array(im.convert('RGBA').resize((max(1,int(w)),max(1,int(h))),Image.LANCZOS)).astype('f4'); H,Wd=t.shape[:2]; A=t[...,3:]/255*al; s.a[y0:y0+H,x0:x0+Wd]=s.a[y0:y0+H,x0:x0+Wd]*(1-A)+t[...,:3]*A; s.log=getattr(s,'log',[])+[(side,round(w/s.k,2))]; return s
    def sides(s,im,**k):
        """same writing on both sides, at the same place along the car"""
        at=k.pop('at',(.5,.5)); s.put(im,'L',at=at,**k); s.put(im,'R',at=(1-at[0],at[1]),**k); return s
    def best(s,*C,**k):
        """writing on both sides: takes the stripe of the door where it can be biggest; C = (picture, mask)"""
        R=[(min([(lambda q:q[3] if q else 0)(s.find(im,d,M=M,at=k.get('at',(.5,.5)) if d=='L' else (1-k.get('at',(.5,.5))[0],k.get('at',(.5,.5))[1]),**{a:b for a,b in k.items() if a!='at'})) for d in 'LR']),i) for i,(im,M) in enumerate(C)]; i=max(R,key=lambda q:q[0]*(1.25 if q[1]==0 else 1))[1]; return s.sides(C[i][0],M=C[i][1],**k)
    def name(s,f,up,low,mx=1.6,**k): t,b,m=s.m_; return s.best((f(up),s.Z>m+.01),(f(low),s.Z<m-.02),mx=mx,**k)
    def hood(s,im,**k): return s.put(im,'T',M=s.isp('bonnet'),face='front',**k)
    def trunk(s,im,**k): return s.put(im,'T',M=s.isp('boot'),face='back',**k)
    def tail(s,im,**k): return s.put(im,'B',at=(.5,.5),**k)
    def trim(s,c1,c2=None,tex=('vehiclegeneric256',)):
        c2=c2 or c1
        def f(c,n):
            if n and n!=s.tex.lower(): return {(60,255,0):c1,(255,0,175):c2,(0,255,255):c2}.get(c[:3])
        s.recolour(f); return s
    def fin(s,dirt=.25):
        r=cv2.GaussianBlur(s.rng.normal(0,1,s.a.shape[:2]).astype('f4'),(0,0),1.); R=cv2.GaussianBlur(s.rng.normal(0,1,s.a.shape[:2]).astype('f4'),(0,0),9); R/=R.std(); s.a*=(1+.012*r/r.std())[...,None]
        d=((.30-s.zz)/.30).clip(0,1)*(~s.Tp)*(.75+.35*R).clip(0,1.2)*dirt; s.a=s.a*(1-d[...,None])+np.array([52,44,36])*d[...,None]; return s
    def pic(s): return Image.fromarray(s.a.clip(0,255).astype('u1'))
    def belt(s):
        """height of the window sill: widest row of the side"""
        a=(s.side=='L')&(s.cov>0); y=a.sum(1); r=np.flatnonzero(y>.80*y.max()); return s.hi[2]+.03-r.min()/s.k, s.hi[2]+.03-r.max()/s.k
def gang(p,base,low,line,name,logo,hood=None,roof=None,at=(.5,.62),sub=None,trunk=None,h=1024,tin=None,nt=None):
    p.start(h,nt); t,b=p.belt(); m=b+(t-b)*.42; p.col(base); p.col(low,p.below(m)); p.col(line,p.band(m,.028)); p.col(line,p.band(t-.05,.012)); p.trim(base,tin or low); p.m_=(t,b,m); return p
# ---------------- friends
GR=(30,112,56); GD=(14,50,28)
@car
def greenwoo(p):
    gang(p,GR,CR,CR,0,0); cm=(p.key2==2)&(p.Z>p.m_[0]+.02)&~p.isp('boot'); p.col(CR,cm); p.trim(GR,CR); p.name(lambda c:txt('TOPAL MAHALLESİ','I',*c),(CR,GD,6),(GR,GR,0),mx=1.9).hood(ic('paw',CR),mx=.75).put(txt('TOPAL','I',CR,GD,6),'T',M=p.isp('boot'),face='back',mx=.95); return p
TQ=(24,150,158); TD=(12,72,84)
@car
def savanna(p): gang(p,TQ,W,(240,196,60),0,0,nt='remapsavanna92body128'); p.name(lambda c:txt('SEZAR','R',*c),(W,TD,7),(TD,TD,0),mx=1.2).hood(icon('swap',W,TD),mx=.8).trunk(txt('AZ TAKAS','R',W,TD,7),mx=1.1); return p
RG=(26,74,44)
@car
def picador(p): gang(p,RG,CR,CR,0,0); p.name(lambda c:txt('RAYDIR','C',*c),(CR,K,7),(RG,RG,0),mx=1.2).hood(icon('skull',CR,RG),mx=.75).tail(txt('HIZLI VE KISA','D',CR),mx=1.0,M=p.isp('boot')); return p
def sm(p): return p.tile(icon('cloud',(176,212,182),(22,66,36)),.42,(34,96,50),size=.62,al=.9)
@car
def glendale(p): gang(p,(34,96,50),(34,96,50),CR,0,0); p.col(sm(p)); t,b,m=p.m_; p.col(CR,(p.Z>t+.04)&~p.isp('bonnet','boot')); p.col(CR,p.band(t-.02,.02)); p.trim((34,96,50),CR); p.sides(badge('BÜYÜK DUMAN',bg=(20,58,32),c=CR,br=(176,212,182),f='C',w=1000,h=210),mx=1.5,M=p.Z<t-.03,at=(.5,.45)).hood(icon('cloud',(236,240,234),K),mx=.85).trunk(badge('DUMAN',bg=(20,58,32),c=CR,br=(176,212,182),f='C'),mx=.8); return p
def dye3(p,per=.62,tw=1.):
    """batik colours round a centre on every side"""
    C=np.array([(206,44,60),(236,134,40),(244,208,64),(62,160,84),(44,110,188),(134,62,164),(206,44,60)],'f4'); u=np.where(p.E|(p.side==''),p.X,p.Y); v=np.where(p.Tp,p.X,p.Z-(p.lo[2]+p.hi[2])*.5); a=np.arctan2(v,u+1e-6); r=np.hypot(u,v); t=((a/(2*np.pi)*tw+r/per/1.6+.04*np.sin(r*18))%1)*6; i=np.floor(t).astype(int).clip(0,5); f=(t-i)[...,None]; f=f*f*(3-2*f); return C[i]*(1-f)+C[i+1]*f
@car
def camper(p): p.start(2048,'remapcamperbody256'); p.col(dye3(p,.8,2.)); t=p.Z; z0=p.lo[2]; p.col(W,(p.key2==2)*.0+p.band(z0+(p.hi[2]-z0)*.50,.03)); p.trim((90,52,130),(244,208,64)); q=stack([(txt('HAKİKAT','B',W,(40,20,60),10),1.)]); p.sides(q,mx=2.2,M=p.zz<.49,at=(.5,.6)); p.put(ic('peace',W),'F',mx=.62,at=(.5,.6)); p.tail(ic('peace',W),mx=.4,M=(p.zz<.62)&(p.zz>.36)); return p
OR=(226,112,34); PU=(70,34,110)
@car
def topfun(p): gang(p,OR,PU,W,0,0,h=2048); q=stack([(txt('SIFIR RC','I',W,LAC,9),1.),(txt('KUMANDA BENDE','D',LAC),.95)],.05); p.sides(q,mx=2.0,at=(.68,.35),M=p.Z>p.m_[2]+.04).hood(txt('0','I',(250,220,70),LAC,9),mx=.4).tail(txt('SIFIR RC','I',W,LAC,9),mx=.9); p.trim(OR,PU); return p
GO=(226,178,64)
@car
def stretch(p): gang(p,LAC,LAC,GO,0,0); t,b,m=p.m_; p.name(lambda c:txt('ÇILGIN KÖPEK','I',c),GO,GO,mx=1.9).hood(ic('dog',GO,LAC),mx=.8).trunk(txt('ÇILGIN KÖPEK','I',GO),mx=1.1); p.trim(LAC,GO); return p
@car
def towtruck(p): gang(p,(224,104,26),LAC,W,0,0,h=1024); p.best((txt('TOPAL OTO TAMİR','B',LAC),p.Z>p.m_[2]+.01),(txt('TOPAL OTO TAMİR','B',W),p.Z<p.m_[2]-.02),mx=1.6).hood(ic('gear',LAC,(224,104,26)),mx=.8); p.trim((224,104,26),LAC); return p
LEO=((214,160,80),(40,24,18),(150,94,40))
@car
def broadway(p): gang(p,(96,40,136),(96,40,136),GO,0,0,nt='remapbroadway92body128'); t,b,m=p.m_; p.col(p.leo(*LEO,cell=.15),np.maximum(p.soft(p.Z-m),p.Tp)); p.col(GO,p.band(m,.03)); p.trim((96,40,136),(96,40,136)); p.sides(txt('JİZZİ','T',GO),M=p.Z<m-.02,mx=.9).trunk(badge('ZEVK KULÜBÜ' if 0 else 'JİZZİ',bg=(60,22,90),c=GO,br=GO,f='T'),mx=.8); return p
RD=(142,22,28); G2=(224,176,70)
def ejder(p,a,b,nt): gang(p,a,b,G2,0,0,nt=nt); p.name(lambda c:txt('EJDERLER','Y',c),G2,G2,mx=1.5).hood(ic('ejder',G2,a),mx=.85).trunk(txt('EJDERLER','Y',G2),mx=1.0); p.trim(a,b); return p
@car
def sultan(p): return ejder(p,RD,LAC,'remapsultanbody256')
@car
def stratum(p): return ejder(p,LAC,RD,'remapstratum292body256')
@car
def elegy(p): ejder(p,LAC,LAC,'remapelegybody128'); r=p.Tp|(p.E); [p.col(G2,(np.abs(np.abs(p.X)-.10)<.035)&r&~p.isp('bonnet','boot')) for _ in(0,)]; return p
# ---------------- gangs
HON=(238,184,52); LP=(112,48,156); DP=(60,20,90)
def balli(p): gang(p,LP,DP,HON,0,0); f=((-p.Y-p.lo[1]*0+.1)/(p.hi[1]*.9)).clip(0,1); p.col(p.hexa(LP,HON,.11,.016,fade=f*.95),np.maximum(p.soft(p.Z-p.m_[2]-.02),p.Tp)); p.name(lambda c:txt('BALLILAR','I',HON,K,7),0,0,mx=1.35).hood(icon('bee',HON,DP),mx=.85).trunk(txt('HER YER BAL','I',W,K,7),mx=1.0); p.trim(LP,DP); return p
@car
def majestic(p): return balli(p)
@car
def tahoma(p): return balli(p)
YEL=(240,190,24); BK=(30,28,30)
def vagon(p,nt=None): gang(p,YEL,BK,BK,0,0,nt=nt); t,b,m=p.m_; hz=p.two(YEL,BK,p.lin(np.where(p.L_,p.Y,p.X)+p.Z,.22,.11)); p.col(hz,p.band(m-.06,.12)); p.col(BK,p.band(m,.016)); p.sides(txt('VAGONLAR','X',BK,sp=4),M=p.Z>m+.01,mx=1.5).hood(icon('train',BK,YEL),mx=.8).trunk(txt('VAGONLAR','X',BK,sp=4),mx=1.0); p.trim(YEL,BK); return p
@car
def oceanic(p): return vagon(p)
@car
def tornado(p): return vagon(p,'remaptornado92body128')
@car
def hermes(p): gang(p,TQ,TD,W,0,0); p.sides(txt('AZ TAKAS','R',W,TD,7),M=p.Z>p.m_[2]+.01,mx=1.4).hood(icon('swap',W,TD),mx=.7).trunk(txt('AL GÜLÜM VER GÜLÜM','D',W),mx=1.1); p.trim(TQ,TD); return p
RB=(36,78,180); RDK=(18,32,80)
def rifat(p,nt=None): gang(p,RB,RDK,W,0,0,nt=nt); st=p.soft(.06-np.abs(np.abs(p.X)-.16))*(p.Tp|p.E); hm=p.isp('bonnet','boot'); p.col(W,st*(~hm)); p.name(lambda c:txt('RIFATLAR','R',W,RDK,6),0,0,mx=1.4).hood(icon('mus',W),mx=1.1).trunk(txt('USTA İŞİ','B',W),mx=.9); p.trim(RB,RDK); return p
@car
def sabre(p): return rifat(p)
@car
def stallion(p): return rifat(p)
@car
def blade(p): return rifat(p,'remapblade92body128')
SR=(176,28,32); NV=(20,32,64)
def liman(p): gang(p,SR,NV,W,0,0); t,b,m=p.m_; [p.col(W,p.band(m-d,.022)) for d in(.06,.12)]; p.best((txt('LİMAN TAYFASI','B',W),p.Z>m+.01),(txt('LİMAN TAYFASI','B',W),p.Z<m-.15),mx=1.7).hood(icon('anchor',W),mx=.75).trunk(txt('LİMAN TAYFASI','B',W),mx=1.1); p.trim(SR,NV); return p
@car
def buccanee(p): return liman(p)
@car
def manana(p): return liman(p)
@car
def tampa(p): return liman(p)
BU=(92,14,28); CG=(214,168,70)
def baba(p): gang(p,LAC,BU,CG,0,0); t,b,m=p.m_; p.name(lambda c:txt('BABALAR','Y',CG),0,0,mx=1.1).hood(icon('crest',CG,(44,10,18)),mx=.7).trunk(txt('BABALAR','Y',CG),mx=.9); p.trim(LAC,BU); return p
@car
def sentinel(p): return baba(p)
@car
def admiral(p): return baba(p)
@car
def feltzer(p): return baba(p)
# ---------------- state
NAV=(30,42,92); SIL=(228,230,234)
def polis(p,a,b,ink,word='POLİS',sub='TOPAL CITY',line=GO,h=1024,top=None,hi=None):
    p.start(h); t,bb=p.belt(); d=p.isp('door')&p.L_; p.col(a); p.col(b,p.L_&(np.abs(p.Y-.05)<(p.hi[1]-p.lo[1])*.24)); p.col(top or b,p.Z>t+.03); p.col(a,p.isp('bonnet','boot','bump')); m=t-.07; p.col(line,p.band(m,.03)); p.m_=(t,bb,m)
    q=stack([(txt(word,'B',ink),1.),(txt(sub,'D',ink),.72)],.05); p.sides(q,M=p.Z<m-.03,mx=1.35); w=hi or (W if sum(a)<380 else ink); p.hood(txt(word,'B',w),mx=1.1); p.trunk(txt(word,'B',w),mx=1.0); p.trim(a,b); return p
@car
def copcarla(p): return polis(p,NAV,SIL,NAV)
@car
def copcarsf(p): return polis(p,(112,160,214),SIL,(24,32,70),line=(24,32,70))
@car
def copcarvg(p): return polis(p,SIL,(38,38,46),W,line=(240,196,60),top=SIL,hi=(38,38,46))
@car
def copcarru(p): return polis(p,(80,54,34),(176,144,92),(60,36,20),'ŞERİF','KIRSAL BÖLGE')
CU=[(40,42,50),(66,70,80),(98,102,112),(134,138,146)]; CA=[(58,62,40),(96,94,58),(140,126,82),(176,160,114)]
def camo(p,C,word,sub,h=2048,cell=.06,big=.75,hood=None,bg=LAC,ink=W,mx=1.9,at=(.5,.4)):
    p.start(h); keep=p.c,p.z; pl=mx<1.05; p.c=p.Y+.37*p.X; p.z=np.where(p.Tp,p.X+p.hi[2],p.Z); p.col(p.camo(C,cell,big)); p.c,p.z=keep; q=badge(word,sub,bg=bg,c=ink,w=900,h=260); p.sides(txt(word,'X',ink,bg,6) if pl else q,mx=.8 if pl else mx,at=at,close=0,M=p.isp('door') if pl else None); p.trim(C[1],C[2])
    p.recolour(lambda c,n:C[1] if n=='vehiclegeneric256' and c[:3] in((45,60,90),(130,115,100)) else None); return p
@car
def enforcer(p): camo(p,CU,'ÖZEL TİM',''); p.put(txt('ÖZEL TİM','I',W,LAC,8),'B',mx=.9,at=(.5,.4)); p.hood(txt('POLİS','B',W,LAC,6),mx=.8); return p
@car
def swatvan(p): camo(p,CU,'ÖZEL TİM','',mx=1.4); p.put(txt('ÖZEL TİM','I',W,LAC,8),'T',face='front',mx=.8,at=(.15,.5),M=p.Y>1.2); return p
@car
def barracks(p): camo(p,CA,'ORDU','',bg=(40,42,28),ink=(226,214,166),mx=1.0,at=(.65,.5)); p.hood(txt('ORDU','X',(226,214,166),(40,42,28),6),mx=.9); return p
@car
def patriot(p): camo(p,CA,'ORDU','',h=1024,bg=(40,42,28),ink=(226,214,166),mx=.7); p.hood(txt('ORDU','X',(226,214,166),(40,42,28),6),mx=1.0); return p
@car
def fbiranch(p): gang(p,LAC,LAC,GO,0,0); q=stack([(txt('T.B.İ.','B',GO),.8),(txt('TOPAL BÜRO İSTİHBARAT','D',W),1.)],.06); p.name(lambda c:q,0,0,mx=1.4).hood(txt('T.B.İ.','B',GO),mx=1.0).put(txt('T.B.İ.','B',GO),'B',mx=.7); p.trim(LAC,LAC); return p
@car
def securica(p): gang(p,LAC,LAC,(240,192,40),0,0,h=2048); z=p.lo[2]+(p.hi[2]-p.lo[2])*.46; p.col((240,192,40),p.band(z,.14)); p.col(p.two((240,192,40),LAC,p.lin(np.where(p.L_,p.Y,p.X)+p.Z,.28,.14)),p.band(z,.10)); q=stack([(txt('TOPAL BANK','B',(240,192,40)),1.),(txt('GÜVENLİK 7/24 NÖBETTE','D',W),.9)],.06); p.sides(q,mx=1.6,M=p.Z>z+.08,at=(.62,.2)); p.put(txt('TOPAL BANK','B',(240,192,40)),'B',mx=1.2,M=p.Z>z+.08); p.trim(LAC,LAC); return p
@car
def polmav(p): p.start(1024); p.col(NAV); z=p.lo[2]+(p.hi[2]-p.lo[2])*.50; p.col(SIL,p.soft(p.Z-z)*(~p.Tp)); p.col(SIL,p.Tp); p.col(GO,p.band(z,.05)); p.sides(txt('POLİS','B',W),mx=1.25,M=p.Z<z-.04); p.trim(NAV,SIL); return p

def bike():
    """police motorcycle: keeps its own pictures, new stickers and paint"""
    c=Car('copbike'); D=Image.new('RGBA',(256,256),(255,255,255,0))
    def q(im,x0,y0,x1,y1): x0,y0,x1,y1=[int(v*256) for v in(x0,y0,x1,y1)]; w,h=x1-x0-4,y1-y0-4; im=im.convert('RGBA').resize((w,h),Image.LANCZOS); D.alpha_composite(im,(x0+2,y0+2))
    f=lambda t:(lambda i:i.crop(i.getbbox()))(txt(t,'B',W)); q(f('POLİS'),0,.81,1,1); q(f('PAL'),.5,.545,1,.8); b=ic('paw',GO,NAV).convert('RGBA'); q(b,.02,.02,.47,.47)
    S=f('TO').resize((124,60),Image.LANCZOS); o=Image.new('RGBA',(128,64),(255,255,255,0)); o.alpha_composite(S,(2,2))
    for g in c.geos:
        for M in g.M:
            if M[2]=='vehiclepoldecals128': c.setmat(M,(255,255,255,242),'topal_copbike')
            elif M[2]=='copbike92body128': c.setmat(M,(84,112,206,255))
    c.tex='topal_copbike'; return c,{'topal_copbike':D,'copbike92decalSA64':o}
