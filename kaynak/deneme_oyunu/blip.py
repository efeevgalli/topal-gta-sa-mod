import re,math
from dene import *
def blips():
    t=''
    for i in range(175): a=0xBA86F0+0x28*i; t+=f'r {a+8:X} f\nr {a+12:X} f\nr {a+16:X} f\nr {a+0x24:X} b\nr {a+0x25:X} b\n'
    out=[]
    for k in range(0,175,35):
        v=[float(x) for x in re.findall(r'= (-?[\d.]+)',gonder('\n'.join(t.split('\n')[k*5:(k+35)*5])+'\n',8))]
        for j in range(len(v)//5): 
            x,y,z,ic,fl=v[j*5:j*5+5]
            if int(fl)&2 or fl: out.append((k+j,x,y,z,int(ic),int(fl)))
    return out
if __name__=='__main__':
    p=re.search(r'at (-?[\d.]+) (-?[\d.]+) (-?[\d.]+)',g('state')); x,y=float(p[1]),float(p[2])
    for b in blips():
        d=math.hypot(b[1]-x,b[2]-y)
        if d<900 and (b[1] or b[2]): print(b,'%.0f m'%d)
