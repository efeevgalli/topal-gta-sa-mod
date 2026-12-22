"""Ryder's last added step in the running game: drive up, get out, walk to the door, lock panel"""
import struct,time,math,re,json
from tara import *; import harness_names as hn; from PIL import Image; import cizgi
k=0; mis,beat,n,at,ln,post,tx,ty=struct.unpack('<hhhxxiBBxxff',rd(V('_gates',32*k),24))
shots=[]
def shot(a): g('shot '+a,4)
bp=V('_mb',68*(beat+n-1))
g('op 04D7 ped 1\nop 04BB 0\nop 0860 ped 0\nop 00A1 ped 2478.5 -1668.0 13.5\nop 04E4 2478.5 -1668.0\nop 03CB 2478.5 -1668 14.0\nwait 3500\nop 0247 445\nwait 700\nop 04D7 ped 0\nop 00A5 445 2478.5 -1668.0 12.4 >1\nop 0175 @1 180.0\nop 036A ped @1\nwait 1500\nstate',14); print('in car at',me()); shot('kl1')
g('op 0633 ped\nwait 2200',6); print('out at',me()); shot('kl2')
for a in((2470,-1680),(2462,-1688.5),(2459.4,-1690.6)): g(f'op 05D3 ped {a[0]:.2f} {a[1]:.2f} 12.6 6 9000\nwait 2600',8); print('walk',me(),'blips',[(round(b[0],1),round(b[1],1)) for b in blips().values() if abs(b[0]-2459)<20 and abs(b[1]+1691)<20])
g('wait 900',3); shot('kl3'); print('lock step still on',u(V('_T'))==bp)
