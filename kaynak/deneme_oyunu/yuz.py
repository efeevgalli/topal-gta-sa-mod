from s3 import *; import sys
"""the player's face from the front in several places and hours"""
S=[(2496.,-1698.,1013.75,'salon'),(2497.,-1709.3,1013.75,'mutfak'),(2494.,-1707.5,1017.35,'ust')]; o=Image.new('RGB',(1800,2*338)); k=0
print(g('r B7C47C b\nr B7C484 d\nr B7C4A0 f\nr B7C4A4 f\nr B7C4A8 f\nr B79FD8 f',3).replace('\n',' '))
for hr in(12,21):
    for x,y,z,n in S:
        g(f'op 01B6 1\nop 00C0 {hr} 0\nop 00A1 ped {x:.2f} {y:.2f} {z:.2f}\nop 0173 ped 180.0\nwait 250\n'+cam((x,y-1.7,z+1.65),0,-.03)+f'wait 350\nshot y{k}',7); o.paste(Image.open(cizgi.T+f'y{k}.bmp').convert('RGB').resize((600,338),Image.LANCZOS),(600*(k%3),k//3*338)); k+=1
o.save(sys.argv[1],quality=90)
