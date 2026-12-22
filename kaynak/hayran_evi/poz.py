"""posed Topal figures for the statue and the shelf; the pictures of the clothes go into one small atlas"""
import sys; sys.argv=['x']
from rw import *; import io,contextlib
from PIL import Image
with contextlib.redirect_stdout(io.StringIO()): from common import *; P=allanim()
L=[('heykel','riot/riot_angry',.35),('f0','cop_ambient/coplook_loop',.45),('f1','riot/riot_angry',.6),('f2','uzi/uzi_crouchfire',.2),('f3','ghands/gsign3',.45),('f4','bikes/bikes_ride',.4)]
o={}; at=Image.new('RGB',(1024,512)); cell={}
for n,a,t in L:
    an=P[a]; T=max(x[1][-1] for x in an.values()); M=A.world(an,T*t); V=[];U=[];F=[];k=0;R_=[]
    for p in topal(M):
        s=p['name']
        if s not in cell:
            i=len(cell); w=dict(head=(0,0,256,256),shirt=(256,0,512,512),legs=(768,0,256,256),arms=(768,256,256,256),hair=(0,256,256,256))[s]; im=Image.fromarray(np.array(p['tex'])).convert('RGBA'); bg=Image.new('RGBA',im.size,(30,24,24,255)); bg.alpha_composite(im); at.paste(bg.convert('RGB').resize(w[2:],Image.LANCZOS),w[:2]); cell[s]=w
        x,y,w,h=cell[s]; u=np.clip(p['uv'],0.004,.996); V.append(p['V'][:,[0,1,2]]); U.append(np.c_[(x+u[:,0]*w)/1024,(y+u[:,1]*h)/512]); F.append(p['tri']+k); R_.append((s,len(p['tri']))); k+=len(p['V'])
    V=np.concatenate(V); V=V-[(V[:,0].min()+V[:,0].max())/2,(V[:,1].min()+V[:,1].max())/2,V[:,2].min()]; o[n+'_V'],o[n+'_U'],o[n+'_F']=V,np.concatenate(U),np.concatenate(F); (o.__setitem__(n+'_R',np.array([c for _,c in R_])),o.__setitem__('names',np.array([c for c,_ in R_])),print(R_)); print(n,len(V),len(o[n+'_F']),V.max(0).round(2),V.min(0).round(2))
at.save('tx/tev_figur.png'); np.savez('poz.npz',**o)
