"""tab0.bin = the table the skin script writes; afterwards: every name of keys.bin must be a file of player.img (or of the ones that are replaced)"""
import sys,struct,re; import os; sys.path[:0]=[os.path.abspath('..'),os.path.abspath('../.')]
s=open('../mkscript.py').read(); os.chdir('..'); sys.argv=['x','D:/SteamLibrary/steamapps/common/Grand Theft Auto San Andreas']; exec(s[:s.index('def cave')])
if not os.path.exists('gor/keys.bin') or 'w' in sys.argv[1:]: pass
open('gor/tab0.bin','wb').write(struct.pack('<28I',*tab))
G=sys.argv[1]; b=open(G+'/models/player.img','rb').read(); n,=struct.unpack_from('<I',b,4); D={key(b[16+32*i:40+32*i].split(b'\0')[0].decode()):b[16+32*i:40+32*i].split(b'\0')[0].decode() for i in range(n)}
def app(k,s):
    for c in s.encode(): k=T[(k^c)&255]^(k>>8)
    return k
if os.path.exists('gor/keys.bin'):
    q=open('gor/keys.bin','rb').read()
    for k in range(5):
        t=struct.unpack_from('<28I',q,112*k); assert all(t[i]==tab[i] for i in range(28) if i not in(5,6,7,8,9,23,24,25,26,27)); print(k+1,[D[app(t[i],'.DFF')] for i in range(5,10)],[D[app(t[i],'.TXD')] for i in range(23,28)])
