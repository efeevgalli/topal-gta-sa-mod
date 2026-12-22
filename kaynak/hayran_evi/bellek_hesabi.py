"""how much of the game's loading memory is needed at a place: every model and picture file within its drawing distance"""
import os,struct,re,math,sys
G='D:/SteamLibrary/steamapps/common/Grand Theft Auto San Andreas/'; M=G+'modloader/'; O={}; DATA={}
for a in('models/gta3.img','models/gta_int.img'):
    f=open(G+a,'rb'); f.read(4); n=struct.unpack('<I',f.read(4))[0]; T=[struct.unpack('<IHH24s',f.read(32)) for _ in range(n)]
    for o,s,s2,nm in T:
        k=nm.split(b'\0')[0].decode('latin1').lower(); O.setdefault(k,s*2048)
        if k.endswith('.ipl'): f.seek(o*2048); DATA[k]=f.read(s*2048)
NEW=dict(O); own={}
for r,_,L in os.walk(M):
    if 'player.img' in r or '.data' in r: continue
    for x in L:
        own[x.lower()]=os.path.join(r,x)
        if x.lower()[-4:] in('.dff','.txd'): NEW[x.lower()]=(os.path.getsize(os.path.join(r,x))+2047)//2048*2048
rd=lambda p:open(own.get(os.path.basename(p).lower(),G+p),encoding='latin1').read()
IDE={}; par={}; ides=[];ipls=[]
for dat in('data/default.dat','data/gta.dat'):
    for l in rd(dat).splitlines():
        w=l.split()
        if len(w)>1 and w[0]=='IDE': ides.append(w[1].replace('\\','/'))
        if len(w)>1 and w[0]=='IPL': ipls.append(w[1].replace('\\','/'))
have={os.path.basename(x).lower() for x in ides}; ides+=[p for n,p in own.items() if n.endswith('.ide') and n not in have]; hp={os.path.basename(x).lower() for x in ipls}; ipls+=[p for n,p in own.items() if n.endswith('.ipl') and n not in hp and '/data/' in p.replace('\\','/')]
opn=lambda p:rd(p) if not os.path.isabs(p) and ':' not in p else open(p,encoding='latin1').read()
for p in ides:
    sec=''
    for l in opn(p).splitlines():
        l=l.split('#')[0].strip()
        if not l: continue
        if re.fullmatch(r'[a-z0-9]+',l): sec=l; continue
        w=[x.strip() for x in l.split(',')]
        if sec in('objs','tobj','anim') and len(w)>=5:
            d=[float(x) for x in (w[4:5] if sec=='anim' else w[3:4] if len(w)<=5 or sec=='tobj' and len(w)<=7 else w[4:5])]; IDE[int(w[0])]=(w[1].lower(),w[2].lower(),d[0])
        if sec=='txdp' and len(w)>=2: par[w[0].lower()]=w[1].lower()
I=[]
for p in ipls:
    sec=''
    try: t=opn(p)
    except (FileNotFoundError,UnicodeDecodeError): continue
    for l in t.splitlines():
        l=l.split('#')[0].strip()
        if re.fullmatch(r'[a-z]+',l): sec=l; continue
        w=[x.strip() for x in l.split(',')]
        if sec=='inst' and len(w)>=10: I.append((int(w[0]),int(w[2])&255,float(w[3]),float(w[4]),float(w[5])))
for k,b in DATA.items():
    b=open(own[k],'rb').read() if k in own else b
    if b[:4]!=b'bnry': continue
    n=struct.unpack_from('<I',b,4)[0]; o=struct.unpack_from('<I',b,0x1C)[0]
    for i in range(n): x,y,z,a,bb,c,d,m,ar,lod=struct.unpack_from('<7f3i',b,o+40*i); I.append((m,ar&255,x,y,z))
def need(x,y,mul,S,extra=()):
    F=set(extra)
    for m,ar,a,b,c in I:
        if m not in IDE or ar not in(0,13): continue
        n,t,d=IDE[m]; D=min(d*mul,300*mul if d>300 else d*mul)+60          # models are asked for a little before they are seen
        if (a-x)**2+(b-y)**2<D*D: F.add(n+'.dff'); F.add(t+'.txd'); 
    q=set()
    for f in list(F):
        k=f[:-4]
        while f.endswith('.txd') and k in par: k=par[k]; q.add(k+'.txd')
    F|=q; return sum(S.get(f,0) for f in F)/2**20,F
print('objects',len(I),'kinds',len(IDE),'parents',len(par))
veh=[l.split(',')[1].strip().lower() for l in rd('data/vehicles.ide').splitlines() if re.match(r'\s*\d+\s*,',l)]; peds=[l.split(',')[1].strip().lower() for l in rd('data/peds.ide').splitlines() if re.match(r'\s*\d+\s*,',l)]
av=lambda L,S,k:sorted((S.get(n+'.dff',0)+S.get(n+'.txd',0))/2**20 for n in L)[-k:]
for t,S in(('old',O),('new',NEW)): print(t,'22 cars on average %.1f MB, 22 biggest %.1f | 12 people %.1f MB, 12 biggest %.1f'%(22*sum(av(veh,S,999))/len(veh),sum(av(veh,S,22)),12*sum(av(peds,S,999))/len(peds),sum(av(peds,S,12))))
P=[('Grove Street',2490,-1668),('Idlewood',2070,-1700),('Ganton-Ammu',2400,-1980),('LS downtown',1480,-1650),('Vinewood',1000,-1130),('SF garage',-2030,150),('SF downtown',-1800,900),('LV strip',2060,1500),('LV Fremont',2200,1900),('Country',-200,1100),('Las Barrancas',-800,1500)]
tm=[f for f in NEW if f.startswith(('tmh_','tfg_')) ]+['topalsok.txd']
for mul in(1.,1.8):
    for n,x,y in P: a,_=need(x,y,mul,O); b,F=need(x,y,mul,NEW,tm if n=='Grove Street' else ()); print('view x%.1f %-15s map needs: old %6.1f MB  now %6.1f MB   files %d'%(mul,n,a,b,len(F)))
