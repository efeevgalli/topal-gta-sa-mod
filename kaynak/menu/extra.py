"""Masked dog picture, title collage, menu backgrounds and the menu preview"""
from ink import *
from PIL import ImageEnhance
def dog():
    im=Image.open('MASAUSTU/topal/logo.jpg').convert('RGB').resize((1800,1800),Image.LANCZOS); t=open(os.path.dirname(H)+'/build.py').read(); i=t.index('.polygon([',t.index('def dog'))+9; P=eval(t[i:t.index(']',i)+1]); k=Image.new('L',(900,900)); ImageDraw.Draw(k).polygon(P,fill=255); k=k.resize((1800,1800),Image.LANCZOS).filter(ImageFilter.GaussianBlur(7)).point(lambda v:max(0,min(255,(v-120)*12)))
    a=cv2.bilateralFilter(np.array(im),15,40,12); a=cv2.pyrMeanShiftFiltering(a,14,22); a=cv2.medianBlur(a,9).astype('f4'); h=cv2.cvtColor((a/255),cv2.COLOR_RGB2HSV); h[...,1]=np.clip(h[...,1]*1.35,0,1); v=np.clip((h[...,2]-.06)*1.25,0,1); q=np.round(v*6)/6; h[...,2]=cv2.GaussianBlur(q*.75+v*.25,(0,0),1.2); a=cv2.cvtColor(h,cv2.COLOR_HSV2RGB)*255
    g=cv2.cvtColor(np.array(im),cv2.COLOR_RGB2GRAY).astype('f4')/255; d=cv2.GaussianBlur(g,(0,0),3.5)-cv2.GaussianBlur(g,(0,0),9); ln=ss(-d,.035,.06)[...,None]*.9; a=a*(1-ln)+INK*ln; m=np.array(k).astype('f4')/255; e=np.array(grow(k,11)); o=Image.new('RGBA',(1800,1800)); o.paste(Image.new('RGBA',o.size,(20,10,28,255)),(0,0),Image.fromarray(e)); o.paste(Image.fromarray(a.clip(0,255).astype('u1')).convert('RGBA'),(0,0),k); return o.crop(o.getbbox())
def dogscene():
    im=backdrop('plain',(186,120,240),(70,30,140)); d=dog(); d=d.resize((1900,int(d.height*1900/d.width)),Image.LANCZOS); sh=Image.new('RGBA',d.size,(40,16,86,255)); im.paste(sh,(1660,300),d.getchannel('A')); im.paste(d,(1580,240),d); im=im.resize((1920,1080),Image.LANCZOS); lg=logo(430); im.paste(lg,(120,1080-lg.height-138),lg); im.save(H+'/pv/dog.png')
def art(n): return Image.open(f'{H}/pv/{n}_raw.png').convert('RGB')
def title():
    W,HH=2048,1152; im=Image.new('RGB',(W,HH),(0,0,0))
    # centre x,y, w,h, tilt, scene, crop centre x,y, crop width (in 1920x1080 units)
    T=[(330,250,290,330,-3,'lean',880,230,420),(650,200,320,260,2,'deagle',1150,420,900),(1010,190,360,250,-1,'back',1180,420,760),(1370,200,310,270,3,'sign',1200,420,760),(1690,260,270,350,-3,'cops',1290,400,560),(290,560,310,250,2,'hood',960,420,1000),(1760,590,280,260,3,'uzi',1000,480,820),(360,850,330,290,-3,'nrg',960,500,1150),(700,905,320,240,2,'drive',900,520,1300),(1040,925,330,230,-2,'bmx',1000,560,1250),(1390,900,330,260,2,'desk',1250,480,900),(1700,890,250,300,-2,'face',1230,420,700),(1600,560,10,10,0,'ak',1,1,10)]
    for x,y,w,h,a,n,cx,cy,cw in T[:-1]:
        ch=cw*h/w; src=art(n); b=(cx-cw/2,cy-ch/2,cx+cw/2,cy+ch/2); dx=min(0,1920-b[2])-min(0,b[0]); dy=min(0,1080-b[3])-min(0,b[1]); c=src.crop((int(b[0]+dx),int(b[1]+dy),int(b[2]+dx),int(b[3]+dy))).resize((w*2,h*2),Image.LANCZOS).convert('RGBA'); c=c.rotate(a,expand=True,resample=Image.BICUBIC).resize((int((w+abs(a)*h/57)*1.0),int((h+abs(a)*w/57)*1.0)),Image.LANCZOS); im.paste(c,(x-c.width//2,y-c.height//2),c)
    g=logo(780); im.paste(g,(W//2-g.width//2,HH//2-g.height//2-5),g); from PIL import ImageFont; f=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',20); ImageDraw.Draw(im).text((W//2,HH-42),'Hayran yapımı, ticari olmayan mod. Rockstar Games ile bağlantısı yoktur.',fill=(150,140,165),font=f,anchor='mm'); im.save(H+'/pv/title.png')
def back(n,out,dim=.42,flip=False,main=False):
    a=np.array(art(n)).astype('f4'); 
    if flip: a=a[:,::-1]
    if main: a=np.concatenate([a[:,330:0:-1],a[:,:-330]],1)   # figure clear of the centred menu text
    if not main: a=np.concatenate([a[:,190:0:-1],a[:,:-190]],1)
    g=a.mean(2,keepdims=True); t=np.array((.92,.74,1.22),'f4'); a=(a*.62+g*t*.38); x=np.linspace(0,1,1920)[None,:,None]; y=np.linspace(0,1,1080)[:,None,None]
    c0=1-.60*np.exp(-((x-.5)/.15)**2)
    k=(.10+.90*ss(x,.56,.76)) if main else dim*1.25*c0*(.45+.55*ss(x,.15,.85)); k=k*(1-.45*ss(y,.70,1.0))*(1-.25*ss(1-y,.8,1.)); a=a*k+np.array((14,6,30),'f4')*(1-k); im=Image.fromarray(a.clip(0,255).astype('u1'))
    if main: lg=logo(470); im.paste(lg,(96,1080-lg.height-90),lg)
    im.save(f'{H}/pv/{out}.png')
def txt(im,s,x,y,sc,col,font='font1',align='c',edge=3):
    """game text: sc = letter height in 448-line units"""
    k=1080/448; f=FT[font]; w0=f.width//16; h0=f.width*40/512; L=[]; hh=int(sc*k)
    for ch in s:
        r,c=divmod(ord(ch)-32,16); g=f.crop((c*w0,int(r*h0),(c+1)*w0,int((r+1)*h0))); b=g.getbbox(); L.append(None if ch==' ' or b is None else g.crop((b[0],0,b[2],g.height)).resize((max(1,int((b[2]-b[0])*hh/h0)),hh),Image.LANCZOS))
    W=sum(hh//3 if g is None else g.width+hh//14 for g in L); m=Image.new('L',(W+20,hh+20)); q=10
    for g in L:
        if g is None: q+=hh//3
        else: m.paste(g,(q,10),g); q+=g.width+hh//14
    X=int(x*3-(W/2 if align=='c' else 0)); Y=int(y*k); im.paste(Image.new('RGB',m.size,(0,0,0)),(X,Y),grow(m,edge)); im.paste(Image.new('RGB',m.size,col),(X,Y),m)
def sprite(f,n,k):
    """original arrow / mouse shape redrawn at k times the size in our colours"""
    b=open(G+'/models/'+f,'rb').read(); i=np.array(decode(b,next(t for t in textures(b) if t['name'].lower()==n)).convert('RGBA')).astype('f4'); h,w=i.shape[:2]; up=lambda a,lo,hi:ss(cv2.GaussianBlur(cv2.resize(a,(w*k,h*k),interpolation=cv2.INTER_CUBIC),(0,0),k*.45),lo,hi); a=up(i[...,3]/255,.42,.58); lum=i[...,:3].mean(2)/255
    fill=up(np.where(i[...,3]>128,lum if n=='arrow' else 1-lum,0.),.30,.45) if n=='arrow' else up(np.where(i[...,3]>128,1-lum,0.),.42,.58); t=np.linspace(0,1,h*k)[:,None,None]; g=np.array(CYAN)*(1-t)+np.array(VIO)*t; edge=np.array((12,7,18.) if n=='arrow' else (255,255,255.)); c=edge*(1-fill[...,None])+g*fill[...,None]; return Image.fromarray(np.dstack([c,a*255]).clip(0,255).astype('u1'),'RGBA')
def menu(bg,ttl,items,sel,out):
    im=Image.open(f'{H}/pv/{bg}.png').convert('RGB'); txt(im,ttl,40,28,38,(120,222,246),'font2','l',4)
    for i,t in enumerate(items): txt(im,t,320,170+30*i,20,(120,222,246) if i==sel else (178,146,226))
    s=sprite('fronten1.txd','arrow',4); s=s.resize((44,88),Image.LANCZOS); im.paste(s,(760,int((170+30*sel)*1080/448)-24),s); m=sprite('fronten_pc.txd','mouse',4).resize((52,52),Image.LANCZOS); im.paste(m,(1180,int((188+30*sel)*1080/448)),m)
    im.save(f'{H}/pv/{out}.png')
def raw(n,s): ink(n,s,lo=False); os.replace(f'{H}/pv/{n}.png',f'{H}/pv/{n}_raw.png'); im=Image.open(f'{H}/pv/{n}_raw.png'); lg=logo(430); im.paste(lg,(120,1080-lg.height-138),lg); im.save(f'{H}/pv/{n}.png'); return n
if __name__=='__main__':
    a=sys.argv[1:]; SC=specs()
    if a and a[0]=='ink':
        ns=a[1:] or list(SC)
        with ProcessPoolExecutor(min(4,len(ns))) as ex: print(list(ex.map(raw,ns,[SC[n] for n in ns])))
    dogscene(); title(); back('ak','back8',main=True); back('deagle','back3'); back('face','back2'); back('sign','back5'); back('cops','back4'); back('back','back7'); back('nrg','back6')
    menu('back8','Main Menu',['START GAME','OPTIONS','QUIT GAME'],0,'menu_main'); menu('back3','Options',['CONTROLLER SETUP','AUDIO SETUP','DISPLAY SETUP','LANGUAGE','BACK'],1,'menu_options')
