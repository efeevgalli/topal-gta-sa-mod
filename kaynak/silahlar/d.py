import pickle,sys,bisect
L=pickle.load(open('CALISMA/silah/dis.pkl','rb')); A=[int(l.split(':')[0],16) if ':' in l and len(l.split(':')[0])<=8 else 0 for l in L]
for i in range(1,len(A)):
    if A[i]==0: A[i]=A[i-1]
def show(a,b,sep=' | '):
    i=bisect.bisect_left(A,a); j=bisect.bisect_left(A,b); return sep.join(x for x in L[i:j] if not x.endswith(': nop') and not x.endswith('int 3'))
if __name__=='__main__':
    for q in sys.argv[1:]: a,b=q.split('-'); print('####',q); print(show(int(a,16),int(b,16)))
