"""the real game: start a story mission, look whether anything of ours is in it, let the mission's own "passed" part run, look at points and end screen.  python puan_dene.py 13 15 ..."""
from tara import *
import harness_names as hn
INV={int(k):v for k,v in H['N'].items()}; G=json.load(open('gecis.json')); SL=[192,193,203,204,217,218,226,227,201,196,197,207]; S=lambda i:0xB78E20+4*SL[i-290]; pts=lambda: i4(S(290)); sbits=lambda: i4(S(291))
src=open('../gorev_v7/gorgen.h',encoding='latin1').read(); TAB=[(int(m[6]),m[1],int(m[3]),int(m[4]),int(m[5]),m[2]) for m in re.finditer(r'\{"(\w+)","(\w*)",".*?",(\d+),(\d+),(\d+),\d+,\d+\}/\*(\d+)\*/',src)]
def scr(): a=script(); return a
def one(N,out):
    row=[t for t in TAB if t[0]==N][0]; idx=TAB.index(row); nm,rew,var,rank=row[1:5]; ps=next(p for p in G[str(N)] if p[2]==row[5]); t0=time.time()
    if until(lambda: hn.playing(rd,V) and not script(),25,.1) is None: out(f'{N} player is not free'); return
    if script(): out(f'{N} a mission still runs, stopped'); sys.exit(1)
    wr(0xA49960+var,struct.pack('<i',rank-1)); g('op 0792 ped\nop 0110 0\nop 0223 ped 200\nskip 0\nop 0417 %d'%N,6)
    if until(lambda: script() and i4(V('_cm'))==idx,8,.02) is None: out(f'{N:3d} {nm} NOT RECOGNISED cm {i4(V("_cm"))}'); return
    g('skip 1',3); ctl=[0]
    def free():
        p=hn.playing(rd,V)
        if p: ctl[0]=ctl[0] or time.time()
        else: ctl[0]=0
        return ctl[0] and time.time()-ctl[0]>1 or not script()
    f=until(free,30,.03); g('skip 0',3); a=script(); p0=pts(); seen=[]
    for k in range(40):                                    # eight seconds of play: nothing of ours may appear
        if u(V('_T')): seen.append('step')
        if not script(): break
        time.sleep(.2)
    a=script(); 
    if not a: out(f'{N:3d} {nm} mission over early (control {f})'); return
    base=u(a+0x10); same=rd(base,64)==MAIN[OFF[N]:OFF[N]+64]; code=rd(base,ps[0]+200); diff=sum(x!=y for x,y in zip(code,MAIN[OFF[N]:OFF[N]+len(code)])); img=g('shot p%d_a'%N,8)
    sp=struct.unpack('<H',rd(a+0x38,2))[0]; wr(a+0x38,struct.pack('<H',1)); wr(a+0x14,struct.pack('<I',base+ps[0])); wr(a+0xCC,struct.pack('<I',0))
    e=until(lambda: pts()!=p0,12,.02); time.sleep(1.3); g('shot p%d_b'%N,8); bm=rd(V('_BM'),4)[0];  ov=until(lambda: not script(),10,.05)
    out(f'{N:3d} {nm:8s} control {f and round(f)} s, code bytes changed {diff}, ours in it {seen[:1]}, points {p0} -> {pts()} (wanted +{rew}) after {e and round(e,2)} s, counter {i4(0xA49960+var)}/{rank}, end screen {bm}, mission ended {ov is not None}, {time.time()-t0:.0f} s')
    until(lambda: hn.playing(rd,V),20,.1); time.sleep(6); q=pts(); 
    if q!=p0+rew: out(f'    LATER {q}')
if __name__=='__main__':
    sys.path.insert(0,'../gorev_v7'); cw=os.getcwd() if 'os' in globals() else None
    import os; cw=os.getcwd(); import kapi; os.chdir(cw); MAIN=kapi.b; OFF=kapi.off
    L=open('puan_dene.txt','a',encoding='utf8')
    def out(s): print(s,flush=True); L.write(s+'\n'); L.flush()
    out('points %d bits %X'%(pts(),sbits()))
    if '-disari' in sys.argv: sys.argv.remove('-disari'); g('op 0792 ped\nop 04BB 0\nop 0860 ped 0\nop 04E4 2495.0 -1680.0\nop 03CB 2495.0 -1680.0 13.4\nop 00A1 ped 2495.0 -1680.0 -100.0\nwait 1500',12); time.sleep(3)
    for N in map(int,sys.argv[1:]):
        try: one(N,out)
        except Exception as e: out(f'{N} STOPPED {type(e).__name__} {e} '+g('state',4)[:160])
