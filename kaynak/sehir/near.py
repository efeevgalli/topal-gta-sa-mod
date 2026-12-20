import pickle,numpy as np,collections,re,sys; sys.path.insert(0,'..'); from txdlib import textures,decode; from idx import toc,rd; from PIL import Image,ImageDraw
D=pickle.load(open('idx.pkl','rb')); M=[m for m in pickle.load(open('scm.pkl','rb')) if 11<=m[0]<=112 and m[0]!=35 and len(m[3])]
I=[r for r in D['inst'] if r[0] in D['ide'] and r[1]%256 in(0,13)]; P=np.array([r[2:5] for r in I]); sc=np.zeros(len(I),int); who=[[] for _ in I]
for i,nm,t,Q in M:
    u=np.unique(np.round(Q[:,:2]/8),axis=0)*8; d=np.full(len(I),1e9)
    for k in range(0,len(u),64): d=np.minimum(d,np.sqrt(((P[:,None,:2]-u[None,k:k+64])**2).sum(2)).min(1))
    h=d<90; sc+=h
    for j in np.flatnonzero(h): who[j].append(i)
T=collections.defaultdict(lambda:[set(),set(),0,None])
for j,r in enumerate(I):
    m,tx,*_=D['ide'][r[0]]
    if 'lod' in m or m not in D['md'] or not sc[j]: continue
    for n in D['md'][m][0]:
        e=T[(n,tx)]; e[0]|=set(who[j]); e[1].add((m,j)); 
E={}
for (n,tx),(a,b,_,_) in T.items():
    q=E.setdefault(n,[set(),[],set()]); q[0]|=a; q[1]+=b; q[2].add(tx)
pickle.dump((dict(E),sc,who,I),open('near.pkl','wb'))
SK=re.compile(r'grass|road|pave|conc|tar1|kerb|grnd|dirt|sand|rock|roof|tree|leaf|bark|cardboard|metal|chain|fence|wood|brick|stairs|gravel|mud|floor|ceil|window|curb|pole|wire|glass|water|crate|plant|palm|bush|hedge|rail|beam|pipe|tyre|asph|lod$|^sw_|carpet|tile|girder|corr|stucco|hiwa|lane|snpd|sidewalk|trunk|sky|cloud|planks|bigf|desert|weed|shadow|alpha$|plaster|concrete',re.I)
K=sorted([n for n in E if not SK.search(n)],key=lambda n:-len(E[n][0])); print(len(E),'textures near missions,',len(K),'after the name filter')
par=D['par']; tc=toc(); cache={}
def pic(n):
    for tx in sorted(E[n][2]):
        x=tx
        while x:
            if x+'.txd' in tc:
                if x not in cache: b=rd(x+'.txd',tc); cache[x]=(b,{t['name'].lower():t for t in textures(b)})
                b,L=cache[x]
                if n in L: return decode(b,L[n]).convert('RGBA'),x
            x=par.get(x)
    return None,None
W,H_=20,11; out=[]
for n in K:
    im,x=pic(n)
    if im is None or min(im.size)<32: continue
    out.append((n,im,x))
print(len(out),'shown'); pickle.dump([(n,x) for n,_,x in out],open('cand.pkl','wb'))
for s in range(0,len(out),W*H_):
    o=Image.new('RGB',(W*96,H_*106),(120,60,120)); d=ImageDraw.Draw(o)
    for k,(n,im,x) in enumerate(out[s:s+W*H_]):
        w,h=im.size; f=94/max(w,h); t=im.resize((max(1,int(w*f)),max(1,int(h*f)))); X,Y=k%W*96,k//W*106; o.paste(t,(X,Y),t); d.text((X+1,Y+95),f'{s+k} {n[:12]}',fill=(255,255,255))
    o.save(f'c{s//(W*H_)}.png')
