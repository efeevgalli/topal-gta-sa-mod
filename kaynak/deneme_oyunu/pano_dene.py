from puan_dene import *
s=open('../gorev_v7/oda.src.c',encoding='utf8').read(); RX,RY,RZ=[float(re.search(r'#define %s\s+\(?(-?[\d.]+)'%k,s)[1]) for k in('RX','RY','RZ')]; m=re.search(r'KAPI\[\w*\]=\{\s*\{([^}]*)\}',s)[1].replace('f','').split(','); x,y,z=[float(q) for q in m[:3]]; print(RX,RY,RZ,m)
until(lambda: hn.playing(rd,V),10,.1)
def go(x,y,z,c=0): g(f'op 04E4 {x} {y}\nop 03CB {x} {y} {z}\nwait 300\nop 00A1 ped {x} {y} {z}',10)
go(x+float(m[3])*8,y+float(m[4])*8,z); time.sleep(1.5); go(x,y,z); R=until(lambda: struct.unpack('<f',rd(u(u(0xB6F5F0)+0x14)+0x30,4))[0]>RX-60 and abs(me()[0]-RX)<20,12,.1); print('in',R); time.sleep(3); g(f'op 00A1 ped {RX+2.25} {RY-3.6} {RZ}\nop 0173 ped 180.0\nwait 1200\nshot oda1',10); g(f'op 00A1 ped {RX+2.25} {RY-4.6} {RZ}\nwait 400\nkey 0x45 1\nwait 120\nkey 0x45 0\nwait 1200\nshot oda2\nstate',10)
