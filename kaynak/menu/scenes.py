"""Scene list -> sc/<name>.npz (posed meshes). Ped space: X front, Y left; yaw 90 = faces +Y. Vehicles face +Y."""
from common import *; import re
PUR=((84,30,150),(236,236,242)); CY=((30,170,200),(240,240,245))
def rz(d): a=np.radians(d); c,s=np.cos(a),np.sin(a); return np.array([[c,s,0],[-s,c,0],[0,0,1.]])
def put(P,pos,yaw): R=rz(yaw); return [{**p,'V':p['V']@R+np.array(pos,float),'N':None if p['N'] is None else p['N']@R} for p in P]
def T(anim,t=.45,pos=(0,0,0),yaw=90,gun=None,bone=24,gun2=None,floor=True,seat=None): return ('t',anim,t,pos,yaw,gun,bone,gun2,floor,seat)
def C(name,col=PUR,pos=(0,0,0),yaw=0,skip=()): return ('c',name,col,pos,yaw,skip)
def B(*b): return ('b',b)
SKY=dict(pink=((250,200,160),(226,112,150)),purple=((196,166,238),(112,76,186)),cyan=((168,234,236),(66,170,202)),sand=((252,232,186),(232,186,132)),teal=((196,232,214),(106,172,172)),night=((118,70,170),(34,20,74)),mag=((244,170,200),(150,60,160)),gold=((255,222,150),(240,150,90)))
SC={
 'lean':dict(items=[C('savanna'),T('cop_ambient/coplook_loop',pos=(-1.62,1.70,0),yaw=160)],cam=(-6.6,5.6,1.25),at=(-.75,.75,.88),fov=18,sun=(-.35,.75,.75),bg='city',sky=SKY['pink'],ground=(112,66,104),hor=1230),
 'ak':dict(items=[T('rifle/rifle_fire',.3,yaw=90,gun='ak47',floor=False)],cam=(-2.3,1.35,.42),at=(.06,.42,.46),fov=22,sun=(-.75,-.1,.8),bg='plain',sky=SKY['purple'],ground=None),
 'sign':dict(items=[T('ghands/gsign3',.45,yaw=90,floor=False)],cam=(.75,2.6,.45),at=(.22,0,.50),fov=20,sun=(.8,.6,.8),bg='palms',sky=SKY['cyan'],ground=None),
 'face':dict(items=[T('cop_ambient/coplook_think',.4,yaw=90,floor=False)],cam=(.62,1.15,.62),at=(.17,.08,.60),fov=20,sun=(-.45,.9,.5),bg='hills',sky=SKY['sand'],ground=None),
 'drive':dict(items=[C('blade',col=CY),T('ped/car_sit',.4,seat='blade')],cam=(-6.3,3.3,1.35),at=(-.2,.10,.98),fov=19,sun=(-.8,.35,.8),bg='palms',sky=SKY['gold'],ground=(150,96,92),hor=1230),
 'hood':dict(items=[C('voodoo'),T('misc/seat_talk_01',.4,pos=(-.15,2.42,.83),yaw=90,floor=False)],cam=(-2.6,7.4,1.3),at=(.62,1.6,.95),fov=17,sun=(-.35,1,.6),bg='city',sky=SKY['teal'],ground=(92,90,96),hor=1230,seed=7),
 'bmx':dict(items=[C('bmx',col=PUR),T('bmx/bmx_pedal',.3,seat='bmx')],cam=(-3.7,2.6,.75),at=(.08,.42,.74),fov=21,sun=(-.6,.4,.9),bg='city',sky=SKY['cyan'],ground=(78,128,146),hor=1230,seed=5),
 'nrg':dict(items=[C('nrg500',col=PUR),T('bikev/bikev_fwd+bikes/bikes_ride',.1,seat='nrg500')],cam=(-3.3,3.7,.85),at=(.06,.22,.82),fov=22,sun=(-.8,.5,.8),bg='hills',sky=SKY['mag'],ground=(84,46,104),hor=1230),
 'desk':dict(items=[T('int_office/off_sit_type_loop',.4,yaw=90,pos=(0,0,0)),'DESK'],cam=(-2.3,1.9,1.22),at=(.15,.52,1.0),fov=23,sun=(-.5,.6,.9),bg='room',sky=SKY['night'],ground=(52,32,84),hor=1230),
 'back':dict(items=[T('ped/idle_stance',.2,yaw=-97)],cam=(.4,4.2,1.25),at=(.42,0,1.18),fov=21,sun=(.35,1,.55),bg='night',sky=SKY['night'],ground=None),
 'deagle':dict(items=[T('python/python_fire',.15,yaw=90,gun='desert_eagle',floor=False)],cam=(-2.2,1.55,.40),at=(.02,.42,.42),fov=23,sun=(-.8,.2,.8),bg='plain',sky=SKY['mag'],ground=None),
 'uzi':dict(items=[T('uzi/uzi_crouchfire',.2,yaw=90,gun='micro_uzi')],cam=(-1.9,2.8,.75),at=(.18,.22,.66),fov=19,sun=(-.8,.3,.9),bg='city',sky=SKY['sand'],ground=(140,104,84),hor=1300,seed=9),
 'cops':dict(items=[T('ped/run_civi',.60,yaw=90,pos=(0,0,0)),C('copcarla',col=((24,24,30),(236,236,240)),pos=(2.3,-7.5,0),yaw=12)],cam=(-.9,4.8,.75),at=(.62,0,.98),fov=21,sun=(-.6,.6,.8),bg='city',sky=SKY['purple'],ground=(86,62,120),hor=1280,seed=12),
}
def boxg(c,sz,rgb,kind='part',rot=0,tex=None):
    V=np.array([[x,y,z] for x in(-.5,.5) for y in(-.5,.5) for z in(-.5,.5)])*sz; F=[(0,1,3),(0,3,2),(4,6,7),(4,7,5),(0,4,5),(0,5,1),(2,3,7),(2,7,6),(0,2,6),(0,6,4),(1,5,7),(1,7,3)]; V=V@rz(rot)+np.array(c); return dict(V=V,N=None,uv=np.zeros((8,2)),tri=np.array(F),tex=None,rgb=rgb,kind=kind,name='box')
def cyl(a,b,r,rgb,n=20):
    a,b=np.array(a,float),np.array(b,float); d=(b-a)/np.linalg.norm(b-a); u=np.cross(d,[0,0,1.] if abs(d[2])<.9 else [1.,0,0]); u/=np.linalg.norm(u); w=np.cross(d,u); t=np.linspace(0,2*np.pi,n,endpoint=False); R=(np.cos(t)[:,None]*u+np.sin(t)[:,None]*w)*r; V=np.r_[a+R,b+R,[a,b]]; F=[]
    for i in range(n): j=(i+1)%n; F+=[(i,j,n+j),(i,n+j,n+i),(2*n,j,i),(2*n+1,n+i,n+j)]
    return dict(V=V,N=None,uv=np.zeros((len(V),2)),tri=np.array(F),tex=None,rgb=rgb,kind='part',name='cyl')
def desk(Q):
    """streamer desk in front of the seated figure: monitors (seen from behind/side), keyboard, microphone arm, gaming chair"""
    P=np.concatenate([p['V'] for p in Q if p['name']=='arms']); hz=P[P[:,1]>P[:,1].max()-.12][:,2].min(); hy=P[:,1].max(); z=hz-.045; hip=np.concatenate([p['V'] for p in Q if p['name']=='legs']); sz=hip[hip[:,1]<hip[:,1].min()+.25][:,2].min(); dk=(58,40,86); g=(34,30,44); o=[]
    o+=[boxg((.1,hy+.16,z-.02),(1.9,.80,.045),dk),boxg((-.80,hy+.16,z/2-.02),(.05,.72,z-.04),(44,30,66)),boxg((1.0,hy+.16,z/2-.02),(.05,.72,z-.04),(44,30,66)),boxg((0,hy-.07,z+.015),(.46,.16,.022),(230,230,240)),boxg((.34,hy-.05,z+.018),(.065,.11,.03),(90,210,240))]
    o+=[boxg((.62,hy+.30,z+.31),(.72,.035,.42),g,rot=-28),boxg((.62,hy+.32,z+.06),(.06,.05,.14),g),boxg((.62,hy+.32,z+.008),(.26,.18,.018),g)]
    m=np.array((.17,hy+.06,z+.36)); o+=[cyl((.12,hy+.46,z),(.12,hy+.46,z+.46),.012,(70,66,84)),cyl((.12,hy+.46,z+.46),m+[0,.03,.03],.010,(70,66,84)),cyl(m-[.02,.05,.07],m+[.02,.05,.07],.032,(120,60,200))]
    o+=[boxg((0,hip[:,1].min()+.22,sz-.05),(.52,.52,.10),(30,26,40)),boxg((0,hip[:,1].min()-.03,sz+.42),(.50,.09,.86),(118,48,196)),boxg((0,hip[:,1].min()-.03,sz+.42),(.22,.10,.87),(30,26,40)),cyl((0,hip[:,1].min()+.2,.08),(0,hip[:,1].min()+.2,sz-.08),.035,(60,56,70)),boxg((0,hip[:,1].min()+.2,.05),(.6,.09,.06),(40,36,50)),boxg((0,hip[:,1].min()+.2,.05),(.09,.6,.06),(40,36,50))]
    return o
def legs(P,a,b):
    """animation a with the legs of animation b"""
    L=(41,42,43,44,51,52,53,54); o={k:x for k,x in P[a].items() if k not in L}; o.update({k:x for k,x in P[b].items() if k in L}); return o
def build(n):
    P=allanim(); s=SC[n]; out={}; k=0; L=[]
    for g,it in enumerate(s['items']):
        if it=='DESK': Q=desk(last)
        elif it[0]=='t':
            _,an,t,pos,yaw,wp,bone,w2,fl,seat=it; a=P[an] if '+' not in an else legs(P,*an.split('+')); M=A.world(a,max(x[1][-1] for x in a.values())*t); Q=topal(M)
            if wp: Q+=hold(weapon(wp),M,bone)
            if w2: Q+=hold(weapon(w2),M,34)
            if seat: Vq,dm=vehicle(seat); gz=min(p['V'][:,2].min() for p in Vq); sd=next((dm[k] for k in('ped_frontseat',) if k in dm)); pos=np.array((-abs(sd[0]),sd[1],sd[2]-gz)); fl=False
            if seat and abs(sd[0])<.1:                        # two-wheelers: hands onto the grips
                hb=[p['V'] for p in Vq if re.search('handle|fork|bar',p['name'])] or [p['V'] for p in Vq]; hb=np.concatenate(hb)-[0,0,gz]; hb=hb[hb[:,2]>.6*hb[:,2].max()]; gp=hb[np.abs(hb[:,0])>.82*np.abs(hb[:,0]).max()].mean(0); R=rz(yaw); hd=np.mean([M[A.ids.index(b)][3,:3] for b in(26,36)],0)@R+pos; d_=gp-hd; print(n,'grip',gp.round(2),'hand',hd.round(2),sorted({p['name'] for p in Vq})); pos=pos+[0,d_[1],d_[2]]
            elif seat: pos=pos+[0,.05,.20]
            if fl: z=min(p['V'][:,2].min() for p in Q if p['kind']=='topal'); pos=(pos[0],pos[1],pos[2]-z)
            Q=put(Q,pos,yaw); last=Q
        else:
            _,nm,col,pos,yaw,skip=it; Q,_=vehicle(nm,col,skip); z=min(p['V'][:,2].min() for p in Q); Q=put(Q,(pos[0],pos[1],pos[2]-z),yaw)
        for p in Q:
            for c in('V','uv','tri'): out[f'{c}{k}']=np.asarray(p[c])
            if p.get('tex') is not None: out[f'x{k}']=p['tex']
            L.append((g,p['kind'],p['name'],*p['rgb'])); k+=1
    out['L']=np.array([list(map(str,x)) for x in L]); out['cam']=np.array([*s['cam'],*s['at'],s['fov'],*s['sun'],0 if s['ground'] is None else 1],float); np.savez(f'{H}/sc/{n}.npz',**out); print(n,k,'parts')
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(5) as ex: list(ex.map(build,sys.argv[1:] or list(SC)))
