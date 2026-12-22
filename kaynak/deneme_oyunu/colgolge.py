"""every shadow mesh of the game's collision files: is it closed?"""
import struct,collections,glob,re,os
R='D:/SteamLibrary/steamapps/common/Grand Theft Auto San Andreas/'
def img(p):
    f=open(p,'rb'); assert f.read(4)==b'VER2'; n=struct.unpack('<I',f.read(4))[0]; D=[struct.unpack('<IHH24s',f.read(32)) for _ in range(n)]
    for o,s,s2,nm in D:
        nm=nm.split(b'\0')[0].decode('latin1')
        if nm.lower().endswith('.col'): f.seek(o*2048); yield nm,f.read((s or s2)*2048)
def cols(b):
    i=0
    while i+8<=len(b) and b[i:i+3]==b'COL':
        v=b[i:i+4]; n=struct.unpack_from('<I',b,i+4)[0]; yield v,i,b[i:i+8+n]; i+=8+n
def golge(v,c):
    nm=c[8:30].split(b'\0')[0].decode('latin1'); mid=struct.unpack_from('<H',c,30)[0]
    if v not in (b'COL3',): return nm,mid,None,None
    # header: name 22, id 2, bounds 40, then counts
    h=32+40; ns,nb,nf,nl,_,fl,os_,ob,ol,ov,of_,op_=struct.unpack_from('<HHHBBIIIIIII',c,h)
    nsf,osv,osf=struct.unpack_from('<III',c,h+36)
    if not nsf or not fl&16: return nm,mid,None,None
    F=[struct.unpack_from('<HHH',c,osf+4+8*k) for k in range(nsf)]; m=max(max(f) for f in F)+1; V=[tuple(x/128 for x in struct.unpack_from('<hhh',c,osv+4+6*k)) for k in range(m)]; return nm,mid,F,V
S=[]
for p in ['models/gta3.img','models/gta_int.img']:
    for a,b in img(R+p):
        for v,i,c in cols(b):
            try: nm,mid,F,V=golge(v,c)
            except struct.error as e: print('cannot read',a,i,e); continue
            if F: S.append((nm,a,F,V))
for p in glob.glob(R+'models/coll/*.col'):
    for v,i,c in cols(open(p,'rb').read()):
        nm,mid,F,V=golge(v,c)
        if F: S.append((nm,os.path.basename(p),F,V))
if __name__=='__main__':
    ids={}
    for p in glob.glob(R+'data/**/*.ide',recursive=True):
        for l in open(p,encoding='latin1'):
            m=re.match(r'\s*(\d+)\s*,\s*([^,\s]+)\s*,',l)
            if m: ids.setdefault(m[2].lower(),int(m[1]))
    import math; out=[]
    for nm,a,F,V in S:
        E=collections.Counter(); 
        for f in F:
            for x,y in ((0,1),(1,2),(2,0)): E[(V[f[x]],V[f[y]])]+=1
        op=[(k,n-E[(k[1],k[0])]) for k,n in E.items() if n>E[(k[1],k[0])]]; mul=[k for k,n in E.items() if n>1]; long_=[k for k in E if math.dist(*k)>8]
        sz=[max(v[i] for v in V)-min(v[i] for v in V) for i in range(3)]; out.append((nm,ids.get(nm.lower()),a,len(F),len(op),len(mul),sz))
    print(len(S),'shadow meshes;',sum(1 for o in out if o[4]),'open,',sum(1 for o in out if o[5]),'with doubled edges'); import pickle; pickle.dump((out),open('colgolge.pkl','wb'))
    print('wires:',[(o[0],o[1],o[3],o[4],o[5]) for o in out if 'wire' in o[0].lower() or 'cable' in o[0].lower()])
    print('large ones (over 25 m):'); [print('  ',o[0],o[1],o[2],'faces',o[3],'open',o[4],'doubled',o[5],[round(s,1) for s in o[6]]) for o in sorted(out,key=lambda o:-max(o[6])) if max(o[6])>25]
