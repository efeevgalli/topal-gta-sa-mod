import re
b=open('D:/SteamLibrary/steamapps/common/Grand Theft Auto San Andreas/gta_sa.exe','rb').read()
s=open('TopalGorev.c',encoding='utf-8').read(); l=s[s.index('CK[]={'):].split('\n')[0]
for a,n,bb in re.findall(r'\{0x([0-9A-F]+),(\d),\{([^}]*)\}\}',l):
    a=int(a,16); n=int(n); w=bytes(int(x,16) for x in bb.split(','))[:n]; g=b[0x400+a-0x401000:0x400+a-0x401000+n]; print(hex(a),'ok' if w==g else 'DIFFERENT '+g.hex(' ')+' mine '+w.hex(' '))
for a in (0x53BFC7,0x53E4FF): print(hex(a),b[0x400+a-0x401000:][:5].hex(' '))
