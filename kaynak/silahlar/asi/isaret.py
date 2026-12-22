# -*- coding: utf-8 -*-
"""draws what the add-on puts on the screen (its own triangles, its own picture)"""
import os,subprocess,struct,numpy as np,cv2; from PIL import Image; H=os.path.dirname(os.path.abspath(__file__)); X='D:/SteamLibrary/steamapps/common/Grand Theft Auto San Andreas/gta_sa.exe'; AT=np.array(Image.open(H+'/sil.png').convert('RGBA')).astype('f4')
def dump(lines):
    open(H+'/ui/ui.in','wb').write(('\n'.join(lines)+'\n').encode('cp1254')); r=subprocess.run([H+'/ui/host.exe',X],cwd=H+'/ui',env=os.environ|{'OTHER':'xu'},capture_output=True,text=True); b=open(H+'/ui/ui.out','rb').read(); o=0; R=[]
    while o<len(b): n=struct.unpack_from('<i',b,o)[0]; R.append(np.frombuffer(b,'<f4',n*7,o+4).reshape(n,7)); o+=4+28*n
    return R
def layer(vs,w=1920,h=1080):
    """colour (premultiplied) and cover of one frame"""
    C=np.zeros((h,w,3),'f4'); K=np.zeros((h,w),'f4'); AH,AW=AT.shape[:2]
    for q in range(0,len(vs),6):
        v=vs[q:q+6]; p=v[[0,1,2],:2]+.5; uv=v[[0,1,2],5:7]*[AW,AH]; c=np.frombuffer(v[[0,1],4].astype('<f4').tobytes(),'u1').reshape(2,4).astype('f4'); al=c[:,3]/255; four=np.array([v[0,:2],v[1,:2],v[4,:2] if False else v[5,:2],v[2,:2]])+.5; x0,y0=np.maximum(np.floor(four.min(0)).astype(int)-1,0); x1,y1=np.minimum(np.ceil(four.max(0)).astype(int)+2,[w,h])
        if x1<=x0 or y1<=y0: continue
        M=cv2.getAffineTransform((p-[x0,y0]-.5).astype('f4'),(uv-.5).astype('f4')); S=cv2.warpAffine(AT,M,(int(x1-x0),int(y1-y0)),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_CONSTANT); m=np.zeros((y1-y0,x1-x0),'u1'); cv2.fillConvexPoly(m,np.round((four-[x0,y0]-.5)*16).astype('i4'),255,cv2.LINE_AA,4); a=S[...,3]/255*al.mean()*(m/255.); rgb=S[...,:3]/255*c[:,[2,1,0]].mean(0)
        C[y0:y1,x0:x1]=C[y0:y1,x0:x1]*(1-a[...,None])+rgb*a[...,None]; K[y0:y1,x0:x1]=K[y0:y1,x0:x1]*(1-a)+a
    return C,K
def over(im,L): return np.clip(im*(1-L[1][...,None])+L[0],0,255)
if __name__=='__main__':
    T=lambda k,x=960,y=540,kind=1,head=0,arm=0,s=1.,row=0,c='FFFFFFFF',t='',ms=0: f'S{ms} {k} {x} {y} {kind} {head} {arm} {s} {row} {c} {t}'
    CS=[('vuruş',[T(0,s=.6)],50),('zırhlı kişiye',[T(0,arm=1,s=.6)],50),('kafaya',[T(0,head=1,s=1)],50),('öldürünce',[T(0,kind=2)],130),('kafadan',[T(0,kind=2,head=1),T(1,row=1,c='FFFFC24B',t='KAFADAN!')],150),('art arda',[T(0,kind=2),T(1,row=0,c='FFFF8A3C',t='ÜÇÜ BİR ARADA')],160)]
    out=Image.new('RGB',(1920,900),(24,20,32)); from PIL import ImageDraw,ImageFont; import sayfa
    d=ImageDraw.Draw(out)
    for i,(n,l,ms) in enumerate(CS):
        r=dump(l+[f'D{ms}']); L=layer(r[0]); im=over(np.full((1080,1920,3),(70,84,98),'f4'),L); c=Image.fromarray(im.astype('u1')).crop((960-155,540-130,960+155,540+220)); x=10+i*318; out.paste(c,(x,10)); d.text((x+155,376),n,font=sayfa.F(26),fill=(255,255,255),anchor='mm')
    r=dump([T(2,x=2.4,s=1,row=0),T(2,x=-.9,s=.6,row=1),T(3,row=30,ms=0),'D300']); im=over(np.full((1080,1920,3),(70,84,98),'f4'),layer(r[0])); full=Image.fromarray(im.astype('u1')); a=full.crop((960-300,540-300,960+300,540+300)).resize((440,440),Image.LANCZOS); out.paste(a,(10,410)); d.text((230,872),'kurşunun geldiği yön',font=sayfa.F(26),fill=(255,255,255),anchor='mm'); nz=np.argwhere(np.abs(im-[70,84,98]).sum(2)[:,1300:]>30); y0,x0=nz.min(0); y1,x1=nz.max(0); print('name box',x0+1300,y0,x1+1300,y1); b=full.crop((x0+1300-30,y0-30,min(1920,x1+1300+30),y1+30)); b=b.resize((int(b.width*1.5),int(b.height*1.5)),Image.LANCZOS); out.paste(b,(480,430)); d.text((480+b.width//2,430+b.height+30),'silah değişince',font=sayfa.F(26),fill=(255,255,255),anchor='mm'); out.save(H+'/../rn/p_isaret.png')
