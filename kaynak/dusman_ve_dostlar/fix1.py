s=open('pk.py',encoding='utf-8').read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
r("        L=s.base; md=np.median(L[m]);","        L=s.base; m2=m&s.q['cov']; md=np.median(L[m2] if m2.any() else L[m]);")
r("    def part(s,*P):","""    def wipe(s,*R):
        \"\"\"take old writing off the cloth\"\"\"
        M=(s.r(*R)>.5).astype('u1'); k=4; sm=lambda a:cv2.resize(a,(s.w//k,s.h//k),interpolation=cv2.INTER_AREA); a=cv2.inpaint(sm(s.o).clip(0,255).astype('u1'),cv2.dilate(cv2.resize(M,(s.w//k,s.h//k),interpolation=cv2.INTER_NEAREST),np.ones((3,3),'u1')),5,cv2.INPAINT_TELEA); a=cv2.GaussianBlur(cv2.resize(a,(s.w,s.h),interpolation=cv2.INTER_CUBIC).astype('f4'),(0,0),4); m=cv2.GaussianBlur(M.astype('f4'),(0,0),3)[...,None]; s.o=s.o*(1-m)+a*m; s.a=s.a*(1-m)+a*m; s.lum=s.o@np.array([.3,.59,.11],'f4'); s.base=s.lum.copy(); s.sat=s.o.max(2)-s.o.min(2); s.wr=(s.o[...,0]-s.o[...,2])/(s.o.max(2)+12); return s
    def flat(s,*R,flip=0):
        \"\"\"straighten the pattern guide inside each box: height from a plane fit, across = at right angles to it; needed where two sides share one picture\"\"\"
        for b in R:
            m=s.r(b)>.5; k=m&s.q['cov']; y,x=np.nonzero(k); z=s.q['pos'][...,2][k]; A=np.c_[x,y,np.ones(len(x))].astype('f8')
            for _ in range(4): c=np.linalg.lstsq(A,z,rcond=None)[0]; e=np.abs(A@c-z); g=e<=np.quantile(e,.85); A,z=A[g],z[g]
            y,x=np.nonzero(m); s.z=s.z.copy() ; s.c=s.c.copy(); s.z[m]=c[0]*x+c[1]*y+c[2]; cx,cy=(b[0]+b[2])/512*s.w,(b[1]+b[3])/1024*s.h; s.c[m]=-c[1]*(x-cx)+c[0]*(y-cy)
        return s
    def part(s,*P):""")
r("V=(cz-s.z)/h_+.5","V=(cz-s.q['pos'][...,2])/h_+.5")
open('pk.py','w',encoding='utf-8').write(s)
s=open('maps.py').read(); r("normals(V,g['tri']); I=ids(b)","normals(V,g['tri']); N=normals(V,g['tri']) if np.median(np.linalg.norm(N,axis=1))<.5 else N; I=ids(b)"); open('maps.py','w').write(s)
s=open('gangs.py',encoding='utf-8').read()
def body(n,t):
    global s; i=s.index(f'def {n}(p):'); j=s.find('@ped',i); k=s.find('# ----',i); e=min(x for x in(j,k,len(s)) if x>0); s=s[:i]+f'def {n}(p):'+t.rstrip()+'\n'+s[e:]
body('ballas1',"""
    M=p.r((0,62,135,332),f=p.lum>70); p.flat((0,80,135,332)); p.dye(M,p.hexa(LP,(222,168,60),.034,.005,fade=((1.22-p.z)/.3).clip(0,1)*.9),1.1)
    p.uvput(icon('bee',HON,(52,14,78)),40,152,94,206); p.dye(p.r((0,333,106,497)),(34,28,42),.8).dye(p.r((49,333,57,485)),HON,.6)""")
body('ballas2',"""
    J_=p.r((0,0,136,266),(136,0,256,188),f=(p.lum<150)&~p.skin())
    p.dye(J_,DP,.75,hi=1.45).dye(p.r((0,326,106,512)),(30,26,38),.75)
    p.uvput(ballogo(),160,70,236,150,flip=Image.FLIP_LEFT_RIGHT).uvput(icon('bee',HON,(52,14,78)),82,112,106,136)""")
body('ballas3',"""
    p.wipe((138,50,240,110)); J_=p.r((0,0,256,187),f=p.lum<150); p.flat((0,0,128,45),(128,0,256,45),(0,45,131,187),(131,45,256,187))
    p.dye(J_,p.hexa(LP,(232,178,56),.036,.0055,fade=((p.z-1.30)/.12).clip(0,1)*.9),.8,hi=1.4).dye(p.r((0,0,256,187),f=p.lum>=150),(238,196,90),.5)
    p.uvput(stack([(txt('BALLILAR','I',HON,K,8),1.),(txt('HER YER BAL','D',W),.7)],.04),152,112,238,146).uvput(icon('bee',HON,(52,14,78)),84,112,108,136)
    p.dye(p.r((0,262,132,512)),(46,42,54),.9)""")
body('lsv1',"""
    p.dye(p.r((0,262,136,463)),YEL,.75,hi=1.4).dye(p.r((60,276,72,463)),BK,.7); p.dye(p.r((0,258,136,274)),haz(p),.4)""")
body('lsv2',"""
    p.dye(tank(p),YEL,1.2); p.put(vaglogo(),'F',1.31,.20).put(vaglogo(),'B',1.33,.23); p.dye(p.r((0,320,104,512)),BK,.8).dye(p.r((46,336,55,512)),YEL,.6)""")
body('lsv3',"""
    p.dye(tank(p),BK,1.1,lo=.5); p.dye(tank(p)*p.lin(p.z-1.11,.5,.04),YEL,1.); p.put(vaglogo(YEL,BK),'F',1.30,.19).put(vaglogo(YEL,BK),'B',1.33,.22); p.dye(p.r((0,320,104,448)),YEL,.9,hi=1.35); p.dye(p.r((0,436,104,448)),haz(p,.05),.4); p.flat((0,449,104,512)); p.dye(p.r((0,449,104,512)),p.hstr((234,232,226),BK,.16,.014,.05),.4)""")
body('vla1',"""
    keep=p.base.copy(); p.base=60+.35*(p.lum-cv2.GaussianBlur(p.lum,(31,1),0)); p.flat((0,0,136,130),(0,130,136,262)); p.dye(p.r((0,0,136,262)),p.plaid(TQ,TD,W,.105),.8); p.base=keep; p.dye(p.r((0,322,104,512)),(34,42,50),.9)""")
body('vla2',"""
    p.wipe((0,145,60,215)); J_=p.r((0,0,136,262),(136,55,188,235),f=p.lum<110); p.dye(J_,TQ,.55,hi=1.35); p.uvput(azlogo().rotate(90,expand=True),30,160,92,244)
    p.dye(p.r((0,322,104,512)),(40,42,48),.9); cap=p.r((206,62,256,186)); p.a=p.a*(1-cap[...,None])+np.array([22,24,26])*cap[...,None]; p.uvput(txt('AZ TAKAS','O',W).rotate(90,expand=True),213,70,246,180)""")
body('vla3',"""
    p.flat((0,0,136,118),(0,118,136,262)); M=p.r((0,0,136,262),(136,56,256,140),f=p.lum>60); p.dye(M,p.two(W,TQ,((p.z-1.15)/.004).clip(0,1).astype('f4')),1.); p.dye(M*p.lin(p.z-1.135-.25,.5,.03),TD,1.); p.put(txt('10','I',TD,W,7),'F',1.28,.15).put(stack([(txt('TAKAS','I',W,TD,6),1.),(txt('10','I',W,TD,6),.85)],.04),'B',1.31,.21).dye(p.r((0,322,102,448)),TD,.9); p.flat((0,449,104,512)); p.dye(p.r((0,449,104,512)),p.hstr((238,238,240),TQ,.17,.02,.02),.4)""")
body('sfr1',"""
    band(p,(136,0,256,58)); T=p.r((0,0,136,262),f=(p.wr<.27)&(p.lum>75),soft=1.4); p.dye(T,p.hstr((236,236,232),RB,.075,.037),1.1); p.dye(p.r((0,322,102,512)),RD,.8)""")
body('sfr3',"""
    band(p,(136,0,256,58)); p.flat((0,0,136,130),(0,130,136,262),(136,58,256,118)); S=p.r((0,0,136,262),(136,58,256,118),f=(p.lum>62)); p.dye(S,p.plaid((70,116,214),RD,(236,236,240),.085),1.1); p.dye(p.r((0,322,104,512)),(40,42,54),.8)""")
body('dnb1',"""
    p.wipe((120,312,240,358)); p.flat((0,276,120,512),(120,276,256,512)); p.dye(p.r((0,276,256,512),f=~p.skin()),p.hstr((232,230,224),SR,.08,.04),1.1); p.put(icon('anchor',NV),'F',1.30,.09,cx=.085); p.dye(p.r((0,0,128,197)),NV,.7,hi=1.5)""")
body('dnb2',"""
    p.wipe((168,262,220,292)); p.dye(p.r((0,254,256,357)),SR,.55,hi=1.4); p.put(limlogo(),'B',1.30,.26).put(icon('anchor',W),'F',1.34,.07,cx=.09); p.dye(p.r((0,357,256,512)),NV,.9)""")
s=s.replace("; p.put(limlogo((226,180,80)),'B',1.20,.28)","").replace("p.dye(p.r((0,0,186,292),f=~p.skin()),BU","p.dye(p.r((0,0,136,292),(136,0,186,102),f=~p.skin()),BU").replace("p.dye(p.r((0,0,256,270),f=(p.lum<70)&~p.skin()),p.vstr(BU,","p.flat((0,0,160,68),(0,68,136,270),(136,74,256,184)); p.dye(p.r((0,0,162,270),(136,56,256,184),f=(p.lum<70)&~p.skin()),p.vstr(BU,")
body('maffa',""" p.flat((0,0,136,146),(0,146,136,318),(136,60,206,228),(0,318,106,512)); p.dye(p.r((0,0,136,318),(136,60,206,228),(0,318,106,512),f=(p.lum<75)&~p.skin()),p.vstr(CH,(150,146,150),.028,.0024),.7,hi=1.6); p.put(icon('crest',CG,(44,10,18)),'F',1.33,.055,cx=.115)""")
body('mafboss',""" p.flat((0,0,130,118),(0,118,130,296),(130,0,256,218)); S=p.r((0,0,130,296),(130,0,256,218),(52,400,106,512),f=(p.lum<150)&(p.wr<.1)); p.dye(S,p.vstr((84,14,28),CG,.034,.0026),.9,hi=1.5)""")
open('gangs.py','w',encoding='utf-8').write(s)
