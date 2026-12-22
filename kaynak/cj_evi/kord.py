import sys; sys.path[:0]=[".",".."]
exec(open('dis.py').read())
import math
for i in range(nm):
    nme=''
    for o,op,A in ins(i):
        if op==0x3A4 and not nme: nme=A[0][1]
        F=[v for k,v in A if k=='f']
        for j in range(len(F)-1):
            if 2482<F[j]<2512 and -1717<F[j+1]<-1680: print(i,nme,hex(op),F[:7]); break
