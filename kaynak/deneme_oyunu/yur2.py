from yur import *
F=1013.75; g('op 02EB\nop 015D 1.0\nop 01B4 0 1\nop 04BB 3\nop 0860 ped 3\nop 00A1 ped 2496 -1698 1013.75\nwait 800',5)
print(g('state',4)[-150:])
for x in (2495.,2495.5,2496.,2496.4):
    for a,b in ((-1703.6,-1706.8),(-1706.8,-1703.6)):
        p,r=git((x,a),(x,b),F); print('x',x,a,'->',b,'ended',p,'STUCK' if r>.7 else 'ok',flush=True)
