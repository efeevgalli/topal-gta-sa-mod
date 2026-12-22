from s3 import *; import sys
"""every wall of the house from the front: python duvarlar.py out.jpg name x y z h p ..."""
A=sys.argv[2:]; n=len(A)//6; g('op 01B6 1\nop 00C0 21 0\nw BA6769 b 0',3)
o=Image.new('RGB',(2000,(n+1)//2*566))
for i in range(n):
    nm,x,y,z,h,p=A[6*i:6*i+6]; g(cam((float(x),float(y),float(z)),float(h),float(p))+f'wait 250\nshot e_{nm}',6); o.paste(Image.open(cizgi.T+f'e_{nm}.bmp').convert('RGB').resize((1000,563),Image.LANCZOS),(1000*(i%2),i//2*566))
o.save(sys.argv[1],quality=88)
