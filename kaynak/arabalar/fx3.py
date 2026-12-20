s=open('carlib.py',encoding='utf-8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
r("s.dep=np.full((h,w),-9.,'f4');","s.dep=np.full((h,w),-9.,'f4'); s.ouv=np.full((h,w,2),np.nan,'f4');")
r("new={}; V,N=list(g.V)","t0=g.tri.copy(); new={}; V,N=list(g.V)")
r("s.pos[r,cc]=p[o]; s.part[r,cc]=ti;","s.pos[r,cc]=p[o]; s.part[r,cc]=ti; s.ouv[r,cc]=(B@g.uv[0][t0[i]])[o] if (g.M[g.mat[i]][2] or '').startswith('remap') else np.nan;")
open('carlib.py','w',encoding='utf-8').write(s)
s=open('cars.py',encoding='utf-8').read()
r(".put(txt('TOPAL','I',CR,GD,6),'T',M=p.isp('boot')&(p.key2!=2),face='back',mx=1.0)",".put(txt('TOPAL','I',CR,GD,6),'T',M=p.isp('boot')&(p.Z<p.m_[0]-.01)&(p.Y>p.lo[1]+.08),face='back',mx=.95)")
r("'TOPAL ORDUSU','',bg=(40,42,28),ink=(226,214,166),mx=1.9,at=(.65,.5)","'ORDU','',bg=(40,42,28),ink=(226,214,166),mx=1.0,at=(.65,.5)"); r("'TOPAL ORDUSU','',h=1024,bg=(40,42,28),ink=(226,214,166),mx=1.0","'ORDU','',h=1024,bg=(40,42,28),ink=(226,214,166),mx=.7")
s+='''
def bike():
    """police motorcycle: keeps its own pictures, new stickers and paint"""
    c=Car('copbike'); D=Image.new('RGBA',(256,256),(255,255,255,0))
    def q(im,x0,y0,x1,y1): x0,y0,x1,y1=[int(v*256) for v in(x0,y0,x1,y1)]; w,h=x1-x0-4,y1-y0-4; im=im.convert('RGBA').resize((w,h),Image.LANCZOS); D.alpha_composite(im,(x0+2,y0+2))
    f=lambda t:(lambda i:i.crop(i.getbbox()))(txt(t,'B',W)); q(f('POLİS'),0,.81,1,1); q(f('PAL'),.5,.545,1,.8); b=ic('paw',GO,NAV).convert('RGBA'); q(b,.02,.02,.47,.47)
    S=f('TO').resize((124,60),Image.LANCZOS); o=Image.new('RGBA',(128,64),(255,255,255,0)); o.alpha_composite(S,(2,2))
    for g in c.geos:
        for M in g.M:
            if M[2]=='vehiclepoldecals128': c.setmat(M,(255,255,255,242),'topal_copbike')
            elif M[2]=='copbike92body128': c.setmat(M,(84,112,206,255))
    c.tex='topal_copbike'; return c,{'topal_copbike':D,'copbike92decalSA64':o}
'''
open('cars.py','w',encoding='utf-8').write(s)
