import struct,sys,re
from txdlib import textures
G=sys.argv[1]; b=open(G+'/models/player.img','rb').read(); n=struct.unpack_from('<I',b,4)[0]; E={}
for i in range(n):
    o,s,_,nm=struct.unpack_from('<IHH24s',b,8+32*i); E[nm.split(b'\0')[0].decode().lower()]=(o*2048,s*2048)
T={k:b[o:o+s] for k,(o,s) in E.items() if k.endswith('.txd')}
def info(k): return [(t['name'],t['w'],t['h'],t['cc'][:4].hex() if t['cc'][0]<32 else t['cc'].decode(),t['mips']) for t in textures(T[k])]
for k in ('player_torso','player_legs','player_feet','player_face','afro','mohawk','glasses01','glasses03','glassesx','coach','coachsemi','valet','croupier','gimp','garagetr','policetr','medic','country','pimp','hatmancblk','hockey','balaclava','bandred1','watchgold','neckcross','neckdollar','sneakerbincblk','jeansdenim','vest','painter'):
    if k+'.txd' in T: print(k,info(k+'.txd'))
from collections import Counter
print(Counter((t['w'],t['h']) for k in T for t in textures(T[k])))
names=sorted({k[:-4] for k in E if k.endswith('.dff') and not k.startswith('cs_')}); tn=sorted(k[:-4] for k in T)
scm=open(G+'/data/script/main.scm','rb').read().lower()+open(G+'/data/script/script.img','rb').read().lower(); sh=open(G+'/data/shopping.dat','rb').read().lower(); cd=open(G+'/data/clothes.dat','rb').read().lower()
def used(x,d): return re.search(rb'(?<![a-z0-9_])'+x.encode()+rb'(?![a-z0-9_])',d) is not None
print('dff not in scripts/shops:',[x for x in names if not used(x,scm) and not used(x,sh)]); print(' of them in clothes.dat:',[x for x in names if not used(x,scm) and not used(x,sh) and used(x,cd)])
print('txd not in scripts/shops:',[x for x in tn if not used(x,scm) and not used(x,sh)])
# call list of ConstructTextures
e=open(G+'/gta_sa.exe','rb').read(); pe=struct.unpack_from('<I',e,0x3c)[0]; ns=struct.unpack_from('<H',e,pe+6)[0]; so=pe+24+struct.unpack_from('<H',e,pe+20)[0]
def off(va):
    r=va-0x400000
    for i in range(ns):
        vs,v,rs,ro=struct.unpack_from('<IIII',e,so+40*i+8)
        if v<=r<v+max(vs,rs): return ro+r-v
nm={0x5A5730:'CopyTexture',0x5A57B0:'PlaceOnTop',0x5A5820:'Blend2',0x5A59C0:'Blend3',0x5A5BC0:'Blend3Tat',0x5A5F70:'GetAndLoadNext',0x5A4220:'RequestTexture'}
o=off(0x5A6040); c=e[o:o+0x5A6530-0x5A6040]; print('ConstructTextures calls:'); p=0
for i in range(len(c)-5):
    if c[i]==0xE8:
        t=(0x5A6040+i+5+struct.unpack_from('<i',c,i+1)[0])&0xffffffff
        if 0x401000<=t<0x857000: print(hex(0x5A6040+i),nm.get(t,hex(t)),'| before:',c[max(p,i-26):i].hex()); p=i+5
open('ct.bin','wb').write(c)
