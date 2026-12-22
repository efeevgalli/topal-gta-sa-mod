# -*- coding: utf-8 -*-
"""writes the mod folder of the new house and reads everything back"""
import sys,os,json,pickle,shutil,re; _s=open('../evf/pack.py',encoding='utf8').read(); exec(_s[:_s.index("if __name__=='__main__'")].replace("z=np.load('final.npz'); K=[str(k).split('|') for k in z['keys']]","").replace("sys.path","sys.path"))
import sahne as SA; from sahne import YER,rot,IDE; from kes import *
from kes import SAN; LI=0xCC
OUT='paket/Topal CJ Evi/'; shutil.rmtree(OUT,ignore_errors=True); os.makedirs(OUT+'data/maps/topal'); os.makedirs(OUT+'stream')
AT=np.array([2494.5,-1700.,14.]); PL=Image.open('tx/cje_renk.png').convert('RGB')
def load(n): z=np.load(n+'_son.npz'); K=[str(k).split('|') for k in z['keys']]; return z,K
def parts(z,K,m,at,R=np.eye(3),order='0415 3'):
    L=[]
    for i,(a,t,k) in sorted(enumerate(K),key=lambda x:x[1][2]=='3'):
        if a!=m: continue
        P=(z[f'P{i}']-at)@R; C=np.concatenate([z[f'D{i}'],z[f'N{i}'][...,:3]],2); L.append((t,P,z[f'U{i}'],C))
    return L
# pack.dff knows one set of colours; here day and night differ
src=_s[_s.index('def dff('):_s.index('def txd(')]
src=src.replace("C.reshape(-1,4)],1)","C.reshape(-1,7)],1)").replace("ck(0x253F2F9,struct.pack('<I',1)+col.tobytes())","ck(0x253F2F9,struct.pack('<I',1)+np.c_[A[:,9:12].round().astype('u1'),col[:,3]].astype('u1').tobytes())").replace("material(t) for t in texs","(material(t) if t and t[0]!='#' else blank(t)) for t in texs").replace("(0x40 if 0 else 0)","(0x40 if parts[0][0][:1]=='#' else 0)"); blank=lambda t:ck(7,ck(1,struct.pack('<I4BIIfff',0,*([int(v) for v in t[1:].split(',')] if t else (255,255,255)),255,0x1AF7A63C,0,1.,0.,1.))+ck(3,b'')); exec(src)
FILES={}; INFO={}
def put(n,L,sub='stream/'):
    b,bd,nv,nt,tx=dff(n,L); open(OUT+sub+n+'.dff','wb').write(b); INFO[n]=(nv,nt,len(b)); FILES[n]=[t for t in tx if t and t[0]!='#']; return bd
z,K=load('ev'); BD={}
for m,n in(('ev','tcj_ev'),('evcam','tcj_cam'),('evlod','tcj_lod')): BD[n]=put(n,parts(z,K,m,AT))
def hidden(n): T=np.array([[(0,0,-6.),(.1,0,-6.),(0,.1,-6.)]]); put(n,[('',T,np.zeros((1,3,2)),np.zeros((1,3,7)))])
hidden('tcj_bos'); PUT={a[2]:a for a in YER if a[0].lower() in('lae2_stream0.ipl','int_la_stream1.ipl','lae2.ipl') or 1}
for i in(17697,17768,17925,17950,17952): hidden(IDE[i][0])
a=[a for a in YER if a[2]==17951][0]; L=[]
for t,P,U,C in parts(z,K,'kapi',np.array(a[4]),rot(a[5])):       # garage door: colours only, no picture needed
    px=np.array([PL.getpixel((int(T[0][0]*PL.width)%PL.width,int(T[0][1]*PL.height)%PL.height)) for T in U])
    for c in np.unique(px,axis=0): k=(px==c).all(1); L.append(('#%d,%d,%d'%tuple(c),P[k],np.zeros_like(U[k]),C[k]))
put(IDE[17951][0],L)
zi,Ki=load('icev'); NM={14476:'kabuk',14471:'mutk',14472:'mutf',14477:'esya',14490:'koltuk',14491:'kanepe',14489:'resim'}; TXD={}
for i,m in NM.items(): a=[a for a in YER if a[2]==i][0]; n=IDE[i][0]; put(n,parts(zi,Ki,m,np.array(a[4]),rot(a[5]))); t=IDE[i][1]; TXD.setdefault(t,[]).extend(x for x in FILES[n] if x not in TXD.get(t,[]))
hidden(IDE[14478][0]); TXD['topalcj']=sorted({t for n in('tcj_ev','tcj_cam','tcj_lod') for t in FILES[n]})
for t,u in TXD.items(): open(OUT+'stream/'+t+'.txd','wb').write(txd(u))
# ---- collision
def colm(name,mid,V,F,boxes,bounds=None,pad=0):
    """COL2 with boxes and faces; V in metres"""
    Q=np.round(np.asarray(V)*128).astype('i4') if len(V) else np.zeros((0,3),'i4'); assert abs(Q).max(initial=0)<32767
    if bounds is None: p=[Q/128.] if len(Q) else []; p+=[np.array([b[0],b[1]]) for b in boxes]; p=np.concatenate(p); lo,hi=p.min(0),p.max(0); c=(lo+hi)/2; bounds=(lo,hi,c,float(np.linalg.norm(hi-c)))
    lo,hi,c,r=bounds; h=name.encode().ljust(22,b'\0')+struct.pack('<H',mid)+struct.pack('<10f',*lo,*hi,*c,r); nb,nf=len(boxes),len(F); ob=104; ov=ob+28*nb; vb=Q.astype('<i2').tobytes(); vb+=b'\0'*(-len(vb)%4); of=ov+len(vb)
    h+=struct.pack('<HHHBBIIIIIII',0,nb,nf,0,0,2 if nb or nf else 0,0,ob if nb else 0,0,ov if nf else 0,of if nf else 0,0)
    for a,b,s in boxes: h+=struct.pack('<6f4B',*a,*b,s,0,0x6F,0)
    if nf: h+=vb+b''.join(struct.pack('<HHHBB',*f) for f in F)
    h+=b'\0'*(-len(h)%4); return b'COL2'+struct.pack('<I',len(h))+h
def mesh(T,ma,li):
    q=np.round(np.asarray(T).reshape(-1,3)*128).astype('i4'); u,inv=np.unique(q,axis=0,return_inverse=True); inv=inv.ravel().reshape(-1,3); F=[(*t,int(m),int(l)) for t,m,l in zip(inv,ma,li) if len(set(t))==3 and np.abs(np.cross(u[t[1]]-u[t[0]],u[t[2]]-u[t[0]])).max()>0]; return u/128.,F
J=json.load(open('evcol.json')); T=[]; ma=[]
for p,s in J['face']:
    p=np.array(p)-AT
    for t in((0,1,2),(0,2,3)):
        if np.linalg.norm(np.cross(p[t[1]]-p[t[0]],p[t[2]]-p[t[0]]))>1e-4: T.append(p[list(t)]); ma.append(s)
V,F=mesh(T,ma,[0x6F]*len(T)); BX=[(np.array(a)-AT,np.array(b)-AT,s) for a,b,s in J['box']]; assert all((b>a).all() for a,b,_ in BX)
ID=dict(tcj_ev=18811,tcj_cam=18812,tcj_lod=18813,tcj_bos=18814); cl=colm('tcj_ev',18811,V,F,BX)+col('tcj_cam',18812,BD['tcj_cam'])+col('tcj_lod',18813,BD['tcj_lod'])+col('tcj_bos',18814,((0,0,-6),(.1,.1,-6),(0,0,-6),.2)); open(OUT+'stream/topalcj.col','wb').write(cl+b'\0'*(-len(cl)%2048))
def redo(fn,ch):
    b=rd(fn); o=0; out=b''; done=[]
    while b[o:o+3]==b'COL':
        n=struct.unpack_from('<I',b,o+4)[0]+8; e=b[o:o+n]; c=colr.read(e)[0]; k=c['name'].lower()
        if k in ch: e=ch[k](c); done.append(k)
        out+=e; o+=n
    assert sorted(done)==sorted(ch),(done,list(ch)); out+=b'\0'*(-len(out)%2048); assert len(out)<=len(b)+200000; open(OUT+'stream/'+fn,'wb').write(out); print(fn,len(b),'->',len(out),done)
bare=lambda c:colm(c['name'],c['id'],[],[],[],(c['lo'],c['hi'],c['c'],c['r']))
redo('lae2_4.col',{'carlshou1_lae2':bare,'cjsaveg':bare,'carls_faux':bare})
def room(mid):
    def f(c):
        a=[a for a in YER if a[2]==mid][0]; R=rot(a[5]); P=np.array(a[4]); T=(c['V']@R.T+P)[np.array([x[:3] for x in c['F']])]; m=np.array([x[3] for x in c['F']]); print(c['name'],'faces',len(T),end=' '); lo=((GEC[0][0],GEC[0][1],1013.80),GEC[1])
        for q in(lo,SRV): T,t=cut(T,q); m=m[t]
        if mid==14476:
            for x0,x1,y0,y1,z0,z1 in((2490.9,2494.05,-1693.97,-1693.68,1013.9,1016.9),(2490.22,2490.55,-1704.35,-1700.9,1017.5,1020.8)): k=~((T[...,0]>x0)&(T[...,0]<x1)&(T[...,1]>y0)&(T[...,1]<y1)&(T[...,2]>z0)&(T[...,2]<z1)).all(1); print('window',int((~k).sum()),end=' '); T,m=T[k],m[k]
        T=list(T); m=list(m)
        def add4(p,s=0): p=np.array(p,'f8'); T.extend([p[[0,1,2]],p[[0,2,3]],p[[2,1,0]],p[[3,2,0]]]); m.extend([s]*4)
        if mid==14476:
            y0,y1,F0,H,ZT=-1705.26,-1704.94,1013.75,1014.86,1016.60
            add4([(2492.0,y0-.14,H),(2494.62,y0-.14,H),(2494.62,y1+.10,H),(2492.0,y1+.10,H)]); add4([(2494.61,y0,F0),(2494.61,y1,F0),(2494.61,y1,H),(2494.61,y0,H)]); add4([(2496.98,y0,F0),(2496.98,y1,F0),(2496.98,y1,ZT),(2496.98,y0,ZT)]); add4([(2492.05,y0,ZT),(2497.,y0,ZT),(2497.,y1,ZT),(2492.05,y1,ZT)]); add4([(2492.05,y0,H),(2492.05,y1,H),(2492.05,y1,ZT),(2492.05,y0,ZT)]); add4([(2494.56,y1,H),(2494.64,y1,H),(2494.64,y1,ZT),(2494.56,y1,ZT)]); add4([(2494.56,y0,H),(2494.64,y0,H),(2494.64,y0,ZT),(2494.56,y0,ZT)]); add4([(2494.5,y0-.05,F0),(2497.05,y0-.05,F0),(2497.05,y1+.1,F0),(2494.5,y1+.1,F0)])
        T=(np.array(T)-P)@R; V,F=mesh(T,m,[LI]*len(T)); print('->',len(F)); return colm(c['name'],c['id'],V,F,[],(np.minimum(c['lo'],V.min(0)),np.maximum(c['hi'],V.max(0)),c['c'],c['r']+.2))
    return f
def turned(at,deg,b): x0,x1,y0,y1,z0,z1=b; r=np.radians(deg); R=np.array([[np.cos(r),-np.sin(r)],[np.sin(r),np.cos(r)]]); q=np.array([(x0,y0),(x1,y0),(x1,y1),(x0,y1)])@R.T+np.array(at[:2]); return np.array([(*p,1013.75+z) for z in(z0,z1) for p in q])
MOB=[((2491.10,-1694.43),45,(-.62,.62,-.22,.22,0,1.27)),((0,0),0,(2497.42,2498.40,-1697.85,-1695.22,0,.93)),((2492.675,-1703.03),6,(-1.14,1.14,-.66,.66,0,.82)),((2497.65,-1704.35),0,(-.22,.22,-.22,.22,0,1.3)),((2493.05,-1712.02),0,(-.22,.22,-.22,.22,0,1.2))]+[((x,y),a,(-.23,.23,-.25,.24,0,.90)) for x,y,a in SAN]
def esya(c):
    a=[a for a in YER if a[2]==14477][0]; R=rot(a[5]); P=np.array(a[4]); T=[]
    W=(c['V']@R.T+P)[np.array([x[:3] for x in c['F']])]; q=np.round(W.reshape(-1,3),2); _,i=np.unique(q,axis=0,return_inverse=True); i=i.ravel().reshape(-1,3); p=list(range(i.max()+1))
    def f(x):
        while p[x]!=x: x=p[x]
        return x
    for u,v,w in i: p[f(u)]=f(v); p[f(v)]=f(w)
    r=np.array([f(x) for x in i[:,0]]); KEEP=[t for k in np.unique(r) if (r==k).sum()==22 for t in W[r==k]]; assert len(KEEP)==66; T+=KEEP      # sofa and both armchairs stay
    for at,d,b in MOB+[((2493.115,-1697.22),5,(-.56,.56,-.98,.98,0,.53))]:
        q=turned(at,d,b)
        for f in((0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)): T+=[q[[f[0],f[1],f[2]]],q[[f[0],f[2],f[3]]]]
    T=(np.array(T)-P)@R; V,F=mesh(T,[0]*len(T),[LI]*len(T)); print(c['name'],len(c['F']),'->',len(F)); return colm(c['name'],c['id'],V,F,[],(np.minimum(c['lo'],V.min(0)),np.maximum(c['hi'],V.max(0)),c['c'],c['r']+.2))
redo('int_la_2.col',{'carlscrap':room(14476),'carls_moms_kit2':room(14471),'carlsbits':esya})
def ipl(fn,ch):
    b=bytearray(rd(fn)); o=struct.unpack_from('<I',b,28)[0]
    for i,(old,new) in ch.items(): p=o+40*i+28; assert struct.unpack_from('<I',b,p)[0]==old,(fn,i); struct.pack_into('<I',b,p,new)
    open(OUT+'stream/'+fn,'wb').write(b)
ipl('lae2_stream0.ipl',{0:(1410,18814),3:(1410,18814),10:(1410,18814),11:(1498,1491)}); ipl('int_la_stream1.ipl',{35:(1498,1491)})
D=OUT+'data/maps/topal/'; open(D+'topalcj.ide','w',newline='\r\n').write(f'objs\n18811, tcj_ev, topalcj, 170, 0\n18812, tcj_cam, topalcj, 150, 4\n18813, tcj_lod, topalcj, 800, 0\n18814, tcj_bos, topalcj, 20, 0\nend\n')
x,y,h=AT; open(D+'topalcj.ipl','w',newline='\r\n').write('inst\n'+''.join(f'{i}, {n}, 0, {x:.4f}, {y:.4f}, {h:.4f}, 0, 0, 0, 1, {l}\n' for i,n,l in((18811,'tcj_ev',2),(18812,'tcj_cam',-1),(18813,'tcj_lod',-1)))+'end\n')
open(OUT+'loader.txt','w',newline='\r\n').write('IDE DATA\\MAPS\\TOPAL\\TOPALCJ.IDE\nIPL DATA\\MAPS\\TOPAL\\TOPALCJ.IPL\n')
print({k:v for k,v in INFO.items()}); print({t:len(u) for t,u in TXD.items()},'MB',round(sum(os.path.getsize(os.path.join(d,f)) for d,_,ff in os.walk(OUT) for f in ff)/1e6,1))
