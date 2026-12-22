"""pictures from the finished game files (day = corner colours, night = night colours)"""
import sys; sys.argv=['x']
import sahne as SA,glob,os,numpy as np,struct
from sahne import *
from rw import kids
for f in glob.glob('paket/Topal CJ Evi/stream/*'): SA.MOD[os.path.basename(f).lower()]=f
SA._t.clear(); SA.IDE.update({18811:('tcj_ev','topalcj'),18812:('tcj_cam','topalcj'),18813:('tcj_lod','topalcj'),18814:('tcj_bos','topalcj')})
Q=(0,0,0,1); keep=list(SA.YER); T7=list(keep[0][7:]); new=[]
for a in keep:
    a=list(a)
    if a[0].lower()=='lae2_stream0.ipl' and a[1] in(0,3,10): a[2]=18814
    if (a[0].lower(),a[1]) in(('lae2_stream0.ipl',11),('int_la_stream1.ipl',35)): a[2]=1491
    new.append(tuple(a))
one=lambda i:tuple(['t',0,i,0,(2494.5,-1700.,14.),Q,-1]+T7)
SA.YER[:]=new; build('son_cevre',(2495,-1690),75,skip={17951}); build('son_ic',(2495,-1700),22,area=3,zr=(1000,1040)); SA.YER[:]=[one(18811),one(18812)]+[a for a in new if a[2]==17951]; build('son_ev',(2495,-1690),75); SA.YER[:]=[one(18813)]; build('son_lod',(2495,-1690),75)
def night(b,o=0,e=None,r=None):
    r=[] if r is None else r
    for t,p,s,v in kids(b,o,len(b) if e is None else e):
        if t==0x253F2F9: r.append(np.frombuffer(b,'u1',s-4,p+4).reshape(-1,4))
        elif t in(0x10,3,0x1A,0xF): night(b,p,p+s,r)
    return r
_m=SA.model; _d=SA.dff
def gece(b): fr,P=_d(b); N=night(b); [g.__setitem__('col',n) for (f,g),n in zip(P,N)]; return fr,P
SA.dff=gece; SA.model.__globals__['dff']=gece; SA.YER[:]=new; build('gece_cevre',(2495,-1690),75,skip={17951}); SA.YER[:]=[one(18811),one(18812)]+[a for a in new if a[2]==17951]; build('gece_ev',(2495,-1690),75)
