"""the five outfits on shop dummies: posed parts + one picture for all of them -> evf/kman.npz, evf/tx/tev_manken.png"""
import warnings; warnings.filterwarnings('ignore')
import sys; sys.path.insert(0,'ui')
from kiypv import *; from common import allanim
L=allanim(); PO={1:('ped/idle_stance',.0),2:('ped/idle_stance',.6),3:('cop_ambient/coplook_loop',.45),4:('ped/idle_stance',.3),5:('riot/riot_angry',.6)}
MC=(196,190,206); at=Image.new('RGB',(2048,1024),MC); org=lambda k:(((k-1)%2)*1024,((k-1)//2)*341)
def grey(im):
    a=np.array(im.convert('RGB'),float); d=a[...,0]-a[...,2]; l=a.mean(2); m=(d>12)&(d<112)&(a[...,0]>a[...,1]); a[m]=np.array(MC)*np.clip(l[m]/150,.55,1.05)[:,None]; return Image.fromarray(a.astype('u1'))
R={}
for k in range(1,6):
    x,y=org(k); u=Image.open(f'kiy/{k}_ust.png').convert('RGB'); a=Image.open(f'kiy/{k}_alt.png').convert('RGB')
    if k==2: a=grey(a) if 0 else a; b=np.array(a); b[216:]=np.array(grey(a))[216:]; a=Image.fromarray(b)
    at.paste(u.resize((680,340),Image.LANCZOS),(x,y)); at.paste(a.resize((340,340),Image.LANCZOS),(x+682,y)); R[k,'shirt']=(x,y,680,340); R[k,'legs']=(x+682,y,340,340)
x,y=org(6); at.paste(grey(Image.open('kiy/maske.png')).resize((340,340),Image.LANCZOS),(x,y)); at.paste(Image.open('kiy/5_sapka.png').convert('RGB').resize((168,340),Image.LANCZOS),(x+342,y)); b=rf('capnbandgang.txd'); at.paste(grey(Image.fromarray(np.array(decode(b,next(textures(b)))))).resize((340,170),Image.LANCZOS),(x+514,y)); at.paste((34,30,42),(x+514,y+180,x+560,y+226)); at.paste(MC,(x+570,y+180,x+616,y+226))
R[5,'head']=(x,y,340,340); R[5,'hair']=(x+342,y,168,340); R[5,'arms']=(x+514,y,340,170); PL=((x+593)/2048,(y+203)/1024); DK=((x+537)/2048,(y+203)/1024); at.save('evf/tx/tev_manken.png'); o={}
for k in range(1,6):
    an=L[PO[k][0]]; T=max(q[1][-1] for q in an.values()); M=A.world(an,T*PO[k][1]); P=parts(k,M); V=np.concatenate([p[0] for p in P]); c=[(V[:,0].min()+V[:,0].max())/2,0,V[:,2].min()]; ft=np.concatenate([p[0] for s,p in zip(BASE,P) if s=='legs']); c[0]=(ft[:,0].min()+ft[:,0].max())/2; c[1]=(ft[:,1].min()+ft[:,1].max())/2
    for s,p in zip(BASE,P):
        if s=='hair' and k<5: continue
        uv=np.clip(p[2],.003,.997)
        if (k,s) in R: x,y,w,h=R[k,s]; uv=np.c_[(x+uv[:,0]*w)/2048,(y+uv[:,1]*h)/1024]
        else: uv=np.tile(DK if (k==3 and s=='arms') else PL,(len(uv),1))
        o[f'{k}_{s}_V'],o[f'{k}_{s}_U'],o[f'{k}_{s}_F']=p[0]-c,uv,p[3]
    print(k,(V-c).min(0).round(2),(V-c).max(0).round(2))
for k in range(1,6): g=geos(rf(FILES[k]['shirt'][0]+'.dff'))[0][2]; x,y,w,h=R[k,'shirt']; uv=np.clip(g['uv'],.003,.997); o[f'r{k}_shirt_V']=g['V'][:,[1,0,2]]*1.; o[f'r{k}_shirt_U']=np.c_[(x+uv[:,0]*w)/2048,(y+uv[:,1]*h)/1024]; o[f'r{k}_shirt_F']=g['tri']
np.savez('evf/kman.npz',**o)
