import re,struct,sys
d=open('D:/SteamLibrary/steamapps/common/Grand Theft Auto San Andreas/gta_sa.exe','rb').read()
pe=struct.unpack_from('<I',d,0x3c)[0]; n=struct.unpack_from('<H',d,pe+6)[0]; o=pe+24+struct.unpack_from('<H',d,pe+20)[0]
secs=[struct.unpack_from('<IIII',d,o+40*i+8) for i in range(n)]
def off(a):
    a-=0x400000
    for vs,va,rs,rp in secs:
        if va<=a<va+rs: return a-va+rp
def f(a): return struct.unpack_from('<f',d,off(a))[0]
L=[]
for fn in('radar','hud1','hud2'):
    for l in open(f'dis/{fn}.txt'):
        m=re.match(r'\s*([0-9A-F]{8}): (.*)',l)
        if m: L.append((int(m[1],16),re.sub(r'\s+',' ',m[2]).strip()))
L.sort()
def show(a,b):
    print(f'== {a:X}')
    for x,t in L:
        if a<=x<b and 'nop' not in t:
            c=re.search(r'ds:\[(008[56][0-9A-F]{4,5})h\]',t)
            if c and t.startswith('f'): t+=f' ;{f(int(c[1],16)):.5g}'
            print(f'{x:X} {t}'.replace('dword ptr ','').replace('ds:[00','['))
if __name__=='__main__':
    for r in sys.argv[1:]: a,b=r.split('-'); show(int(a,16),int(b,16))
