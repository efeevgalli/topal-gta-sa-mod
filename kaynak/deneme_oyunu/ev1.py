from s3 import *; import sys
"""ev1.py name x y z h p ... : pictures inside the house"""
A=sys.argv[1:]; n=len(A)//6; g('op 01B6 1\nop 00C0 21 0',3)
for i in range(n):
    nm,x,y,z,h,p=A[6*i:6*i+6]; g(cam((float(x),float(y),float(z)),float(h),float(p))+f'wait 350\nshot e_{nm}',6)
W=760; o=Image.new('RGB',(W*2,(n+1)//2*428))
for i in range(n): o.paste(Image.open(cizgi.T+f'e_{A[6*i]}.bmp').convert('RGB').resize((W,428),Image.LANCZOS),(W*(i%2),i//2*428))
o.save('ev.jpg',quality=88)
