import re,struct,math,time; from tara import *; from PIL import Image; import cizgi
m=open('../gorev2/hrt/h.map',encoding='latin1').read(); base=int(re.search(r'Preferred load address is ([0-9a-f]+)',m)[1],16); Z=B+int(re.search(r'\s_Z\s+([0-9a-f]{8})',m)[1],16)-base
mis,beat,n,at,ln,post,tx,ty=struct.unpack('<hhhxxiBBxxff',rd(V('_gates',0),24)); bp=V('_mb',68*(beat+n-1))
print('step on again',until(lambda: u(V('_T'))==bp and i4(Z+1684)>0,12),'pins',i4(Z+1684))
f4=lambda a: struct.unpack('<f',rd(a,4))[0]; t0=time.time(); lead=.05; n_=0
while u(V('_T'))==bp and time.time()-t0<32:
    p=i4(Z+1680); 
    if not 0<=p<3: break
    w=f4(Z+1628); nt=u(Z+2264); now=u(0xB7CB84); q=lambda dt: .5+.46*math.sin((now-nt+dt)*.001*(2+.45*p)*w+p*1.7); goal=f4(Z+1640+4*p)
    if abs(q(lead*1000)-goal)<.03 and abs(q(lead*1000+40)-goal)<.07:
        g('key 13 1\nwait 60\nkey 13 0\nwait 250',3); n_+=1; p2=i4(Z+1680); print('pin',p,'->',p2,'errors',i4(Z+1676),flush=True)
print('open after',n_,'presses',round(time.time()-t0,1),'s'); g('wait 300\nshot kl5',4); 
print(blips().values().__len__(), 'gate',rd(V('_gst'),4)); print(g('state',4)[:230])
Image.open(cizgi.T+'kl5.bmp').convert('RGB').resize((1280,720),Image.LANCZOS).save('kilit5.jpg',quality=88)
