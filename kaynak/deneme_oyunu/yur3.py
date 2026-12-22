from yur import *
F=1013.75; U=1017.35; g('op 02EB\nop 015D 1.0\nop 01B4 0 1\nop 04BB 3\nop 0860 ped 3\nwait 300',4)
R=(('salon boyunca',(2496.6,-1694.6),(2496.6,-1701.5),F),('koltuk arkasi',(2495.8,-1700.9),(2491.2,-1700.9),F),('pencere onu',(2493,-1694.8),(2496.3,-1694.8),F),('masanin arkasi',(2491.,-1701.2),(2491.,-1704.3),F),('mutfaga',(2496,-1703.6),(2496,-1706.8),F),('mutfaktan',(2495.6,-1706.8),(2495.6,-1703.6),F),('tezgah boyunca',(2499.5,-1707.2),(2499.5,-1711),F),('mutfak boyunca',(2499,-1709.8),(2492.2,-1709.8),F),('yemek masasi',(2493.4,-1710.2),(2499,-1710.2),F),('sehpa duvar arasi',(2491.4,-1698.6),(2491.4,-1695.8),F),('ust koridor',(2499,-1707.4),(2491,-1707.4),U),('yatak odasi',(2492.4,-1707.2),(2492.4,-1703),U),('yatagin yani',(2492.2,-1704.4),(2495,-1704.4),U),('merdiven alt',(2496.3,-1700.8),(2499.2,-1700.8),F))
import sys; h=int(sys.argv[1]); bad=0
for n,a,b,z in R[h*7:h*7+7]:
    p,r=git(a,b,z)
    if r>.75: p,r=git(a,b,z)
    bad+=r>.75; print(n,'ended',p,'missing %.2f'%r,'STUCK' if r>.75 else 'ok',flush=True)
print('stuck',bad)
