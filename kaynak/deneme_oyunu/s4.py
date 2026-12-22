from s3 import *
import sys
def tara(C,h,p):
    g('op 015D 0.0\n'+cam(C,h,p)+'wait 150\nshot v0',6); z=[q for q in cizgi.find(cizgi.T+'v0.bmp',5) if min(abs(q[1]-t) for t in (0,90,180))>8 and abs(math.cos(math.radians(q[1])))>.5]; print('lines',[('%.0f%%'%(100*a[0]),float(a[1]),a[3]) for a in z]); q=z[0]
    c,s=np.cos(np.radians(q[1])),np.sin(np.radians(q[1])); return [(float(q[2]/c),float((q[2]-1439*s)/c))]
def ol(a,b,L): g(f'atla {a} {b}\nwait 60\nshot v1',5); return guc('v1',L)[0]
if __name__=='__main__':
    g('op 04BB 0\nop 0860 ped 0\nop 04E4 2322.0 66.0\nop 03CB 2322.0 66.0 27.0\nop 00A1 ped 2322.0 66.0 25.6\nop 01B6 10\nop 00C0 21 30\nwait 3000',8)
    L=tara((2322,68.5,27.4),90,-.35); n=int(re.search(r'draws (\d+)',g('cizim',3)).group(1)); f=ol(0,0,L); print('draws',n,'strength',f)
    a,b=0,n
    while b-a>1:
        m=(a+b)//2; x=ol(a,m,L); y=ol(m,b,L); print(f'  without {a}-{m}: {x}   without {m}-{b}: {y}',flush=True)
        if x<f*.5 and x<=y: b=m
        elif y<f*.5: a=m
        else: print('  neither half alone'); break
    if b-a==1: print(g(f'atla 0 0\niz {a}\nwait 60',4))
    g('atla 0 0\nop 015D 1.0',3)
