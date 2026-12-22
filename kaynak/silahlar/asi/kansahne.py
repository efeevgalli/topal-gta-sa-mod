# -*- coding: utf-8 -*-
"""blood and limb scenes drawn from the add-on's real output: kansahne.py scene [frames] -> rn/k_<scene>.png or .mp4"""
import sys,os,struct,subprocess,shutil,uuid; ARG=sys.argv[1:]; import sahne as X; import numpy as np; from PIL import Image
H=X.H; N=X.N; A=X.A; FPS=X.FPS
def look(eye,at):
    e=np.array(eye,float); f=np.array(at,float)-e; f/=np.linalg.norm(f); l=np.cross([0,0,1.],f); l/=np.linalg.norm(l); u=np.cross(f,l); m=np.zeros((4,4),'f4'); m[0,:3]=l; m[1,:3]=u; m[2,:3]=f; m[3,:3]=e; m[3,3]=1; return m
def fall(L,P,f,n,anim,vy=0.,up=0.):
    seq,mats=X.frames_of(L,P,[[0,'gun_stand',True,0,1],[(f+1)/FPS,anim,False,.08,1]],n); yy=zz=0; v=-vy; vz=up
    for k in range(f+1,n):
        vz-=9.8/FPS; zz=max(0,zz+vz/FPS)
        if zz==0: vz=0; v*=.82
        yy+=v/FPS; mats[k]=mats[k].copy(); mats[k][3,1]+=yy; mats[k][3,2]+=zz
    return seq,mats
def scene(nm,L,P):
    fr=(0,-1,0); D=lambda f,t,w,p,d,v,h:(f,t,w,p,d,*v,*h); g=lambda s,m:[(s[0]-.0,s[1])]
    if nm=='ak': n=75; seq,mats=X.frames_of(L,P,[[0,'gun_stand',True,0,1]],n,[[-1,'colt45/colt45_fire',99,X.UP,0]]+[[.3+.2*i,'dam_stomach_frmft',.4,X.UP,1] for i in range(4)]); ev=[D(9+6*i,1,30,3,30,(.05*(i-1.5),-.99,-.06),(.07*(i-1.5),.14,1.28-.07*i+.05*(i==2))) for i in range(4)]; wall=-1.7; cam=[look((-2.4,2.6,1.7),(0,-.6,1.0))]*n
    if nm in('pompa','istat'): n=110; f=10; seq,mats=fall(L,P,f,n,'ko_shot_front',4.2,1.2); ev=[D(8,5,0,0,40,fr,fr)]+[D(f,1,25,6 if i<5 else 3,20,(.12*np.sin(i*2.4),-.98,.05*np.cos(i*2.4)),(-.24+.04*np.cos(i) if i<5 else -.08+.09*np.sin(i*1.7),.10,1.22+.09*np.cos(i*1.9))) for i in range(9)]; wall=-2.4; cam=[look((-2.9,2.9,1.8),(-.1,-1.0,.75))]*n
    if nm=='kafa': n=120; f=10; seq,mats=fall(L,P,f,n,'ko_shot_face',.9,.5); ev=[D(8,5,0,0,60,fr,fr),D(f,1,34,9,300,(.02,-1,-.02),(.0,.12,1.66))]; wall=-3.6; cam=[look((-3.0,2.7,1.75),(0,-1.3,.80))]*n
    if nm=='bacak': n=110; f=10; seq,mats=fall(L,P,f,n,'ko_skid_front',1.6,.3); ev=[D(8,5,0,0,20,fr,fr)]+[D(f,1,38,8,40,(.05,-1,-.1),(.12,.08,.55))]; wall=-99; cam=[look((-2.6,2.7,1.5),(0,-.4,.6))]*n
    if nm=='yakin': n=60; seq,mats=X.frames_of(L,P,[[0,'gun_stand',True,0,1]],n); ev=[D(9+5*i,1,30,3,30,(0,-1,0),(.09*(i-1),.14,1.32-.10*i)) for i in range(3)]+[D(30,1,25,3,12,(.1*np.sin(i*2.4),-.99,.06*np.cos(i*2.4)),(.02+.08*np.sin(i*1.7),.12,1.05+.07*np.cos(i*1.9))) for i in range(4)]; wall=-1.7; cam=[look((-.75,1.7,1.45),(0,0,1.15))]*n
    if nm=='pompa2': n=110; f=10; seq,mats=fall(L,P,f,n,'ko_shot_front',2.2,.8); ev=[D(8,5,0,0,10,fr,fr)]+[D(f,1,25,7,20,(0,-1,0),(-.1,.10,.7))]+[D(f,1,25,3,20,(0,-1,0),(.0,.10,1.2))]; wall=-2.4; cam=[look((-2.9,2.9,1.8),(-.1,-1.0,.75))]*n
    if nm=='hepsi': n=110; f=8; seq,mats=fall(L,P,f,n,'ko_shot_front',3.,1.4); ev=[D(f,5,0,0,0,fr,fr)]+[D(f,4,0,l,38,(.7*np.sin(l*1.5),-.5,.6),fr) for l in(0,3,5,2)]; wall=-99; cam=[look((-3.0,3.0,2.0),(0,-.9,.6))]*n
    return seq,mats,ev,wall,cam
def go(nm,only=None,size=(480,480),env={},mp4=None):
    L=A.load(); P=X.ped('ballas1','ballas1'); P['BL']=[P['J'][i]@np.linalg.inv(P['J'][P['par'][i]]) if P['par'][i]>=0 else P['J'][i].copy() for i in range(len(P['ha']))]; seq,mats,ev,wall,cam=scene(nm,L,P); g=P['g']; nb=len(P['ha'])
    out=struct.pack('<3i',nb,len(seq),len(ev))+b''.join(struct.pack('<3i',*h) for h in P['ha'])
    for (Q,rt),m in zip(seq,mats):
        a=np.zeros((nb,7),'f4'); a[:,:4]=Q; a[:,4:]=np.array([b[3,:3] for b in P['BL']]); a[0,4:]=rt; out+=a.tobytes()+m.astype('f4').tobytes()
    for e in ev: out+=struct.pack('<5i6f',*e)
    D=f'{H}/k{uuid.uuid4().hex[:8]}'; os.makedirs(D+'/st'); [shutil.copy(f'{H}/{x}',f'{D}/{x}') for x in('host.exe','bones.txt','st/TopalSilah.asi')]; open(D+'/sahne.in','wb').write(out); T=np.zeros((len(g['tri']),4),'<u2'); T[:,:3]=g['tri']; tri=g['tri']
    M=P['inv'].astype('<f4').copy(); M[:,:,3]=0; open(D+'/model.in','wb').write(struct.pack('<3i',len(g['V']),len(tri),nb)+g['V'].astype('<f4').tobytes()+g['uv'].astype('<f4').tobytes()+g['bw'].astype('<f4').tobytes()+g['bi'].astype('u1').tobytes()+T.tobytes()+M.tobytes()); open(D+'/cam.in','wb').write(np.array(cam,'<f4').tobytes())
    r=subprocess.run([D+'/host.exe',X.G+'/gta_sa.exe'],cwd=D,env=os.environ|{'OTHER':'xk','DUVAR':str(wall)}|env,capture_output=True,text=True,errors='replace'); print(nm,r.stdout.strip()[-(3000 if nm=='istat' else 900):]);
    if nm=='istat': shutil.rmtree(D); return
    P['im'].tofile(D+'/skin.raw'); open(D+'/fr.txt','w').write(' '.join(map(str,only or [])))
    o=subprocess.run([H+'/ras.exe',str(size[0]),str(size[1]),str(wall),D+'/skin.raw',str(P['im'].shape[1]),str(P['im'].shape[0]),D+'/cam.in',D+'/fr.txt',D+'/kan.out'],cwd=H,capture_output=True).stdout; I=np.frombuffer(o,'u1').reshape(-1,size[1],size[0],3); shutil.rmtree(D); return I
if __name__=='__main__':
    nm=ARG[0]; ks=[int(x) for x in ARG[1].split(',')] if len(ARG)>1 else None; I=go(nm,ks,env=dict(x.split('=') for x in ARG[2:]))
    if nm=='istat': sys.exit()
    
    if ks: k=len(ks); c=min(k,4); r=(k+c-1)//c; o=np.zeros((r*480,c*480,3),'u1'); [o.__setitem__((slice(i//c*480,i//c*480+480),slice(i%c*480,i%c*480+480)),I[i]) for i in range(len(I))]; Image.fromarray(o).save(f'{N}/rn/k_{nm}.png')
    else: np.save(f'{N}/rn/k_{nm}.npy',I)
