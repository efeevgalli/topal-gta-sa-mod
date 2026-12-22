"""asks the running game, cell by cell, whether something solid stands there; compares it with what our files say"""
import sys,time,numpy as np,re; from dene import g
sys.path.insert(0,'../cjev'); import os; os.chdir('../cjev'); import hol; os.chdir('../oyun')
def ask(S,ob=1):
    R=[]; 
    for i in range(0,len(S),400):
        t=g(''.join('op 06BD %.3f %.3f %.3f %.3f %.3f %.3f 1 0 0 %d 0\n'%(*s,ob) for s in S[i:i+400]),12); q=re.findall(r'= (\d+)\s*$',t,re.M); assert len(q)==len(S[i:i+400]),(len(q),t[-300:]); R+=map(int,q)
    return np.array(R)
if __name__=='__main__':
    st=.2; fl=int(sys.argv[1]); X=np.arange(2490.2,2501.4,st); Y=np.arange(-1713,-1691.6,st) if fl==0 else np.arange(-1709,-1699.6,st); base=1013.75 if fl==0 else 1017.34; t0=time.time(); S=[]; ix=[]
    for h in (.5,1.0,1.5):
        for x in X:
            for y in Y: S.append((x-st/2,y-st/2,base+h,x+st/2,y+st/2,base+h)); S.append((x-st/2,y+st/2,base+h,x+st/2,y-st/2,base+h))
    r=ask(S); r=(r.reshape(3,len(X),len(Y),2)==0).any(3); print(len(S),'asked in %.1f s'%(time.time()-t0)); np.savez(f'ag{fl}.npz',r=r,X=X,Y=Y,base=base)
