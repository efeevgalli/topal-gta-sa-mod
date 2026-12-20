import pickle; from dump import *; import dump
F='fam1 fam2 fam3 sweet cesar kendl ogloc maddogg bb bbthin emmet wuzimu triada triadb triboss zero truth torino paul maccer rose dwayne jethro cat janitor suzie ranfa guppy sindaco andre'.split()
M=pickle.load(open('m.pkl','rb')); L=[]
for m in F:
    if m+'.txd' not in tc: print('NO',m); continue
    b=rd(m+'.txd',tc); T=list(textures(b)); g,n=geos(rd(m+'.dff',tc)); M[m]=[(t['name'],t['w'],t['h']) for t in T]; L.append(m)
    print(m,[(t['name'],t['w'],t['h']) for t in T],len(g))
    for t in T: decode(b,t).save(f"orig/{m}__{t['name']}.png")
pickle.dump(M,open('m.pkl','wb')); pickle.dump(L,open('friends.pkl','wb'))
