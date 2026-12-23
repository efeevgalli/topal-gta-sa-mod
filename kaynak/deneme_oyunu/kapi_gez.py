"""go to every added lock, panel and code step in the real game and look at it: one picture on the way to it, one while it is being solved"""
import sys,os; A=sys.argv[1:]; sys.argv=['x']
from tara import *
import harness_names as hn
from PIL import Image,ImageDraw
T='D:/GTASA_Yedek/Topal_deneme_oyun/resim/'; cm=lambda: i4(V('_cm')); ims=[]
def sh(n): g(f'shot kg{n}',4); return T+f'kg{n}.bmp'
G=[]
for k in range(200):
    try: mis,beat,n,at,ln,post,tx,ty=struct.unpack('<hhhxxiBBxxff',rd(V('_gates',32*k),24))
    except OSError: break
    if not(0<=mis<len(hn.NAMES)) or n<1 or n>8: break
    for i in range(n):
        b=V('_mb',68*(beat+i)); x,y,z,h=struct.unpack('<4f',rd(b+16-0,16)) if 0 else (0,0,0,0)
        G.append((k,mis,beat,n,i,ln,post,hn.T[rd(b+5,1)[0]],b))
import json; YER=json.load(open('kilit_yer.json'))
for key in (A or YER):
    x,y,z,h,area=YER[key]; nm,ty_=key.split('/'); hit=[q for q in G if hn.NAMES[q[1]]==nm and q[7].strip()==ty_]
    if not hit: print(key,'NOT FOUND',[q[7] for q in G if hn.NAMES[q[1]]==nm]); continue
    k,mis,beat,n,i,ln,post,_,bp=hit[-1]; r=math.radians(h); fx,fy=-math.sin(r),math.cos(r); bx,by=x-fx*4,y-fy*4
    g(f'op 0792 ped\nop 04BB {area}\nop 0860 ped {area}\nop 04E4 {x} {y}\nop 03CB {x} {y} {z}\nop 00A1 ped {x} {y} {z}\nwait 1200\nop 0110 0\nop 0417 {NAME[nm]}',14)
    t=until(lambda: cm()==mis and i4(V('_nst'))>0 and script(),7,.004)
    if t is None: print(key,'mission not recognised'); continue
    ns=i4(V('_nst')); sg=struct.unpack('<8i',rd(V('_sgate'),32)); j=sg[:ns].index(k); s=script(); at_=V('_stub',80*j)+(ln if post else 0)
    wr(at_+11,b'\xD8\0\x4E\0'); wr(s+0x14,struct.pack('<I',at_)); wr(s+0xCC,struct.pack('<I',0)); wr(s+0x38,b'\0\0')
    g(f'op 016A 0 1\nop 01B4 0 1\nop 02A3 0\nop 0581 1\nop 02EA\nop 02EB\nop 0110 0\nop 04BB {area}\nop 0860 ped {area}\nop 00A1 ped {bx} {by} {z}\nop 0173 ped {h}\nwait 100',7); flags()
    a=until(lambda: i4(V('_CH'))==k,9,.003); wr(V('_CH',4),struct.pack('<i',i)); b=until(lambda: u(V('_T'))==bp,14)
    g(f'op 0860 ped {area}\nop 00A1 ped {bx} {by} {z}\nop 0173 ped {h}\nop 0373\nwait 2600',8); p1=me(); f1=sh(len(ims)); 
    g(f'op 00A1 ped {x} {y} {z}\nwait 2600',8); p2=me(); go=i4(V('_Z')) if '_Z' in M else None; f2=sh(len(ims)+1); still=u(V('_T'))==bp
    print(f'{key:16s} gate {a is not None} step {b is not None} approach z {p1[2]-z:.2f} off {math.dist(p1[:2],(bx,by)):.1f} | at door z {p2[2]-z:.2f} off {math.dist(p2[:2],(x,y)):.2f} running {still}',flush=True); ims+=[(key,f1),(key,f2)]
    s=script()
    if s: wr(TAIL,b'\xD8\0\x4E\0'); wr(s+0x38,b'\0\0'); wr(s+0x14,struct.pack('<I',TAIL)); wr(s+0xCC,struct.pack('<I',0))
    until(lambda: cm()<0,6); g('op 0792 ped\nop 04BB 0\nop 0860 ped 0\nop 0110 0\nop 016A 0 1\nop 02EB\nop 0223 ped 100\nwait 200',5)
R=(len(ims)+3)//4; O=Image.new('RGB',(4*480,R*380),(20,20,20)); d=ImageDraw.Draw(O)
for i,(k,f) in enumerate(ims): O.paste(Image.open(f).convert('RGB').resize((480,360)),(480*(i%4),380*(i//4)+20)); d.text((480*(i%4)+6,380*(i//4)+4),k+(' yolda' if i%2==0 else ' kapida'),fill=(255,220,80)); os.remove(f)
O.save('kapilar.png')
