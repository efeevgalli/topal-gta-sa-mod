import warnings; warnings.filterwarnings('ignore')
import sys,numpy as np, verify as v, anim as A; from scene import cj,geo,tex,over; from PIL import Image; from concurrent.futures import ProcessPoolExecutor
def topal(M):
    o=[]
    for s,(m,t) in v.E.NAMES.items(): g,_=v.GG[m]; P,N=A.play(g,M); o.append((P[:,[1,0,2]],N[:,[1,0,2]],g['uv'],g['tri'],v.tx(t)))
    return o
def cjp(M):
    body=over(tex('player_torso','torso'),tex('tshirtwhite')); o=[]
    for f,im in(('head',tex('player_face')),('tshirt',body),('hands',body),('jeans',over(tex('player_legs','legs'),tex('jeansdenim')))): g=geo(f); P,N=A.play(g,M); o.append((P[:,[1,0,2]],N[:,[1,0,2]],g['uv'],g['tri'],np.array(im.convert('RGBA'))))
    return o
AN=['ped/idle_stance','ped/idle_armed','python/python_fire','rifle/rifle_fire','uzi/uzi_fire','ped/gun_stand']
if __name__=='__main__':
    v.GG=v.load(); L=A.load(); print(len(L),[k for k in L if 'fire' in k][:14]); J=[]
    for n in AN:
        M=A.world(L[n],.1); h=M[A.ids.index(24)][3,:3]; hl=M[A.ids.index(34)][3,:3]; print(n,'head',M[A.ids.index(5)][3,:3].round(2),'rhand',h.round(2),'lhand',hl.round(2)); c=h[[1,0,2]]
        J+=[(topal(M),30,(360,420),np.array((0,.1,-.1)),190)]
        for pr in(cjp,topal): J+=[(pr(M),y,(360,420),c,1700) for y in(-60,60)]
    with ProcessPoolExecutor(6) as ex: I=list(ex.map(v.R,J))
    o=Image.new('RGB',(1800,420*len(AN))); [o.paste(i,((k%5)*360,(k//5)*420)) for k,i in enumerate(I)]; o.save(sys.argv[1])
