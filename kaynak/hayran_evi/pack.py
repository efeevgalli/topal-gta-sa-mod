# -*- coding: utf-8 -*-
"""writes the game files: models (dff), pictures (txd), collision (col), object list (ide), placement (ipl)"""
import struct,os,sys,json,io,contextlib,numpy as np
from rw import *
from PIL import Image
import colr
with contextlib.redirect_stdout(io.StringIO()): from txdlib import enc,decode,textures
V=0x1803FFFF; ck=lambda t,d:struct.pack('<III',t,len(d),V)+d
OUT='paket/Topal Ev/'; AREA=18; AT=(2486.,-1640.,1114.)       # where the room stands: high above the house, seen only from inside
ID=dict(oda=18801,cam=18802,heykel=18803,cark=18804,top=18805,pist1=18806,pist2=18807,tabela=18808,dolap=18809,kilit=18810); NAME={k:'tev_m_'+k for k in ID}
z=np.load('final.npz'); K=[str(k).split('|') for k in z['keys']]
pad4=lambda s:s.encode()+b'\0'*(4-len(s)%4)
def material(tx,flags=0x1106): return ck(7,ck(1,struct.pack('<I4BIIfff',0,255,255,255,255,0x1AF7A63C,1,1.,0.,1.))+ck(6,ck(1,struct.pack('<I',flags))+ck(2,pad4(tx))+ck(2,pad4(''))+ck(3,b''))+ck(3,b''))
def dff(name,parts):
    """parts: [(texture, P(n,3,3), U(n,3,2), C(n,3,4))]"""
    texs=[]; vs=[]; mt=[]
    for t,P,U,C in parts:
        if t not in texs: texs.append(t)
        n=len(P); N=np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]); a=np.linalg.norm(N,axis=1); assert (a>0).all()
        vs.append(np.concatenate([P.reshape(-1,3),U.reshape(-1,2),C.reshape(-1,4)],1)); mt+=[texs.index(t)]*n
    A=np.concatenate(vs).astype('f4'); mt=np.array(mt); q=np.c_[np.round(A[:,:3],4),np.round(A[:,3:5],4),np.round(A[:,5:]/3)]; _,ix,inv=np.unique(q,axis=0,return_index=True,return_inverse=True); inv=inv.ravel(); A=A[ix]; T=inv.reshape(-1,3)
    ok=(T[:,0]!=T[:,1])&(T[:,1]!=T[:,2])&(T[:,0]!=T[:,2]); T,mt=T[ok],mt[ok]; o=np.argsort(mt,kind='stable'); T,mt=T[o],mt[o]; nv,nt=len(A),len(T); print(name,nv); assert nv<65000,(name,nv)
    X=A[:,:3]; c=(X.min(0)+X.max(0))/2; r=float(np.linalg.norm(X-c,axis=1).max()); col=A[:,5:9].round().astype('u1'); tr=np.zeros((nt,4),'<u2'); tr[:,1],tr[:,0],tr[:,2],tr[:,3]=T[:,0],T[:,1],mt,T[:,2]
    s=struct.pack('<IIII',0x0001000E|(0x40 if 0 else 0),nt,nv,1)+col.tobytes()+A[:,3:5].astype('<f4').tobytes()+tr.tobytes()+struct.pack('<4f',*c,r)+struct.pack('<II',1,0)+X.astype('<f4').tobytes()
    bm=b''; used=0
    for k in range(len(texs)):
        t=T[mt==k]; bm+=struct.pack('<II',t.size,k)+t.astype('<u4').tobytes(); used+=t.size
    ext=ck(3,ck(0x50E,struct.pack('<III',0,len(texs),used)+bm)+ck(0x253F2FD,struct.pack('<I',0))+ck(0x253F2F9,struct.pack('<I',1)+col.tobytes()))
    geo=ck(0xF,ck(1,s)+ck(8,ck(1,struct.pack('<I',len(texs))+b'\xff'*4*len(texs))+b''.join(material(t) for t in texs))+ext)
    nm=name.encode(); fr=ck(0xE,ck(1,struct.pack('<I',1)+struct.pack('<12fiI',1,0,0,0,1,0,0,0,1,0,0,0,-1,0))+ck(3,ck(0x253F2FE,nm)))
    b=ck(0x10,ck(1,struct.pack('<III',1,0,0))+fr+ck(0x1A,ck(1,struct.pack('<I',1))+geo)+ck(0x14,ck(1,struct.pack('<IIII',0,0,5,0))+ck(3,b''))+ck(3,b''))
    return b+b'\0'*(-len(b)%2048),(X.min(0),X.max(0),c,r),nv,nt,texs
def txd(names):
    body=b''
    for n in names:
        im=Image.open(f'tx/{n}.png'); al=im.mode=='RGBA'; cc=b'DXT3' if al else b'DXT1'; raw=n in('sk_hale','sk_isin'); w,h=im.size; assert w&(w-1)==0 and h&(h-1)==0,(n,w,h); im=im.convert('RGBA' if al else 'RGB'); lv=[]
        while 1:
            q=im.resize((w,h),Image.LANCZOS) if (w,h)!=im.size else im; lv.append(q.tobytes('raw','BGRA') if raw else enc(q,cc))
            if w<=4 or h<=4: break
            w//=2; h//=2
        w,h=im.size; f=(0x300 if al else 0x200)|(0x8000 if len(lv)>1 else 0)
        st=struct.pack('<II',9,0x1106)+n.encode().ljust(32,b'\0')+b''.ljust(32,b'\0')+(struct.pack('<IIHHBBBB',0x8500,21,w,h,32,len(lv),4,1) if raw else struct.pack('<I4sHHBBBB',f,cc,w,h,16,len(lv),4,8|int(al)))+b''.join(struct.pack('<I',len(x))+x for x in lv); body+=ck(0x15,ck(1,st)+ck(3,b''))
    b=ck(0x16,ck(1,struct.pack('<HH',len(names),2))+body+ck(3,b'')); return b+b'\0'*(-len(b)%2048)
def col(name,mid,bounds,boxes=()):
    """COL2 entry with boxes only"""
    lo,hi,c,r=bounds; d=name.encode().ljust(22,b'\0')+struct.pack('<H',mid)+struct.pack('<10f',*lo,*hi,*c,r); nb=len(boxes)
    d+=struct.pack('<HHHBBIIIIIII',0,nb,0,0,0,2 if nb else 0,0,104 if nb else 0,0,0,0,0)
    for a,b,s in boxes: d+=struct.pack('<6f4B',*a,*b,s,0,0xFF,0)
    return b'COL2'+struct.pack('<I',len(d))+d
if __name__=='__main__':
    import shutil
    os.makedirs(OUT,exist_ok=True); cols=b''; UU={'topalev':[],'topalev2':[]}; TX=lambda m:'topalev2' if m in('dolap','kilit') else 'topalev'; info={}
    for m in ID:
        L=[(t,z[f'P{i}'],z[f'U{i}'],z[f'C{i}']) for i,(a,t,k) in sorted(enumerate(K),key=lambda x:x[1][2] in '23') if a==m]        # see-through parts last, or they hide what is behind them
        b,bd,nv,nt,tx=dff(NAME[m],L); open(OUT+NAME[m]+'.dff','wb').write(b); used=UU[TX(m)]; used+=[t for t in tx if t not in used]; info[m]=(nv,nt,len(b)); bx=[]
        if m=='oda': bx=json.load(open('colb.json')); lo=np.min([x[0] for x in bx],0); hi=np.max([x[1] for x in bx],0); lo,hi=np.minimum(lo,bd[0]),np.maximum(hi,bd[1]); c=(lo+hi)/2; bd=(lo,hi,c,float(np.linalg.norm(hi-c)))
        if m=='kilit': bx=[((-.6,-.06,0),(.6,.06,2.2),43)]
        cols+=col(NAME[m],ID[m],bd,bx)
    TT={n:txd(u) for n,u in UU.items()}; [open(OUT+n+'.txd','wb').write(t) for n,t in TT.items()]; open(OUT+'topalev.col','wb').write(cols+b'\0'*(-len(cols)%2048))
    os.makedirs(OUT+'data/maps/topal',exist_ok=True); FL=dict(cam=4)
    open(OUT+'data/maps/topal/topalev.ide','w',newline='\r\n').write('objs\n'+''.join(f'{ID[m]}, {NAME[m]}, {TX(m)}, {100 if m!="tabela" else 80}, {FL.get(m,0)}\n' for m in ID)+'end\n')
    x,y,h=AT; W=[('oda',AREA,x,y,h,(0,0,0,1)),('cam',AREA,x,y,h,(0,0,0,1)),('dolap',AREA,x,y,h,(0,0,0,1)),('tabela',0,2486.8,-1646.93,16.12,(0,0,0,1))]+[('tabela',0,*p,q) for _,p,q in json.load(open('tabela.json'))]      # the doors in the other regions (cjev/tabela.py)
    open(OUT+'data/maps/topal/topalev.ipl','w',newline='\r\n').write('inst\n'+''.join(f'{ID[m]}, {NAME[m]}, {a}, {x:.4f}, {y:.4f}, {h:.4f}, {q[0]}, {q[1]}, {q[2]}, {q[3]}, -1\n' for m,a,x,y,h,q in W)+'end\n')
    open(OUT+'loader.txt','w',newline='\r\n').write('IDE DATA\\MAPS\\TOPAL\\TOPALEV.IDE\nIPL DATA\\MAPS\\TOPAL\\TOPALEV.IPL\n')
    print(info,{n:(len(t)//1024,len(UU[n])) for n,t in TT.items()},'col',len(cols))
    # read everything back with the reader used for the game's own files
    with contextlib.redirect_stdout(io.StringIO()): import common as C
    for m in ID:
        fr,P=C.dff(open(OUT+NAME[m]+'.dff','rb').read()); g=P[0][1]; assert len(g['V'])==info[m][0] and len(g['tri'])==info[m][1] and fr[0][0]==NAME[m]; assert all(n in UU[TX(m)] for _,n in g['mats'])
    R=colr.read(open(OUT+'topalev.col','rb').read()); print([(c['name'],c['id'],len(c['box']),round(c['r'],1)) for c in R]); assert all(len(list(textures(t)))==len(UU[n]) for n,t in TT.items())
