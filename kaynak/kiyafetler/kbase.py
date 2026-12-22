"""cache of the posed body for the outfits -> bl/kbase.npz"""
import dress,measure; from dress import *
d=dict(np.load(f'{H}/bl/human_final.npz')); measure.apply(); X,W,ids,Jp=pose(d); neckfit(X,d)
sh=shirt(X,W,ids,Jp,d); so=shoes(X,W,ids,Jp,d); pa=pants(X,W,ids,Jp,d)
b=d['g_body']&(X[:,2]<-.25)&(W[:,[ids.index(k) for k in(22,23,24,32,33,34)]].sum(1)<.3); F=d['F']; LF=F[b[F].all(1)]
print('leg faces',len(LF),[k for k in d if k.startswith('g_') and 'joint' not in k][:60])
kj=np.array(sorted(Jp)); np.savez(f'{H}/bl/kbase.npz',X=X,W=W,ids=np.array(ids),F=F,tights=d['g_helper-tights'],body=d['g_body'],kj=kj,J=np.array([Jp[k] for k in kj]),LF=LF,nk=np.array([NK[k] for k in('xb','xf','zb','zf')]),curve=NK['curve'],AO=np.load(f'{H}/bl/ao.npz')['ao'] if 0 else np.zeros(1))
for k in kj: print(int(k),Jp[k].round(3),end=' | ')
t=d['g_helper-tights']; print('\ntights',X[t].min(0).round(3),X[t].max(0).round(3),len(X))
