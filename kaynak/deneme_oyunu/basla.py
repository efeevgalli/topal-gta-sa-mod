"""every story mission started the normal way: loaded, its scene skipped, until the player has control; then the player dies and the mission ends by itself"""
from tara import *
import harness_names as hn
INV={int(k):v for k,v in H['N'].items()}
def msg():
    p=u(0xC1A7F0); 
    try: return cstr(p)[:70] if p else ''
    except OSError: return ''
def one(N,out):
    nm=INV[N]; want=hn.NAMES.index(nm) if nm in hn.NAMES else -1; t0=time.time()
    g(f'op 0792 ped\nop 0110 0\nop 0223 ped 100\nskip 0\nop 0417 {N}',6)
    rec=until(lambda: i4(V('_cm'))==want and script(),6,.02) if want>=0 else until(lambda: script(),4)
    if rec is None: out(f'{N:3d} {nm:8s} NOT RECOGNISED (cm {i4(V("_cm"))}, wanted {want})')
    g('skip 1',3); ctl=[0]; seen=[0]
    def free():
        if rd(0xB5F851,1)[0]: seen[0]=1
        p=hn.playing(rd,V) if want>=0 else int(not rd(0xB6F065,1)[0] and not struct.unpack('<H',rd(0xB73566,2))[0])
        if p: ctl[0]=ctl[0] or time.time()
        else: ctl[0]=0
        return ctl[0] and time.time()-ctl[0]>1.2 or not script()
    f=until(free,26,.03); s=script(); st=g('skip 0\n'+f'shot m{N}\nstate',5); m=re.search(r'at (-?[\d.]+) (-?[\d.]+) (-?[\d.]+) hp (\d+).*?area (\d+) car (\d+) cars (\d+).*?memory (\d+)',st)
    out(f'{N:3d} {nm:8s} scene {seen[0]} control {"after %.0f s"%f if f is not None else "NOT IN 26 s"} mission {"runs" if s else "OVER"} at {m.groups() if m else st[:120]} gate {i4(V("_g",0x10c)) if 0 else ""} "{msg()}"')
    g('op 02AB ped 0 0 0 0 0\nop 0223 ped 0',3); e=until(lambda: not script(),14,.05)
    if e is None: out(f'    {nm} did not end by dying'); return False
    b=until(lambda: struct.unpack('<H',rd(0xB73566,2))[0]==0 and struct.unpack('<f',rd(u(0xB6F5F0)+0x540,4))[0]>1 and not rd(0xB6F065,1)[0],12,.05); g('op 016A 0 1\nop 0860 ped 0\nop 04BB 0',3)
    out(f'    ended after {e:.0f} s, back after {b if b is None else round(b)} s; {time.time()-t0:.0f} s in all'); return True
if __name__=='__main__':
    L=open('basla.txt','a',encoding='utf8')
    def out(s): print(s,flush=True); L.write(s+'\n'); L.flush()
    for N in [int(x) for x in sys.argv[1:]]:
        try: 
            if not one(N,out): out('GONE wrong'); 
        except Exception as e: out(f'{N} STOPPED {type(e).__name__} {e} '+g('state',4)[:120])
