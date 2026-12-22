"""every waiting place of every mission in the real game: start the mission, jump to the waiting place, let each step of the chain start, look at it, skip it with K, end the mission"""
import ctypes,sys,json,struct,time,math,re
from ctypes import wintypes as w
from dene import g; from mod import taban
H=json.load(open('harita.json')); M=H['M']; NAME={v:int(k) for k,v in H['N'].items()}
K=ctypes.WinDLL('kernel32',use_last_error=True); K.OpenProcess.restype=w.HANDLE; K.ReadProcessMemory.argtypes=[w.HANDLE,ctypes.c_void_p,ctypes.c_void_p,ctypes.c_size_t,ctypes.c_void_p]; K.WriteProcessMemory.argtypes=K.ReadProcessMemory.argtypes
P=K.OpenProcess(0x438,0,int(open('D:/GTASA_Yedek/Topal_deneme_oyun/pid.txt').read())); B=taban('TopalGorev.asi')
def rd(a,n):
    b=ctypes.create_string_buffer(n); 
    if not K.ReadProcessMemory(P,a,b,n,None): raise OSError('read %X'%a)
    return b.raw
def wr(a,b): assert K.WriteProcessMemory(P,a,b,len(b),None)
u=lambda a: struct.unpack('<I',rd(a,4))[0]; i4=lambda a: struct.unpack('<i',rd(a,4))[0]; V=lambda n,o=0: B+M[n]+o
def cstr(a):
    if not a: return ''
    b=rd(a,160).split(b'\0')[0]; return b.decode('cp1254','replace')
def script():
    a=u(0xA8B42C); n=0
    while a and n<200:
        if rd(a+0xDC,1)[0]: return a
        a=u(a); n+=1
    return 0
def me(): 
    p=u(0xB6F5F0); m=u(p+0x14); return struct.unpack('<3f',rd(m+0x30,12))
def blips():
    b=rd(0xBA86F0,175*0x28); o={}
    for i in range(175):
        q=b[i*0x28:i*0x28+0x28]
        if q[0x25]&2: o[i]=struct.unpack_from('<3f',q,8)+(q[0x26]>>2&15,q[0x24])
    return o
def until(f,s,dt=.02):
    t=time.time()
    while time.time()-t<s:
        if f(): return time.time()-t
        time.sleep(dt)
    return None
def flags():
    f=[rd(a,1)[0] for a in (0xB5F851,0xB5F852,0xB6F065)]
    for a in (0xB5F851,0xB5F852,0xB6F065): wr(a,b'\0')
    wr(0xB73566,b'\0\0'); return f
TAIL=0xA7A6A0+68900; g('op 04BB 0\nop 0860 ped 0\nop 02AB ped 1 1 1 1 1\nw B7CB49 b 0\nop 0109 0 0')
C={0:'any'}
def gate(k,out):
    mis,beat,n,at,ln,post,tx,ty=struct.unpack('<hhhxxiBBxxff',rd(V('_gates',32*k),24)); nm=cstr(u(0)) if 0 else None
    import harness_names as hn; nm=hn.NAMES[mis]; N=NAME.get(nm); bad=[]
    if N is None: out(f'{k:2d} {nm}: no mission number'); return
    ox,oy=(tx,ty) if tx or ty else (2489.0,-1668.0)
    conds=[rd(V('_mb',68*(beat+i)+6),1)[0] for i in range(n)]
    g(f'op 0792 ped\nop 04E4 {ox} {oy}\nop 03CB {ox} {oy} 20.0\nop 00A1 ped {ox} {oy} -100.0\nwait 900\nop 0110 0\nop 0417 {N}',12)
    t=until(lambda: i4(V('_cm'))==mis and i4(V('_nst'))>0 and script(),6,.004)
    if t is None: out(f'{k:2d} {nm} ({N}): NOT RECOGNISED cm {i4(V("_cm"))} nst {i4(V("_nst"))}'); 
    else:
        ns=i4(V('_nst')); sg=struct.unpack('<8i',rd(V('_sgate'),32)); j=sg[:ns].index(k); s=script(); wr(V('_stub',80*j)+(ln if post else 0)+11,b'\xD8\0\x4E\0'); wr(s+0x14,struct.pack('<I',V('_stub',80*j)+(ln if post else 0))); wr(s+0xCC,struct.pack('<I',0)); wr(s+0x38,b'\0\0')
        g('op 016A 0 1\nop 01B4 0 1\nop 02A3 0\nop 0581 1\nop 02EA\nop 02EB\nop 0110 0\nwait 100',5); car=0; flags()
        if any(c==hn.C_DRIVE for c in conds):
            x,y,z=me(); r=g(f'op 0247 445\nwait 700\nop 02C1 {x} {y} {z} >5 >6 >7\nop 00A5 445 @f5 @f6 @f7 >1\nop 036A ped @1\nwait 300\nv 1',9); car=1
        for i in range(n):
            bp=V('_mb',68*(beat+i)); before=blips(); t0=time.time(); st=until(lambda: u(V('_T'))==bp,14)
            c=conds[i]; task=rd(bp+5,1)[0]; txt=cstr(u(bp+48))[:60]
            if st is None:
                nov=struct.unpack('<f',rd(V('_CH',44),4))[0]; out(f'{k:2d} {nm} step {i+1}/{n} {hn.T[task]:9s} cond {hn.C[c]} NOT STARTED playing {hn.playing(rd,V)} nov {nov:.1f} CH {struct.unpack("<5i",rd(V("_CH"),20))}'); bad.append(i)
                if nov>4: g('key 75 1\nwait 120\nkey 75 0',4); time.sleep(.3); continue
                break
            late=until(lambda: all(not m or m<0 or m>19999 or rd(0x8E4CD0+20*m,1)[0]==1 for m in struct.unpack('<3i',rd(V('_T',44),12))),9); time.sleep(3 if i or 1 else 0)
            T=struct.unpack('<IIIII I 7i',rd(V('_T'),52)); nh=i4(V('_T',104)); new=[(q,x) for q,x in blips().items() if q not in before]
            line=f'{k:2d} {nm} step {i+1}/{n} {hn.T[task]:9s} {hn.C[c]:5s} started {st:4.1f}s models {"LATE" if late is None else "%.1fs"%late} st {T[6]} peds {nh} marks '
            x,y,z=me(); q=''.join(f'op 02C0 {a[0]:.2f} {a[1]:.2f} {a[2]:.2f} >{20+3*e} >{21+3*e} >{22+3*e}\nv {20+3*e}\nv {21+3*e}\nv {22+3*e}\n' for e,(b,a) in enumerate(new[:4]))
            v=[float(m) for m in re.findall(r'^@\d+ = -?\d+ (-?[\d.]+)',g(q,5),re.M)] if q else []
            for e,(b,a) in enumerate(new[:4]):
                d=math.dist(a[:2],(x,y)); nd=math.dist(a[:2],v[3*e:3*e+2]) if len(v)>=3*e+3 else -1; dz=a[2]-v[3*e+2] if len(v)>=3*e+3 else 0; line+=f'[type {a[3]} {d:.0f} m, path {nd:.0f} m dz {dz:.1f}] '
            if '-s' in sys.argv: g(f'shot t{k}_{i}',4)
            if u(V('_T'))!=bp: line+=' (over by itself)'
            else:
                wr(V('_CH',8),struct.pack('<i',2)); ok=None
                for z in range(4):
                    g('key 75 1\nwait 90\nkey 75 0\nwait 60',4); ok=until(lambda: u(V('_T'))!=bp,1.2)
                    if ok is not None: break
                line+=' skipped' if ok is not None else ' SKIP FAILED'
            out(line)
            if i==n-1: s=script(); 
        gone=until(lambda: rd(V('_gst',k),1)[0]==2 if hn.GSTB==1 else i4(V('_gst',4*k))==2,4); out(f'   {nm} gate open: '+('yes' if gone is not None else 'NO'))
    s=script()
    if s and i4(V('_cm'))>=0 and until(lambda: i4(V('_cm'))<0,1.5) is None: wr(TAIL,b'\xD8\0\x4E\0'); wr(s+0x38,b'\0\0'); wr(s+0x14,struct.pack('<I',TAIL)); wr(s+0xCC,struct.pack('<I',0))
    e=until(lambda: i4(V('_cm'))<0,5); r=g('op 0792 ped\n'+('op 00A6 @1\n' if t is not None and car else '')+'op 0110 0\nop 016A 0 1\nop 02EB\nstate',5); m=re.search(r'state game (\d+).*?hp (\d+).*?cars (\d+)',r); out(f'   ended {"ok" if e is not None else "NO"} state {m.groups() if m else r[:200]}')
if __name__=='__main__':
    L=open('tara.txt','a',encoding='utf8')
    def out(s): print(s,flush=True); L.write(s+'\n'); L.flush()
    a=[x for x in sys.argv[1:] if x!='-s']
    for k in range(int(a[0]),int(a[1])):
        try: gate(k,out)
        except Exception as e:
            out(f'{k} STOPPED {type(e).__name__} {e}'); r=g('state',5); out(r[:150])
            if 'GONE' in r: break
