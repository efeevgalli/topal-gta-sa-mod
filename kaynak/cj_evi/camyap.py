"""joins the window pictures: cje_cam (rooms seen from the street) and cji_manzara (street seen from the rooms)"""
import numpy as np,json,cv2; from PIL import Image
W,H=2048,1024; im=Image.new('RGB',(W,H),(20,18,24)); C={}
for n,x,y in(('salon',0,0),('salon2',622,0),('koridor',1578,0),('oda',0,520),('mutfak',1216,520)):
    p=np.array(Image.open(f'rn/cam_{n}.png').convert('RGB')).astype('f4'); h,w=p.shape[:2]; yy,xx=np.mgrid[0:h,0:w]
    t=((xx+yy*.55)%(h*1.5))/(h*1.5); r=np.clip(1-abs(t-.5)*6,0,1)*.07; v=1-.22*np.clip((abs(xx/w-.5)*2)**4+(abs(yy/h-.5)*2)**4,0,1); p=p*v[...,None]*1.04; p=p*(1-r[...,None])+np.array((205,222,242))*r[...,None]; im.paste(Image.fromarray(p.clip(0,255).astype('u1')),(x,y)); C[n]=(x/2,y/2,w/2,h/2)
im.save('tx/cje_cam.png'); json.dump(C,open('cam.json','w'))
R=np.random.default_rng(8); S=1024; im=Image.new('RGB',(S,S),(120,150,180)); M={}
for n,x,y,w,h in(('kuzey',0,0,512,480),('kapi',516,0,304,480),('yatak',0,484,512,346),('mutS',516,484,508,322),('mutE',0,834,456,190)):
    p=Image.open(f'rn/man_{n}.png').convert('RGBA'); w0,h0=p.size; a=np.array(p).astype('f4'); al=a[...,3:]/255; yy=np.linspace(0,1,h0)[:,None,None]
    c=sum(cv2.resize(R.normal(0,1,(int(3*2**k),int(5*2**k))).astype('f4'),(w0,h0),interpolation=cv2.INTER_CUBIC)/2**k for k in range(5)); c=np.clip((c-.25)*.9,0,1)[...,None]*.75
    sky=np.array((104,158,222))*(1-yy)+np.array((206,226,240))*yy; sky=sky*(1-c)+np.array((248,248,250))*c; q=a[...,:3]*al+sky*(1-al); q=q*.94+np.array((214,226,238))*.06; im.paste(Image.fromarray(q.clip(0,255).astype('u1')).resize((w,h),Image.LANCZOS),(x,y)); M[n]=(x,y,w,h)
im.save('tx/cji_manzara.png'); json.dump(M,open('man.json','w'))
