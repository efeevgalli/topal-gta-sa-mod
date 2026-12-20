"""cutscene versions of the friends: the same design drawn on the cutscene picture itself (same sheet layout)"""
import os,sys,numpy as np,cv2; from PIL import Image
from pedcut import crd; from txdlib import textures,decode; import pk,mkped,friends as F
mkped.OUT='outf'
MAP=dict(csbigbear='bb',csbigbearthin='bbthin',cscatalina='cat',cscesar='cesar',csdwayne='dwayne',csemmet='emmet',csgrove1='fam3',csjethro='jethro',cskentpaul='paul',csmaccer='maccer',csmadddogg='maddogg',csogloc='ogloc',csrosenberg='rose',cssuzie='suzie',cssweet='sweet',cstorino='torino',cstriada='tri',cstriada2='tri2',cstriada3='tri',cstruth='truth',cswoozie='wuzimu',cszero='zero')
def tri(p,a=F.LAC,b=F.RD):
    dot=p.r((45.5,470,49.5,477)); t=cv2.GaussianBlur((~p.skin()&(p.lum<90)).astype('f4'),(0,0),1.2)*(1-dot); p.dye(F.L(p,0)*t,a,.6,hi=1.6).dye(p.r((0,0,139,94))*t,b,.6,hi=1.6); p.put(F.ejd(b=a),'B',1.32,.25).put(F.ic('ejder',F.G,a),'F',1.35,.065,cx=.095)
FN=dict(tri=('suzie',tri),tri2=('suzie',lambda p:tri(p,F.RD,F.LAC)))
def job(k):
    v=MAP[k]; m,fn=FN.get(v) or (v,F.J[v]); b=crd(k+'.txd'); n=max(textures(b),key=lambda x:x['w']*x['h']); im=decode(b,n).convert('RGB'); im.save(f"orig/{k}__{n['name']}.png")
    import maps; q=dict(maps.maps(m)); q['name']=n['name']; assert (q['w'],q['h'])==(n['w']*4,n['h']*4),(k,q['w'],n['w']); pk.maps=lambda _:q; p=pk.Ped(k); p.m=m; fn(p); p.m=k; p.save(); mkped.rd=lambda f,t:crd(f); x=mkped.make(k); return k,x[1],x[2],[z['name'] for z in textures(b)]
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(8) as ex: print(*ex.map(job,MAP),sep='\n')
    L=[(k,'new') for k in MAP]+[(k,'o') for k in('cskendl','csgrove1','cstriada','cstriada2','csemmet','cskentpaul','cstriboss','fam4','fam5','csclaude')]; o=Image.new('RGB',(11*180,3*196))
    for i,(k,t) in enumerate(L):
        b=crd(k+'.txd'); n=max(textures(b),key=lambda x:x['w']*x['h']); im=Image.open(f"new/{k}__{n['name']}.png") if t=='new' else decode(b,n).convert('RGB'); o.paste(im.resize((178,194)),(i%11*180,i//11*196))
        if t=='o': print(k,[(z['name'],z['w'],z['h']) for z in textures(b)])
    o.save('z.png')
