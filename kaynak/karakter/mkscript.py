"""Assemble TopalSkin.cs: puts the Topal parts on the player at draw time (memory only, save untouched)."""
import struct,sys,ex; from export import NAMES,CSHEAD,H
T=struct.unpack('<256I',ex.B(0x8CD068,1024)); assert T[1]==0x77073096
def key(s):
    k=0xFFFFFFFF
    for c in s.upper().encode(): k=T[(k^c)&255]^(k>>8)
    return k
CALL=0x5A6ABE; CAVE=0x856E40; TAB=0x856E90; PRE=0x5A44C0; OLD=0xBC1C78
assert ex.B(CALL,8).hex()=='e8fdd9ffff83c408' and CALL+5+struct.unpack('<i',ex.B(CALL+1,4))[0]==PRE
part={'shirt':(5,13),'head':(6,14),'legs':(7,15),'hair':(8,16),'arms':(9,17)}
tab=[0]*28
for s,(m,t) in NAMES.items(): i,j=part[s]; tab[i]=key(m); tab[10+j]=key(t)
def cave(base,tabaddr,pre):
    c=bytes.fromhex('ff742408ff742408e8')+struct.pack('<i',pre-(base+13))+bytes.fromhex('83c4085657be')+struct.pack('<I',tabaddr)+bytes.fromhex('8b7c240cb91c000000fcf3a5807c241000740b8b7c240cc74718')+struct.pack('<I',key(CSHEAD))+bytes.fromhex('5f5ec3'); return c+b'\x90'*(-len(c)%4)
code=cave(CAVE,TAB,PRE); assert CAVE+len(code)<=TAB and TAB+112<0x857000
P=lambda v:b'\x01'+struct.pack('<i',v if v<2**31 else v-2**32); L0=b'\x03\x00\x00'; op=lambda o:struct.pack('<H',o); b8=lambda v:b'\x04'+struct.pack('<b',v)
out=[];lab={};fix=[]
def emit(x): out.append(x)
pos=lambda:sum(map(len,out))
def jf(l,o=0x4D): emit(op(o)+b'\x01'); fix.append((len(out),l)); emit(b'\0'*4)
def read(a): emit(op(0xA8D)+P(a)+b8(4)+b8(1)+L0)
def write(a,v): emit(op(0xA8C)+P(a)+b8(4)+P(v)+b8(1))
def eq(v): emit(op(0xD6)+b8(0)+op(0x39)+L0+P(v))
new=(CAVE-(CALL+5))&0xFFFFFFFF
emit(op(0x3A4)+b'\x09'+b'TOPAL\0\0\0')
read(CALL+1); eq(new); jf('fresh'); jf('dress',2)
lab['fresh']=pos(); read(CALL+1); eq(0xFFFFD9FD); jf('quit'); 
for a in(CAVE,CAVE+32,TAB,TAB+108): read(a); eq(0); jf('quit')
for i in range(0,len(code),4): write(CAVE+i,struct.unpack_from('<I',code,i)[0])
for i,v in enumerate(tab): write(TAB+4*i,v)
write(CALL+1,new)
lab['dress']=pos(); emit(op(1)+b8(0)); emit(op(0xD6)+b8(0)+op(0x256)+b8(0)); jf('dress')
emit(op(1)+b8(0)); write(OLD+36,1); write(OLD+40,1); emit(op(0x70D)+b8(0))
lab['quit']=pos(); emit(op(0xA93))
for i,l in fix: out[i]=struct.pack('<i',-lab[l])
b=b''.join(out); open(f'{H}/out/TopalSkin.cs','wb').write(b); print('script',len(b),'bytes; code',len(code),lab)
# ---- independent interpreter: run the bytes against a copy of the exe
def run(mem):
    p=0;v=None;cond=True;log=[];n=0
    def arg():
        nonlocal p
        t=b[p];p+=1
        if t==1: x=struct.unpack_from('<i',b,p)[0];p+=4;return x
        if t==4: x=struct.unpack_from('<b',b,p)[0];p+=1;return x
        if t==3: p+=2;return 'L'
        if t==9: p+=8;return 's'
        raise ValueError((t,p))
    rd=lambda a:mem.get(a,struct.unpack('<i',ex.B(a,4))[0] if a<0x856E00 else 0)
    while n<500:
        n+=1;o=struct.unpack_from('<H',b,p)[0];p+=2
        if o==0x3A4:arg()
        elif o==0xA8D:a=arg();arg();arg();arg();v=rd(a)
        elif o==0xA8C:a=arg();arg();x=arg();arg();mem[a]=x;log.append(a)
        elif o==0xD6:arg()
        elif o==0x39:arg();cond=v==arg()
        elif o==0x256:arg();cond=True
        elif o==0x4D:
            t=-arg()
            if not cond:p=t
        elif o==2:p=-arg()
        elif o==1:arg()
        elif o==0x70D:arg();log.append('REBUILD')
        elif o==0xA93:return log
        else:raise ValueError(hex(o))
m={};l1=run(m); l2=run(m); assert len(l1)==len(code)//4+28+1+3 and l1[-1]=='REBUILD' and l2[-1]=='REBUILD' and len(l2)==3
assert b''.join(struct.pack('<i',m[CAVE+i]) for i in range(0,len(code),4))==code and [m[TAB+4*i]&0xffffffff for i in range(28)]==tab and (CALL+5+m[CALL+1])==CAVE; assert run({CALL+1:5})==[]
print('interpreter ok: first run, second run, and unknown-exe refusal')
# keys must resolve in player.img
import os
n,=struct.unpack_from('<I',open(sys.argv[1]+'/models/player.img','rb').read(8),4); f=open(sys.argv[1]+'/models/player.img','rb').read(8+32*n); D={key(f[16+32*i:40+32*i].split(b'\0')[0].decode()) for i in range(n)}
def app(k,s):
    for c in s.encode(): k=T[(k^c)&255]^(k>>8)
    return k
assert all(app(k,'.DFF') in D for k in tab[:10] if k) and all(app(k,'.TXD') in D for k in tab[10:] if k) and app(key(CSHEAD),'.DFF') in D; print('all names resolve in player.img')
open(f'{H}/out/cave_args.txt','w').write(' '.join(str(k) for k in tab)+'|'+str(key(CSHEAD))+'|'+code.hex())
