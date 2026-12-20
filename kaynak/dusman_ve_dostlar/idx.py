"""Index of the whole map: textures per txd, object definitions, placed instances (text + binary ipl), textures used by every model."""
import sys,struct,re,pickle,os,warnings; warnings.filterwarnings('ignore'); sys.path[:0]=['..','../ui']; from concurrent.futures import ProcessPoolExecutor
G='D:/SteamLibrary/steamapps/common/Grand Theft Auto San Andreas'
def toc():
    f=open(G+'/models/gta3.img','rb'); n=struct.unpack('<4sI',f.read(8))[1]; d=f.read(32*n); D={}
    for i in range(n): a,s,_,nm=struct.unpack_from('<IHH24s',d,32*i); D.setdefault(nm.split(b'\0')[0].decode('latin1').lower(),(a*2048,s*2048))
    return D
def rd(k,T=None):
    T=T or toc(); a,s=T[k]; f=open(G+'/models/gta3.img','rb'); f.seek(a); return f.read(s)
def work(ks):
    from txdlib import textures; T=toc(); f=open(G+'/models/gta3.img','rb'); tx={}; md={}
    for k in ks:
        f.seek(T[k][0]); b=f.read(T[k][1])
        if k.endswith('.txd'):
            try: tx[k[:-4]]=[(t['name'],t['w'],t['h'],t['cc']) for t in textures(b)]
            except Exception as e: print(k,e)
        else: md[k[:-4]]=b
    import common as C; o={}
    for k,b in md.items():
        try:
            fr,P=C.dff(b); V=[p['V'] for _,p in P]; u=set()
            for _,p in P:
                use=set(p['mat'].tolist()); u|={m[1].lower() for i,m in enumerate(p['mats']) if i in use}
            import numpy as np; A=np.concatenate(V); o[k]=(sorted(u),A.min(0).tolist(),A.max(0).tolist(),sum(len(p['tri']) for _,p in P))
        except Exception as e: o[k]=([],None,None,repr(e)[:60])
    return tx,o
if __name__=='__main__':
    T=toc(); K=[k for k in T if k.endswith(('.txd','.dff'))]; TX={}; MD={}
    with ProcessPoolExecutor(8) as ex:
        for a,b in ex.map(work,[K[i::24] for i in range(24)]): TX.update(a); MD.update(b)
    ide={}; par={}; L=open(G+'/data/gta.dat',encoding='latin1').read().splitlines()+open(G+'/data/default.dat',encoding='latin1').read().splitlines()
    for l in L:
        m=re.match(r'\s*IDE\s+(\S+)',l,re.I)
        if not m: continue
        sec=''
        for r in open(G+'/'+m[1].replace('\\','/'),encoding='latin1'):
            r=r.split('#')[0].strip()
            if not r: continue
            if ',' not in r: sec=r.lower(); continue
            q=[x.strip() for x in r.split(',')]
            if sec in('objs','tobj','anim'): ide[int(q[0])]=(q[1].lower(),q[2].lower(),float(q[4] if sec=='anim' else q[3]),os.path.basename(m[1]).lower(),sec)
            elif sec=='txdp': par[q[0].lower()]=q[1].lower()
    I=[]
    for l in L:
        m=re.match(r'\s*IPL\s+(\S+)',l,re.I)
        if not m or not m[1].lower().endswith('.ipl'): continue
        sec=''
        for r in open(G+'/'+m[1].replace('\\','/'),encoding='latin1'):
            r=r.split('#')[0].strip()
            if ',' not in r: sec=r.lower(); continue
            if sec=='inst': q=[x.strip() for x in r.split(',')]; I.append((int(q[0]),int(q[2]),*[float(x) for x in q[3:10]],os.path.basename(m[1]).lower()))
    nb=0
    for k in T:
        if k.endswith('.ipl'):
            b=rd(k,T)
            if b[:4]!=b'bnry': continue
            n,=struct.unpack_from('<I',b,4); o,=struct.unpack_from('<I',b,0x1C)
            for i in range(n): x=struct.unpack_from('<7f3i',b,o+40*i); I.append((x[7],x[8]&255,*x[:7],k)); nb+=1
    pickle.dump(dict(tx=TX,md=MD,ide=ide,par=par,inst=I),open('idx.pkl','wb')); print(len(TX),'txd',len(MD),'dff',len(ide),'ide',len(I),'inst',nb,'binary',sum(1 for v in MD.values() if v[1] is None),'bad dff')
