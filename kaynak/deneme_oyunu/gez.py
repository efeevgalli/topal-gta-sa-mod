import sys; from kom import gonder
P={'los_santos':(1580.,-1730.,13.4,0.),'san_fierro':(-2005.,300.,35.,0.),'venturas':(2057.,1300.,10.7,0.),'grove':(2230.,-1650.,15.3,340.),'kirsal':(-640.,-1050.,60.,60.),'col':(-250.,1070.,20.,180.)}
tag=sys.argv[1]; sec=int(sys.argv[2]); L=sys.argv[3].split(',')
for n in L:
    x,y,z,h=P[n]; t=f'''op 0109 0 0
op 010D 0 0
op 0792 ped
op 00A1 ped {x} {y} {z}
op 0247 445
op 0247 7
op 04E4 {x} {y}
op 03CB {x} {y} {z}
wait 2500
op 02C1 {x} {y} {z} >10 >11 >12
op 00C0 14 0
op 00A5 445 @f10 @f11 @f12 >1
op 0175 @1 {h}
op 0129 @1 4 7 >2
op 0430 ped @1 0
op 0373
op 00AD @1 16.0
op 00AE @1 2
op 00A8 @1
op 0224 @1 5000
wait 6000
track 1
fps 1
wait {sec*500}
shot {tag}_{n}
wait {sec*500}
fps 0
say == {tag} {n}
tally
state
r 0x8A5B20 f
'''
    r=gonder(t,sec+30); print(r[r.find('frames'):] if '== ' in r else r)
    print(gonder('op 0792 ped\nop 00A6 @1\nop 009B @2\n',5) if 0 else '')
