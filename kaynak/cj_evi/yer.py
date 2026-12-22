"""everything the game places near a point: text lists and the binary lists inside the archives"""
import struct,glob,pickle,os,re; from rw import *
IDE=pickle.load(open('../evf/ide.pkl','rb')); L=[]
for f in glob.glob(G+'data/maps/**/*.ipl',recursive=True):
    on=0
    for i,l in enumerate(open(f,encoding='latin1')):
        l=l.strip()
        if l=='inst': on=1; k=0; continue
        if l=='end': on=0
        if on and ',' in l: p=[x.strip() for x in l.split(',')]; L.append((os.path.basename(f),k,int(p[0]),int(p[2]),tuple(map(float,p[3:6])),tuple(map(float,p[6:10])),int(p[10]))); k+=1
for n in('gta3.img','gta_int.img'):
    f,D=img(n)
    for k in D:
        if k.endswith('.ipl'):
            b=rd(k); c,=struct.unpack_from('<I',b,4); o,=struct.unpack_from('<I',b,28)
            for i in range(c): v=struct.unpack_from('<7f3i',b,o+40*i); L.append((k,i,v[7],v[8],v[:3],v[3:7],v[9]))
pickle.dump(L,open('yer.pkl','wb')); print(len(L))
if __name__=='__main__':
    for nm,x,y,r,z0,z1 in(('outside',2495,-1690,32,-5,60),('inside',2495,-1700,22,1000,1040)):
        print('==',nm)
        for a in sorted((a for a in L if (a[4][0]-x)**2+(a[4][1]-y)**2<r*r and z0<a[4][2]<z1),key=lambda a:(a[4][0]-x)**2+(a[4][1]-y)**2): print(a[0],a[1],a[2],IDE.get(a[2],('?',))[:2],'int',a[3]&255,tuple(round(v,2) for v in a[4]),tuple(round(v,3) for v in a[5]),'lod',a[6])
