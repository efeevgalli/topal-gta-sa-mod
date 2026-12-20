"""the same clothes for the bosses' cutscene pictures; wounds and other differences of the cutscene picture are kept"""
import os,numpy as np,cv2; from PIL import Image
from pedcut import crd,C; from txdlib import textures,decode; import mkped
MAP=dict(cshernandez='hern',csjizzy='jizzy',cspulaski='pulaski',csryder='ryder2',cssmoke='smoke',cssmokevest='smokev',cssmokevest2='smokev',cstbone='tbone',cstenpenny='tenpen')
def job(k):
    m=MAP[k]; b=crd(k+'.txd'); n=max(textures(b),key=lambda x:x['w']*x['h']); a=np.array(decode(b,n).convert('RGB')).astype('f4'); o=np.array(Image.open(f'orig/{m}__{m}.png').convert('RGB')).astype('f4'); w=np.array(Image.open(f'new/{m}__{m}.png').convert('RGB')).astype('f4')
    d=a-o; s=cv2.GaussianBlur(np.abs(d).max(2),(0,0),1.5); M=(s>20).astype('u1'); M=cv2.morphologyEx(M,cv2.MORPH_OPEN,np.ones((3,3),'u1')); M=cv2.GaussianBlur(cv2.dilate(M,np.ones((3,3),'u1')).astype('f4'),(0,0),1); up=lambda q:cv2.resize(q,(w.shape[1],w.shape[0]),interpolation=cv2.INTER_CUBIC)
    r=w+up(d)*up(M)[...,None]; Image.fromarray(r.clip(0,255).astype('u1')).save(f"new/{k}__{n['name']}.png"); Image.fromarray(a.astype('u1')).save(f"orig/{k}__{n['name']}.png"); mkped.rd=lambda f,t:crd(f); x=mkped.make(k); return k,x[1],x[2],round(float((M>.5).mean())*100,1)
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(6) as ex: print(*ex.map(job,MAP),sep='\n')
    L=[]
    for k in('csmafgoon1_maffa','csmafgoon2_maffb','cspolicesa','csblue2','csblue3','cstriboss','cswmori','csbmybu'):
        b=crd(k+'.txd'); n=max(textures(b),key=lambda x:x['w']*x['h']); print(k,[(x['name'],x['w'],x['h']) for x in textures(b)][:5]); L.append(decode(b,n).convert('RGB'))
    T=[Image.open(f'new/{k}__'+next(f for f in os.listdir('new') if f.startswith(k+'__')).split('__')[1]).convert('RGB') for k in MAP]; o=Image.new('RGB',(9*210,424))
    for i,x in enumerate(T): o.paste(x.resize((208,208)),(i*210,0))
    for i,x in enumerate(L): o.paste(x.resize((208,208)),(i*210,212))
    o.save('z.png')
