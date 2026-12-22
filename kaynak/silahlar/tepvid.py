# -*- coding: utf-8 -*-
"""before / after: the three reaction scenes with sounds and the marks of the add-on"""
import os,sys,subprocess,wave,numpy as np,cv2; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/asi']; from PIL import Image,ImageDraw; import sayfa,sesvid as S,isaret as Q
SR=S.SR; W,HH=1280,720; PW,PH=600,540; Y0=110; KW,KH=400,470
def proj(p,c,yaw,sc,tilt=16):
    a=np.radians(yaw); b=np.radians(tilt); Rz=np.array([[np.cos(a),np.sin(a),0],[-np.sin(a),np.cos(a),0],[0,0,1]]); F=np.diag([-1.,1,1]); Rx=np.array([[1,0,0],[0,np.cos(b),np.sin(b)],[0,-np.sin(b),np.cos(b)]]); q=(Rx@F@Rz)@(np.array(p,float)-c); return KW/2+q[0]*sc,KH/2-q[2]*sc
SCN=[('govde','Gövdeye üç kurşun',[(15,30,(0,.15,1.30)),(22,30,(0,.15,1.35)),(29,30,(.08,.15,1.40))],50,(0,0,.92),205,105),('bacak','Koşarken bacağa kurşun',[(33,30,(-.12,.1,.55))],62,(0,0,.85),190,165),('kafa','Kafadan vuruş',[(24,24,(.03,.1,1.68))],70,(0,-.35,.8),150,100)]
T=lambda k,kind=1,head=0,s=1.,row=0,c='FFFFFFFF',t='',ms=0: f'S{ms} {k} 960 540 {kind} {head} 0 {s} {row} {c} {t}'
def marks(name,ev,n):
    L=[];o=[]
    for k in range(n):
        ms=int(k*1000/30)+1
        for f,w,p in ev:
            if f==k: L+=[T(0,2,1,ms=ms),T(1,row=1,c='FFFFC24B',t='KAFADAN!',ms=ms)] if name=='kafa' else [T(0,s=.6,ms=ms)]
        L.append(f'D{ms+8}')
    R=Q.dump(L); assert len(R)==n; return R
def main():
    seq=[];snd=[];t=0.
    for i,(n,ti,ev,yaw,c,sc,N_) in enumerate(SCN):
        for sp in(1,3): seq.append((i,sp,t)); snd+=[(t+f*sp/30,w,sp,n) for f,w,p in ev]; t+=N_*sp/30 if sp==1 else (min(N_,75 if n!='bacak' else 70)*sp)/30
    A=np.zeros((int(t*SR)+SR,2))
    for a,w,sp,n in snd:
        S.shot(A,a,w,.8 if sp==1 else .5); S.put(A,S.wav(137,0x13),a+.03,.8 if sp==1 else .5)
        if n=='kafa': S.put(A,S.wav(137,0x14),a+.05,.8 if sp==1 else .5)
    A/=max(1,np.abs(A).max()/.97); f=wave.open(H+'/rn/tep.wav','wb'); f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes((A[:int(t*SR)]*32767).astype('<i2').tobytes()); f.close()
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{HH}','-r','30','-i','-','-i',H+'/rn/tep.wav','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k',H+'/rn/v_tepki.mp4'],stdin=subprocess.PIPE); k_=PH/KH; ww=int(KW*k_)+0; X=[(W//2-ww-20),(W//2+20)]; cnt=0
    for i,sp,_ in seq:
        n,ti,ev,yaw,c,sc,N_=SCN[i]; I=np.load(f'{H}/rn/s_{n}.npy',mmap_mode='r'); M=marks(n,ev,N_); bg=Image.new('RGB',(W,HH),(24,20,32)); d=ImageDraw.Draw(bg); d.text((W//2,34),ti+('' if sp==1 else '  ·  ağır çekim'),font=sayfa.F(34,700),fill=(255,194,75),anchor='mm')
        for x,l,q in((X[0],'ESKİ',(176,160,200)),(X[1],'YENİ',(72,214,240))): d.text((x+ww//2,84),l,font=sayfa.F(28,700),fill=q,anchor='mm')
        d.text((W//2,690),'Kemikleri eklentinin kendi kodu oynatıyor; sahne canlandırmadır, oyun içi kayıt değildir.',font=sayfa.F(18,400),fill=(176,160,200),anchor='mm'); B=np.asarray(bg); K=range(N_ if sp==1 else min(N_,75 if n!='bacak' else 70))
        for k in K:
            v=B.copy()
            for s in(0,1):
                im=cv2.resize(np.asarray(I[2*k+s]),(ww,PH),interpolation=cv2.INTER_AREA if k_<1 else cv2.INTER_LINEAR).astype('f4')
                for f,w,pt in ev:
                    if f<=k<f+2:
                        px,py=[z*k_ for z in proj(pt,np.array(c),yaw,sc)]; L=np.zeros((PH,ww),'f4'); cv2.line(L,(0,int(py-6)),(int(px),int(py)),1.,2 if s==0 else 4,cv2.LINE_AA); L=cv2.GaussianBlur(L,(0,0),1.+s)*(.55 if s==0 else 1.1)/(1+k-f); im=im+L[...,None]*np.array([255,255,255] if s==0 else [255,190,80],'f4')
                if s==1 and len(M[k]):
                    f,w,pt=[e for e in ev if e[0]<=k][-1]; px,py=[z*k_ for z in proj(pt,np.array(c),yaw,sc)]; C,A_=Q.layer(M[k]); r=1.1; 
                    MT=np.array([[r,0,px-960*r],[0,r,py-540*r]],'f4'); im=im*(1-cv2.warpAffine(A_,MT,(ww,PH))[...,None])+cv2.warpAffine(C,MT,(ww,PH))
                v[Y0:Y0+PH,X[s]:X[s]+ww]=np.clip(im,0,255).astype('u1')
            b=v.tobytes(); [p.stdin.write(b) for _ in range(sp)]; cnt+=sp
    p.stdin.close(); p.wait(); print('seconds',cnt/30,t,os.path.getsize(H+'/rn/v_tepki.mp4'))
main()
