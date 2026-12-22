import numpy as np,cv2,sys
from olcses import rd,bank
from snt import rs
def sp(x,hz,T=.5,W=300,HH=120):
    n=int(T*hz); x=np.r_[np.zeros(int(.02*hz)),x][:n]; x=np.pad(x,(0,n-len(x))); w=256; h=max(1,n//W); i=np.arange(0,n-w,h); X=np.abs(np.fft.rfft(x[i[:,None]+np.arange(w)]*np.hanning(w),axis=1)); f=np.fft.rfftfreq(w,1/hz); L=20*np.log10(X+1e-4)
    fy=np.geomspace(12000,60,HH); im=np.array([np.interp(fy,f,r,right=-80) for r in L]).T; im=np.clip((im+45)/75,0,1); a=cv2.applyColorMap((im*255).astype('u1'),cv2.COLORMAP_INFERNO); a=cv2.resize(a,(W,HH)); 
    b=np.zeros((44,W,3),'u1'); k=np.linspace(0,n-1,W).astype(int); 
    for c in range(W-1): s=x[k[c]:k[c+1]+1]; cv2.line(b,(c,int(22-20*s.max())),(c,int(22-20*s.min())),(180,220,120),1)
    return np.vstack([a,b])
AD=[(0x34,'topal01'),(0x4D,'fisilti'),(0x35,'yedibela'),(0x49,'pompa'),(0x4A,'uclu'),(0x1E,'davul'),(0x1D,'ari'),(0x11,'cekirge'),(0x12,'poyraz'),(0x41,'iznik'),(0x19,'tr1'),(0x1A,'osmanli'),(0x1B,'simsek')]
if __name__=='__main__':
    C=[]
    def ek(t,x,hz,T=.5): p=sp(x,hz,T); cv2.putText(p,t,(4,14),0,.42,(255,255,255),1); C.append(p)
    R=bank(143)[1]
    for i in (6,0x15,0x1A): ek('ESKI %02X'%i,R[i][0],R[i][1])
    for i,a in AD: ek(a,*rd(143,i))
    for i,a in ((0x24,'govde'),(0x28,'yuz'),(0x3B,'ezme'),(0x30,'cay kasigi'),(0x4B,'pizza kuregi'),(0x22,'gurz'),(0x38,'yatagan'),(0x23,'cop')): ek(a,*rd(143,i))
    for b,i,a,T in ((27,4,'sac',.5),(27,7,'et',.5),(27,10,'sekme',.5),(27,13,'beton',.5),(52,1,'patlama',2.5),(52,3,'patlama3',1),(143,0x44,'roket',1),(143,0x14,'bitirdi',.7),(143,0xF,'minigun',.8),(143,9,'ayran',1.1),(143,0x2D,'kamera',1),(36,0,'donerci',1.5)): ek(a,*rd(b,i),T)
    while len(C)%6: C.append(np.zeros_like(C[0]))
    cv2.imwrite('rn/spek.png',np.vstack([np.hstack([cv2.copyMakeBorder(c,2,2,2,2,cv2.BORDER_CONSTANT,value=(60,60,60)) for c in C[i:i+6]]) for i in range(0,len(C),6)]))
