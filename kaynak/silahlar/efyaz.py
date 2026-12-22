# -*- coding: utf-8 -*-
"""reads effects.fxp into plain lists, rewrites the weapon effects, writes it back"""
import re,copy,os; H=os.path.dirname(os.path.abspath(__file__)); SRC='D:/SteamLibrary/steamapps/common/Grand Theft Auto San Andreas/models/effects.fxp'
t=open(SRC,'rb').read().decode('latin1')
def pinfo(b):
    L=b.split('\r\n'); k=re.match(r'FX_INFO_(\w+)_DATA:',L[0]).group(1); hd=[];tr=[];i=1
    while i<len(L):
        if i+1<len(L) and L[i+1]=='FX_INTERP_DATA:':
            n=L[i]; lp=L[i+2]; nk=int(L[i+3].split(':')[1]); i+=4; K=[]
            for _ in range(nk): assert L[i]=='FX_KEYFLOAT_DATA:'; K.append((L[i+1].split(': ')[1],L[i+2].split(': ')[1])); i+=3
            tr.append([n,lp,K])
        else: hd.append(L[i]); i+=1
    return [k,hd,tr]
def sinfo(x):
    k,hd,tr=x; o=[f'FX_INFO_{k}_DATA:']+hd
    for n,lp,K in tr: o+=[n,'FX_INTERP_DATA:',lp,f'NUM_KEYS: {len(K)}']+[q for a,b in K for q in('FX_KEYFLOAT_DATA:','TIME: '+a,'VAL: '+b)]
    return '\r\n'.join(o)
def psys(s):
    P=s.split('FX_PRIM_EMITTER_DATA:\r\n\r\n'); pr=[]
    for e in P[1:]:
        m=re.match(r'(.*?NUM_INFOS: )(\d+)\r\n(.*?)(LODSTART.*)\Z',e,re.S); inf=[pinfo(b) for b in m.group(3).split('\r\n\r\n') if b]; assert len(inf)==int(m.group(2)); pr.append([m.group(1),inf,m.group(4)])
    return [P[0],pr]
def ssys(S): h=re.sub(r'NUM_PRIMS: \d+',f'NUM_PRIMS: {len(S[1])}',S[0]); return h+''.join('FX_PRIM_EMITTER_DATA:\r\n\r\n'+a+f'{len(inf)}\r\n'+''.join(sinfo(x)+'\r\n\r\n' for x in inf)+c for a,inf,c in S[1])
P=re.split(r'(?=FX_SYSTEM_DATA:)',t); Q=[P[0]]; D={}
for s in P[1:]:
    x=psys(s); n=re.search(r'FILENAME: *\S*/(\S+)\.fxs',s).group(1); D[n]=x; Q.append(x); assert ssys(x)==s,n
print('reads and writes the original exactly:',''.join(q if isinstance(q,str) else ssys(q) for q in Q)==t,len(D),'effects')
f=lambda v:'%.3f'%v
def tr(n,v): return [n,'LOOPED: 0',[(f(0),f(v))] if not isinstance(v,list) else [(f(a),f(b)) for a,b in v]]
ORD=dict(EMSPEED=('SPEED','BIAS'),EMDIR=('DIRX','DIRY','DIRZ'),EMLIFE=('LIFE','BIAS'),EMRATE=('RATE',),EMANGLE=('MIN','MAX'),FORCE=('FORCEX','FORCEY','FORCEZ'),SPRITERECT=('TOP','BOTTOM','LEFT','RIGHT'),DIR=('X','Y','Z'),SIZE=('SIZEX','SIZEY','SIZEXBIAS','SIZEYBIAS'),COLOUR=('RED','GREEN','BLUE','ALPHA'),EMROTATION=('ANGLEMIN','ANGLEMAX'),FRICTION=('FRICTION',),ROTSPEED=('MINCW','MAXCW','MINCCW','MAXCCW'),TRAIL=('TRAILTIME','SCREENSPACE'),FLAT=('RX','RY','RZ','UX','UY','UZ','AX','AY','AZ'),SELFLIT=(),COLOURBRIGHT=('RED','GREEN','BLUE','ALPHA','BIAS'),EMSIZE=('RADIUS','SIZEMINX','SIZEMAXX','SIZEMINY','SIZEMAXY','SIZEMINZ','SIZEMAXZ'),WIND=('WINDFACTOR',),GROUNDCOLLIDE=('BOUNCE','SPEEDMULT','BOUNCEERROR'))
def I(k,*v): return [k,[] if k[:2]=='EM' else ['TIMEMODEPRT: 1'],[tr(n,x) for n,x in zip([o+':' for o in ORD[k]],v)]]
def col(*K): return I('COLOUR',*[[(a,c[i]) for a,c in K] for i in range(4)])
def size(*K): return I('SIZE',[(a,s) for a,s,*_ in K],[(a,(q[0] if q else s)) for a,s,*q in K],0,0)
def E(name,tex,add,inf,lod=(120,255)): return ['FX_PRIM_BASE_DATA:\r\nNAME: %s\r\nMATRIX: 1.000 0.000 0.000 0.000 1.000 0.000 0.000 0.000 1.000 0.000 0.000 0.000 \r\nTEXTURE: %s\r\nTEXTURE2: NULL\r\nTEXTURE3: NULL\r\nTEXTURE4: NULL\r\nALPHAON: 1\r\nSRCBLENDID: 4\r\nDSTBLENDID: %d\r\n\r\nNUM_INFOS: '%(name,tex,1 if add else 5),inf,'LODSTART: %.3f\r\nLODEND: %.3f\r\n'%lod]
def get(p,k): return next(x for x in p[1] if x[0]==k)
def put(p,x):
    for i,y in enumerate(p[1]):
        if y[0]==x[0]: p[1][i]=x; return
    p[1].append(x)
def tex(p,n): p[0]=re.sub(r'TEXTURE: \S+','TEXTURE: '+n,p[0],count=1)
def prim(s,n): return next(p for p in D[s][1] if re.search(r'NAME: (.+)\r',p[0]).group(1)==n)
def cb(*K): return I('COLOURBRIGHT',*[[(a,c[i]) for a,c in K] for i in range(5)])
tail=re.search(r'(LODEND: \S+\r\n)(.*)',D['explosion_medium'][1][0][2],re.S); 
# the last emitter of a system carries the system's closing lines: keep them on whatever is last
def addp(s,p):
    L=D[s][1]; m=re.match(r'(LODSTART: \S+\r\nLODEND: \S+\r\n)(.*)\Z',L[-1][2],re.S); mid=re.match(r'(LODSTART: \S+\r\nLODEND: \S+\r\n)(.*)\Z',D['explosion_medium'][1][0][2],re.S).group(2); L[-1][2]=m.group(1)+mid; p=copy.deepcopy(p); p[2]+=m.group(2); L.append(p)
# ---- explosions: white core, gold, magenta, violet smoke, ring, sparks that fall
SC=dict(explosion_tiny=.22,explosion_small=.62,explosion_molotov=.55,explosion_medium=1.,explosion_large=1.5,explosion_fuel_car=1.,explosion_barrel=.7,explosion_crate=.5,explosion_door=.6)
for n,k in SC.items():
    if n not in D: print('no',n); continue
    for p in D[n][1]:
        nm=re.search(r'NAME: (.+)\r',p[0]).group(1)
        if nm=='explosion' and any(x[0]=='COLOURBRIGHT' for x in p[1]): put(p,cb((0,(255,255,255,0,0)),(.02,(255,225,160,170,20)),(.16,(255,140,40,165,30)),(.38,(210,40,120,130,30)),(.68,(90,20,150,80,20)),(1,(20,0,40,0,0)))) if n!='explosion_molotov' else put(p,cb((0,(255,255,255,0,0)),(.02,(255,235,170,170,20)),(.25,(255,150,30,160,30)),(.6,(255,60,10,120,30)),(1,(60,0,0,0,0))))
        if nm=='smoke' and any(x[0]=='COLOURBRIGHT' for x in p[1]): put(p,cb((0,(34,18,48,0,90)),(.18,(40,24,58,150,40)),(.5,(46,34,60,235,20)),(1,(70,62,84,0,20))))
    lod=(120,255)
    addp(n,E('halka','tp_halka',True,[I('EMRATE',[(0,60),(.03,0)]),I('EMSPEED',0,0),I('EMLIFE',.42,0),I('EMROTATION',0,360),size((0,.8*k),(.35,8.5*k),(1,12.5*k)),col((0,(255,250,235,255)),(.3,(255,170,90,150)),(1,(150,60,255,0))),I('SELFLIT')],lod))
    few=len(D[n][1])>5     # the game holds at most 8 parts per effect
    if not few: addp(n,E('parlama','tp_yildiz',True,[I('EMRATE',[(0,60),(.03,0)]),I('EMSPEED',0,0),I('EMLIFE',.16,0),I('EMROTATION',0,360),size((0,5*k),(.3,11*k),(1,3*k)),col((0,(255,255,255,255)),(.5,(255,215,150,220)),(1,(210,120,255,0))),I('SELFLIT')],lod))
    addp(n,E('kivilcim','sphere',True,[I('EMRATE',[(0,1300),(.03,0)]),I('EMANGLE',0,78),I('EMDIR',0,0,1),I('EMSPEED',15*k**.6,8*k**.6),I('EMLIFE',1.25,.5),I('FORCE',0,0,-17),I('FRICTION',.965),size((0,.16*k**.5),(1,.05*k**.5)),col((0,(255,250,220,255)),(.35,(255,190,70,255)),(.75,(255,60,140,190)),(1,(120,30,255,0))),I('TRAIL',7,0),I('SELFLIT')],(60,110)))
    if not few: addp(n,E('kor','sphere',True,[I('EMRATE',[(0,0),(.12,0),(.13,26),(1.0,0)]),I('EMSIZE',1.6*k,0,0,0,0,0,1.2*k),I('EMANGLE',0,40),I('EMDIR',0,0,1),I('EMSPEED',2.2*k**.5,1.2),I('EMLIFE',1.5,.5),I('WIND',4),I('FORCE',0,0,2.2),size((0,.05),(.5,.07),(1,.02)),col((0,(255,220,120,0)),(.1,(255,180,60,255)),(.7,(255,80,30,190)),(1,(160,20,60,0))),I('SELFLIT')],(40,70)))
# ---- at the muzzle
g=D['gunflash'][1]; end=g[-1][2]; lod2=(18,40)
g[:]=[E('yildiz','tp_yildiz',True,[I('EMRATE',[(0,120),(.03,0)]),I('EMSPEED',.6,0),I('EMDIR',0,1,0),I('EMANGLE',0,4),I('EMLIFE',.05,.01),I('EMROTATION',0,360),size((0,.12),(.4,.34),(1,.05)),col((0,(255,255,255,235)),(1,(190,110,255,0))),I('SELFLIT')],lod2),
 E('cizik','sphere',True,[I('EMRATE',[(0,380),(.035,0)]),I('EMSPEED',9,5),I('EMDIR',0,1,0),I('EMANGLE',4,26),I('EMLIFE',.16,.07),I('FORCE',0,0,-7),size((0,.030),(1,.010)),col((0,(255,250,220,255)),(.5,(255,190,90,220)),(1,(200,70,255,0))),I('TRAIL',5,0),I('SELFLIT')],lod2)]
mid=re.match(r'(LODSTART: \S+\r\nLODEND: \S+\r\n)(.*)\Z',end,re.S).group(2); midE=re.match(r'(LODSTART: \S+\r\nLODEND: \S+\r\n)(.*)\Z',D['explosion_medium'][1][0][2],re.S).group(2); g[0][2]+=midE; g[1][2]+=mid; D['gunflash'][0]=D['gunflash'][0].replace('CULLDIST: 20.000','CULLDIST: 40.000')
p=D['gunsmoke'][1][0]; put(p,I('EMRATE',[(0,70),(.16,0)])); put(p,I('EMLIFE',1.15,.35)); put(p,I('EMSPEED',1.0,.45)); put(p,col((0,(255,250,255,0)),(.06,(240,232,255,70)),(.4,(214,206,236,38)),(1,(196,190,220,0)))); put(p,size((0,.05),(.25,.24),(1,.60))); p[2]=p[2].replace('LODSTART: 5.000','LODSTART: 14.000').replace('LODEND: 10.000','LODEND: 26.000'); D['gunsmoke'][0]=D['gunsmoke'][0].replace('CULLDIST: 10.000','CULLDIST: 26.000')
# ---- particles that the game's own code throws
p=D['prt_blood'][1][0]; tex(p,'tp_kan'); put(p,I('SPRITERECT',[(0,.95),(1,.70)],[(0,-.95),(1,-.70)],[(0,.48),(1,.62)],[(0,-.48),(1,-.62)])); put(p,I('SIZE',[(0,.07),(.25,.15),(1,.22)],[(0,.07),(.25,.15),(1,.22)],0,0)); put(p,col((0,(255,255,255,255)),(.65,(225,225,225,235)),(1,(190,190,190,0)))); put(p,I('FORCE',0,0,-11))
p=D['prt_spark'][1][0]; put(p,col((0,(255,255,245,255)),(.25,(255,214,110,255)),(.6,(255,120,60,210)),(.85,(225,50,170,170)),(1,(120,30,255,0)))); put(p,I('SIZE',[(0,.085),(1,.03)],[(0,.028),(1,.016)],0,0)); put(p,I('TRAIL',8,0)); put(p,I('FORCE',0,0,-12))
p=D['prt_gunshell'][1][0]; put(p,I('SIZE',.125,.125,0,0)); put(p,col((0,(255,255,255,255)))); put(p,I('GROUNDCOLLIDE',.86,.80,24))
# ---- tools
def recol(s,nm,fn):
    for p in D[s][1]:
        if nm is None or re.search(r'NAME: (.+)\r',p[0]).group(1)==nm:
            for x in p[1]:
                if x[0] in('COLOUR','COLOURBRIGHT'):
                    n=len(x[2][0][2]); 
                    for i in range(n):
                        v=[float(x[2][c][2][min(i,len(x[2][c][2])-1)][1]) for c in range(4)]; w=fn(float(x[2][0][2][i][0]),v)
                        for c in range(4):
                            if len(x[2][c][2])==n: x[2][c][2][i]=(x[2][c][2][i][0],f(w[c]))
recol('flamethrower','flameyflames',lambda a,v:(90,150,255,v[3]) if a<.02 else (v[0],v[1]*.92,v[2],min(255,v[3]*1.15))); recol('spraycan',None,lambda a,v:(255,60+150*a,170+85*a,min(255,v[3]*1.6))); recol('teargas',None,lambda a,v:(222,240,128,v[3])); recol('teargasAD',None,lambda a,v:(222,240,128,v[3])); recol('extinguisher',None,lambda a,v:(250,252,255,min(255,v[3]*1.25))); recol('molotov_flame',None,lambda a,v:v)
# ---- jet pack: the game sets the effect's clock to 0 while idling and to 1 under thrust, so every rate, speed and size below runs from idle to thrust
J_=D['jetpack'][1]; jend=re.match(r'(LODSTART: \S+\r\nLODEND: \S+\r\n)(.*)\Z',J_[-1][2],re.S).group(2); jhaze=J_[0]; DN=('EMDIR',0,0,-1); jl=(26,60); K_=lambda a,b:[(0,a),(.35,a+(b-a)*.35),(1,b)]
J_[:]=[jhaze,
 E('cekirdek','sphere',True,[I('EMRATE',K_(46,135)),I('EMSPEED',K_(1.0,3.0),K_(.15,.4)),I(*DN),I('EMANGLE',0,2),I('EMLIFE',K_(.10,.12),.02),I('EMROTATION',0,360),size((0,.060),(.4,.066),(1,.02)),col((0,(190,245,255,170)),(.45,(90,200,255,150)),(1,(90,70,255,0))),I('SELFLIT')],jl),
 E('mor_alev','cloudmasked',True,[I('EMRATE',K_(12,64)),I('EMSPEED',K_(.9,4.4),K_(.3,.9)),I(*DN),I('EMANGLE',0,K_(5,6)),I('EMLIFE',K_(.17,.25),.04),I('EMROTATION',0,360),I('ROTSPEED',60,300,60,300),size((0,.055),(.35,.105),(1,.17)),col((0,(120,180,255,60)),(.2,(150,70,255,96)),(.6,(215,45,190,84)),(1,(130,20,120,0))),I('SELFLIT')],jl),
 E('altin_alev','cloudmasked',True,[I('EMRATE',[(0,0),(.3,5),(1,46)]),I('EMSPEED',K_(1.0,4.4),K_(.3,1.2)),I(*DN),I('EMANGLE',0,10),I('EMLIFE',.36,.08),I('EMROTATION',0,360),I('ROTSPEED',60,300,60,300),size((0,.05),(.4,.15),(1,.29)),col((0,(255,200,120,0)),(.38,(255,170,60,20)),(.58,(255,150,45,92)),(.8,(255,80,30,66)),(1,(120,20,60,0))),I('SELFLIT')],jl),
 E('kivilcim','sphere',True,[I('EMRATE',[(0,0),(.4,3),(1,30)]),I('EMSPEED',5.2,2.2),I(*DN),I('EMANGLE',3,20),I('EMLIFE',.46,.18),I('FORCE',0,0,-6),size((0,.030),(1,.010)),col((0,(255,250,225,255)),(.4,(255,195,90,235)),(1,(210,60,220,0))),I('TRAIL',5,0),I('SELFLIT')],(16,34)),
 E('duman','cloudmasked',False,[I('EMRATE',K_(3,14)),I('EMSPEED',K_(.8,3.0),.5),I(*DN),I('EMANGLE',0,14),I('EMLIFE',1.0,.25),I('EMROTATION',0,360),I('ROTSPEED',10,60,10,60),I('FRICTION',.955),size((0,.08),(.3,.30),(1,.85)),col((0,(120,100,150,0)),(.28,(150,135,175,30)),(1,(175,165,190,0)))],(20,45))]
for q_ in J_[:-1]: q_[2]=re.match(r'(LODSTART: \S+\r\nLODEND: \S+\r\n)',q_[2]).group(1)+midE
J_[-1][2]+=jend; D['jetpack'][0]=D['jetpack'][0].replace('CULLDIST: 35.000','CULLDIST: 60.000')
for n_,x_ in D.items(): assert len(x_[1])<=8,(n_,len(x_[1]))
o=''.join(q if isinstance(q,str) else ssys(q) for q in Q); open(H+'/kur/fx/effects.fxp','wb').write(o.encode('latin1'))
# read my own file again: same grammar, every count right
R=re.split(r'(?=FX_SYSTEM_DATA:)',o); ok=all(ssys(psys(s))==s for s in R[1:]); T=set(re.findall(r'TEXTURE\d?: (\S+)',o))-{'NULL'}; import sys; sys.path[:0]=['CALISMA']; from txdlib import textures; have={x['name'].lower() for x in textures(open(H+'/kur/fx/effectsPC.txd','rb').read())}
print('my file reads back:',ok,'size',len(t),'->',len(o),'textures missing:',[x for x in T if x.lower() not in have]); print(o[o.find('NAME: gunflash')-5:][:1500])
