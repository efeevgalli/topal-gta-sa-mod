"""lets the mission go on past the waiting step, the way the add-on itself does"""
import struct
from dene import *
H=lambda t: [int(x,16) for x in re.findall(r'\(([0-9A-F]+)\)',t)]
def gec(ad):
    a=H(g('r A8B42C d'))[0]
    while a:
        t=g(f'r {a+8:X} z\nr {a:X} d\nr {a+0x10:X} d\nr {a+0x14:X} d'); n=re.search(r'= (.*)',t)[1].strip().lower(); h=H(t)
        if n==ad: break
        a=h[0]
    base,ip=h[1],h[2]; b=b''.join(struct.pack('<I',x) for x in H(g(''.join('r %X d\n'%(ip-16+4*i) for i in range(12))))); k=-1
    for j in range(0,20):
        if b[j:j+4]==b'\1\0\4\0' and b[j+4:j+7]==b'\2\0\1': k=j
    if k<0: print('not at a step',b.hex(' ')); return 0
    w=ip-16+k; d=struct.pack('<i',base-(w+11)); g(''.join('w %X b %d\n'%(w+4+i,x) for i,x in enumerate(b'\2\0\1'+d))); return 1
if __name__=='__main__':
    import sys; print(gec(sys.argv[1]))
