# -*- coding: utf-8 -*-
from hud import *; import hud
art.LOW.update({'?':(5,11)})
b_=open(art.G+'/models/hud.txd','rb').read(); TX={t['name']:decode(b_,t).convert('RGBA') for t in textures(b_)}
VIO=(128,60,214); BLU=(44,108,220); RED=(222,44,66); GRN=(40,168,96); GLD=(240,160,40); BRN=(150,104,60); DRK=(40,22,66)
LET={'radar_ZERO':('z',VIO),'radar_WOOZIE':('w',RED),'radar_TorenoRanch':('t',BRN),'radar_TORENO':('t',VIO),'radar_THETRUTH':('tt',GRN),'radar_SWEET':('s',VIO),'radar_RYDER':('r',VIO),'radar_OGLOC':('og',VIO),'radar_MCSTRAP':('mc',VIO),'radar_MADDOG':('d',VIO),'radar_CRASH1':('c',BLU),'radar_CESARVIAPANDO':('cv',VIO),'radar_CATALINAPINK':('c',(255,86,170)),'radar_BIGSMOKE':('bs',VIO),'radar_school':('s',RED),'radar_north':('n',DRK),'radar_cash':('$',GRN),'radar_qmark':('?',GLD)}
N=64; K=8
def letter(t,c):
    s=N*K; L=Image.new('RGBA',(s,s)); d=ImageDraw.Draw(L); d.ellipse([s*.03,s*.03,s*.97,s*.97],fill=BK+(255,)); d.ellipse([s*.10,s*.10,s*.90,s*.90],fill=c+(255,)); h=int(s*(.52 if len(t)==1 else .40)); g=art.glyphs(t,h=None,gap=.04); g=g.crop(g.getbbox()); k=h/g.height; k=min(k,s*.66/g.width); g=g.resize((int(g.width*k),int(g.height*k)),Image.LANCZOS); L.paste(Image.new('RGBA',g.size,(255,255,255,255)),((s-g.width)//2,(s-g.height)//2),g); return L.resize((N,N),Image.LANCZOS)
def smooth(i,blk=BK,lite=False):
    q_=Image.new('RGBA',(18,18)); q_.paste(i,(1,1)); a=np.array(q_); al=a[...,3]>110; px=a[al][:,:3].astype('f4'); u_=np.unique(px//20,axis=0); k=min(7,len(u_)); _,lb,ce=cv2.kmeans(px,k,None,(3,40,.5),4,cv2.KMEANS_PP_CENTERS); cls=np.full(al.shape,k); cls[al]=lb.ravel(); S=N*4; one=[cv2.GaussianBlur(cv2.resize((cls==j).astype('f4'),(S,S),interpolation=cv2.INTER_CUBIC),(0,0),S/18*.42) for j in range(k+1)]; q=np.argmax(one,0); ce=[((206,190,246) if lite else blk) if c.sum()<45 else tuple(np.clip((c-c.mean())*1.15+c.mean()*1.06+4,0,255)) for c in ce]; cc=np.array(ce+[blk],'f4')[q]; o=np.dstack([cc,(q<k)*255.]).clip(0,255).astype('u1'); m=o[...,3]>0; big=cv2.dilate(m.astype('u1'),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(13,13) if lite else (7,7)))>0; o[big&~m]=blk+(255,); return Image.fromarray(o).resize((N,N),Image.LANCZOS)
def centre():
    s=N*K; L=Image.new('RGBA',(s,s)); d=ImageDraw.Draw(L); c=s/2
    for k,f in((1.40,BK),(1,(255,255,255))): r=s*.30*k; d.polygon([(c,c-r*1.12),(c+r*.80,c+r*.86),(c,c+r*.42),(c-r*.80,c+r*.86)],fill=f+(255,))
    return L.resize((N,N),Image.LANCZOS)
def cj():
    s=N*K; L=Image.new('RGBA',(s,s)); d=ImageDraw.Draw(L); d.ellipse([s*.03,s*.03,s*.97,s*.97],fill=BK+(255,)); m=Image.new('L',(s,s)); ImageDraw.Draw(m).ellipse([s*.09,s*.09,s*.91,s*.91],fill=255); f=Image.open('pv/face.png').convert('RGBA'); w=f.width; f=f.crop((int(w*.1),0,int(w*.9),int(w*.8))).resize((s,s),Image.LANCZOS); L.paste(f,(0,0),m); return L.resize((N,N),Image.LANCZOS)
def waypoint():
    s=N*K; L=Image.new('RGBA',(s,s)); d=ImageDraw.Draw(L); c=s/2
    for r,f in((.47,BK),(.39,(255,86,170)),(.23,BK),(.15,(255,255,255))): d.ellipse([c-s*r,c-s*r,c+s*r,c+s*r],fill=f+(255,))
    return L.resize((N,N),Image.LANCZOS)
def allb():
    o={}
    for n,i in TX.items():
        if not n.startswith('radar_'): continue
        o[n]=letter(*LET[n]) if n in LET else centre() if n=='radar_centre' else cj() if n=='radar_CJ' else waypoint() if n=='radar_waypoint' else smooth(i,lite=n in('radar_boatyard','radar_barbers'))
    return o
if __name__=='__main__':
    o=allb(); import pickle; pickle.dump({k:(v.size,v.tobytes()) for k,v in o.items()},open('out/blips.pkl','wb')); S=Image.new('RGB',(12*130,-(-len(o)//12)*130),(74,46,122)); d=ImageDraw.Draw(S)
    for k,(n,i) in enumerate(o.items()): j=i.resize((110,110),Image.LANCZOS); S.paste(j,(k%12*130+8,k//12*130+16),j); d.text((k%12*130+4,k//12*130+2),n[6:],fill='white')
    S.save('sheet4.png')
