from s4 import *
L=tara((2322,68.5,27.4),90,-.35); n=int(re.search(r'draws (\d+)',g('cizim',3)).group(1)); f=ol(0,0,L); print('draws',n,'strength',f); a,b=int(sys.argv[1]),n
print('without the whole second half',ol(a,b,L))
while b-a>1:
    m=(a+b)//2; x=ol(a,m,L); y=ol(m,b,L); print(f'  without {a}-{m}: {x}   without {m}-{b}: {y}',flush=True)
    if y<f*.5: a=m
    elif x<f*.5: b=m
    else: print('  neither half alone'); break
for k in range(a,min(b,a+3)): print(g(f'atla 0 0\niz {k}\nwait 60',4))
g('atla 0 0',3)
