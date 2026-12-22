"""Ryder's last added step in the running game: drive up, get out, walk to the door, lock panel"""
import struct,time,math,re,json
from tara import *; import harness_names as hn; from PIL import Image; import cizgi
k=0; mis,beat,n,at,ln,post,tx,ty=struct.unpack('<hhhxxiBBxxff',rd(V('_gates',32*k),24))
shots=[]
def shot(a): g('shot '+a,4)
bp=V('_mb',68*(beat+n-1))
T=lambda: struct.unpack('<13i4f',rd(V('_T'),68))
for z in range(40):                      # plays the lock: Enter again and again
    g('key 13 1\nwait 60\nkey 13 0\nwait 260',3)
    if u(V('_T'))!=bp: break
time.sleep(1.2); shot('kl4'); print('after the lock: step over',u(V('_T'))!=bp,'presses',z+1)
shots=['kl1','kl2','kl3','kl4']
o=Image.new('RGB',(2000,1132)); [o.paste(Image.open(cizgi.T+a+'.bmp').convert('RGB').resize((1000,563),Image.LANCZOS),(1000*(q%2),q//2*566)) for q,a in enumerate(shots)]; o.save('kilit.jpg',quality=88)
