s=open('cars.py',encoding='utf-8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
r("    def col(s,c,M=None):","""    def obstacles(s):
        \"\"\"handles, mirrors, vents: parts that sit on top of the bodywork\"\"\"
        O=np.zeros((s.h,s.w),'u1'); dn=set()
        for n,R,p,g in s.at:
            if not s.shown(n) or id(g) in dn or 'rotor' in n: continue
            dn.add(id(g)); q=(g.V@R+p)[g.tri]; nr=np.cross(q[:,1]-q[:,0],q[:,2]-q[:,0]); ax=np.abs(nr).argmax(1)
            for i,k in enumerate(g.mat):
                if g.M[k][2]==s.tex.lower() or g.M[k][1][3]<200: continue
                c=q[i].mean(0)
                for sd,v in (('L',-c[0]),('R',c[0]),('T',c[2]),('F',c[1]),('B',-c[1])):
                    cx,cy,_,_=s.ch[sd]; u,w=s.un[sd](q[i]); A=np.stack([(cx+u)*s.k,(cy+w)*s.k],1); x,y=A.mean(0).astype(int)
                    if not(0<=x<s.w and 0<=y<s.h): continue
                    a=s.dep[max(0,y-6):y+7,max(0,x-6):x+7]; a=a[a>-9]
                    if len(a)==0 or v>np.median(a)-.015: cv2.fillPoly(O,[np.round(A).astype('i4')],1)
        return cv2.dilate(O,np.ones((3,3),'u1'))>0
    def find(s,im,side,M=None,**k):
        if not hasattr(s,'obs'): s.obs=s.obstacles()
        a=s.find_(im,side,M=M,**k); b=s.find_(im,side,M=~s.obs if M is None else M&~s.obs,**k); return b if b and b[3]>a[3]*.72 else a
    def col(s,c,M=None):""")
r("    def find(s,im,side,M=None,at=None","    def find_(s,im,side,M=None,at=None")
r(".trunk(txt('TOPAL','I',CR,GD,6),mx=1.0); return p",".put(txt('TOPAL','I',CR,GD,6),'T',M=p.isp('boot')&(p.key2!=2),face='back',mx=1.0); return p")
r("mx=.8,at=(.15,.5)","mx=.8,at=(.15,.5),M=p.Y>1.2")
open('cars.py','w',encoding='utf-8').write(s)
