"""Ryder's last added step in the running game: drive up, get out, walk to the door, lock panel"""
import struct,time,math,re,json
from tara import *; import harness_names as hn; from PIL import Image; import cizgi
k=0; mis,beat,n,at,ln,post,tx,ty=struct.unpack('<hhhxxiBBxxff',rd(V('_gates',32*k),24)); nm=hn.NAMES[mis]; N=NAME.get(nm); print(nm,N,n,(tx,ty))
g(f'op 0792 ped\nop 04E4 {tx} {ty}\nop 03CB {tx} {ty} 14.0\nop 00A1 ped {tx} {ty} -100.0\nwait 900\nop 0110 0\nop 0417 {N}',12)
print('recognised',until(lambda: i4(V('_cm'))==mis and i4(V('_nst'))>0 and script(),6,.004)); ns=i4(V('_nst')); sg=struct.unpack('<8i',rd(V('_sgate'),32)); j=sg[:ns].index(k); s=script()
wr(V('_stub',80*j)+(ln if post else 0)+11,b'\xD8\0\x4E\0'); wr(s+0x14,struct.pack('<I',V('_stub',80*j)+(ln if post else 0))); wr(s+0xCC,struct.pack('<I',0)); wr(s+0x38,b'\0\0')
g('op 016A 0 1\nop 01B4 0 1\nop 02A3 0\nop 0581 1\nop 02EA\nop 02EB\nop 0110 0\nwait 100',5); flags()
for i in range(n-1):
    bp=V('_mb',68*(beat+i)); print('step',i,'started',until(lambda: u(V('_T'))==bp,4)); time.sleep(1.5); wr(V('_CH',8),struct.pack('<i',2))
    for z in range(5):
        g('key 75 1\nwait 90\nkey 75 0\nwait 60',4)
        if until(lambda: u(V('_T'))!=bp,1.2) is not None: break
bp=V('_mb',68*(beat+n-1)); print('lock step started',until(lambda: u(V('_T'))==bp,14),cstr(u(bp+48)),'|',cstr(u(bp+44)))
