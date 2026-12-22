# -*- coding: utf-8 -*-
"""every gun fires with its new sound, at the speed it has in the game"""
import os,wave,subprocess,numpy as np; from PIL import Image,ImageDraw; import sayfa; H=os.path.dirname(os.path.abspath(__file__)); SR=44100; FPS=30
def wav(b,i,hz=SR):
    f=wave.open(f'{H}/kur/ses/GENRL/Bank_{b:03d}/sound_{i+1:03d}.wav'); x=np.frombuffer(f.readframes(f.getnframes()),'<i2').astype(float)/32768; r=f.getframerate(); return np.interp(np.arange(int(len(x)*hz/r))*r/hz,np.arange(len(x)),x)
def put(A,x,t,g=1.,pan=0.):
    i=int(t*SR); x=x[:max(0,A.shape[0]-i)]; A[i:i+len(x),0]+=x*g*min(1,1-pan); A[i:i+len(x),1]+=x*g*min(1,1+pan)
FS={22:(0x34,0x4E,6,7,8),23:(0x4D,0x4C,0x18,0x18,-1),24:(0x35,0x4E,0x15,0x16,8),25:(0x49,0x21,0x15,0x16,0x17),26:(0x4A,0x21,0x15,0x16,0x17),27:(0x1E,0x21,0x15,0x16,0x17),28:(0x1D,0x4F,0,1,2),29:(0x12,0x4F,0,1,2),32:(0x11,0x4F,0,1,2),30:(0x41,0x50,3,4,5),31:(0x19,0x50,3,4,5),33:(0x1A,0x50,3,4,0x17),34:(0x1B,0x50,0x15,0x16,0x17)}
def shot(A,t,w,g=1.):
    a,b,l,r,e=FS[w]; put(A,wav(137,a),t,g); put(A,wav(137,b),t,.8*g); put(A,wav(137,l),t,.7*g,-1); put(A,wav(137,r),t,.7*g,1)
    if e>=0: put(A,wav(137,e),t,.55*g)
L=[('colt45',22,.30,4),('silenced',23,.40,4),('desert_eagle',24,.75,2),('chromegun',25,1.07,2),('sawnoff',26,.30,2),('shotgspa',27,.33,4),('micro_uzi',28,.133,10),('tec9',32,.133,10),('mp5lng',29,.10,13),('ak47',30,.133,10),('m4',31,.133,10),('cuntgun',33,1.2,2),('sniper',34,1.3,1),('minigun',38,.0327,40),('grenade',16,0,1)]
if __name__=='__main__':
    nm={a[0]:(a[1],a[2]) for a in sayfa.A+sayfa.B}; W,HH=1280,720; pl=[]; t=.3
    for n,w,dt,k in L: st=[t+.45+i*dt for i in range(k)]; e=st[-1]+(1.35 if n!='grenade' else 2.2); pl.append((n,w,t,e,st)); t=e
    A=np.zeros((int((t+.3)*SR),2))
    for n,w,a,b,st in pl:
        if n=='minigun':
            for s in range(2): [put(A,wav(137,q)[int(o*SR):],st[0]+s*.72,g,p) for q,g,p,o in((0xF,1,0,0),(0x10,1,0,0),(0xB,.7,-1,0),(0xC,.7,1,0))]
            put(A,wav(137,0x0E),a+.02,.9); put(A,wav(137,0x3F),st[0]+1.44,.9); put(A,wav(137,0x0D),st[0]+1.44,.8)
        elif n=='grenade': [put(A,wav(46,q),st[0],1) for q in(1,2,3,4)]
        else: [shot(A,s,w) for s in st]
    A/=max(1,np.abs(A).max()/.97); f=wave.open(H+'/rn/ses.wav','wb'); f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes((A*32767).astype('<i2').tobytes()); f.close()
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{HH}','-r',str(FPS),'-i','-','-i',H+'/rn/ses.wav','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest',H+'/rn/v_sesler.mp4'],stdin=subprocess.PIPE)
    import cv2; fl=np.zeros((240,240),'f4'); yy,xx=np.mgrid[-1:1:240j,-1:1:240j]; rr=np.hypot(xx,yy); fl=np.clip(1-rr,0,1)**2.2+np.clip(1-np.abs(yy)*14,0,1)*np.clip(1-np.abs(xx),0,1)*.9+np.clip(1-np.abs(xx)*14,0,1)*np.clip(1-np.abs(yy)*1.6,0,1)*.8; fl=np.clip(fl,0,1)[...,None]
    for j,(n,w,a,b,st) in enumerate(pl):
        i=Image.open(f'{H}/rn/ic_{n}.png').convert('RGBA'); i=i.crop(i.getbbox()); k=min(760/i.width,330/i.height); i=i.resize((int(i.width*k),int(i.height*k)),Image.LANCZOS); al=np.array(i)[...,3]; col=al[:,:12].max(1); my=int(np.argwhere(col>40).mean()); o_=Image.new('RGBA',(i.width+160,i.height+240)); o_.paste(i,(80,120)); i=o_; my+=120; cx_,cy_=i.width*.8,i.height*.6; bg=Image.new('RGB',(W,HH),(24,20,32)); d=ImageDraw.Draw(bg); d.rounded_rectangle((60,60,W-60,HH-60),24,fill=(44,37,58)); d.text((110,560),nm[n][0],font=sayfa.F(64,700),fill=(255,255,255)); d.text((114,526),nm[n][1],font=sayfa.F(26,400),fill=(176,160,200)); d.text((W-110,590),f'{j+1}/{len(pl)}',font=sayfa.F(28,400),fill=(176,160,200),anchor='rm')
        for q in range(int(round(a*FPS)),int(round(b*FPS))):
            t=q/FPS; past=[s for s in st if s<=t+1e-6]; e=t-past[-1] if past else 9; r=np.exp(-e/.07) if e<.5 and n!='grenade' else 0; im=bg.copy(); g=i.rotate(-7*r,Image.BICUBIC,center=(cx_,cy_)) if r>.03 else i; an=np.radians(7*r) if r>.03 else 0; mx_=cx_+(80-cx_)*np.cos(an)-(my-cy_)*np.sin(an); my_=cy_+(80-cx_)*np.sin(an)+(my-cy_)*np.cos(an); x=(W-i.width)//2+int(30*r); y=290-i.height//2-int(6*r); im.paste(g,(x,y),g)
            v=np.asarray(im).copy()
            if e<.045 and n not in('grenade',): s=240 if n!='silenced' else 120; F=cv2.resize(fl,(s,s))[...,None]; x0,y0=max(0,int(x+mx_)-s//2-6),int(y+my_)-s//2; F=F[:, max(0,-(int(x+mx_)-s//2-6)):]; R=v[max(0,y0):y0+s,x0:x0+F.shape[1]]; F=F[max(0,-y0):][:R.shape[0]]; R[:]=np.clip(R*(1-F)+F*np.array([255,232,190]),0,255).astype('u1')
            if n=='grenade' and 0<=e<.5: v=np.clip(v*(1-.8*np.exp(-e/.09))+np.array([255,190,110])*.8*np.exp(-e/.09),0,255).astype('u1')
            p.stdin.write(v.tobytes())
    p.stdin.close(); p.wait(); print('seconds',round(pl[-1][3],1),os.path.getsize(H+'/rn/v_sesler.mp4'))
