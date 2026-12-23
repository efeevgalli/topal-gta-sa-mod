# -*- coding: utf-8 -*-
"""gorgen.h: the story missions with their names and points. The missions themselves are the game's own; only Zorluk=2 swaps a few numbers (zor.py)."""
import json,icerik as I,metin as H,zor as Z,kapi as K,zlib,puan as P
D=json.load(open('mis.json',encoding='utf-8'))
def C(s):
    o='"'; hx=False
    for c in s.encode('cp1254'):
        if 32<=c<128:
            ch=chr(c)
            if hx and ch in '0123456789abcdefABCDEF': o+='""'
            o+='\\'+ch if ch in '"\\' else ch; hx=False
        else: o+='\\x%02x'%c; hx=True
    return o+'"'
R=[]
for i in sorted(I.MIS):
    v,r=P.YER.get(i,(0,0)); R.append([i,D[str(i)]['name'],D[str(i)]['passid'],I.MIS[i]['title'],P.odul(i),v,r,P.ESIK.get(i,0),P.bol(i)])
R.append([48,'BCESAR4','BCES4_2','Farewell, My Love...',P.odul(48),1968,10,10,1])                       # the second mission of that script
S=[zlib.crc32(K.b[K.off[i]:K.off[i]+64]) for i,*_ in R]; S[-1]=0; order={r[0]:n for n,r in reversed(list(enumerate(R)))}; order[48]=[r[0] for r in R].index(48)
assert len(set(S))==len(S); hx=lambda b:'{'+','.join('0x%02x'%c for c in (list(b)+[0]*5)[:5])+'}'
ED=[(order[i],at,len(was),was,now) for i,at,was,now,_a,_b in Z.clocks() if i in order]; assert all(e[1]>=64 for e in ED)
with open('gorgen.h','w',encoding='ascii') as f:
    f.write('/* made by gen.py */\n#define NMIS %d\nstatic const MIS mis[NMIS]={\n%s};\n'%(len(R),',\n'.join('{"%s","%s",%s,%d,%d,%d,%d,%d}/*%d*/'%(a,b,C(t),rew,v,r,e,bo,i) for i,a,b,t,rew,v,r,e,bo in R)))
    f.write('#define NBOL %d\nstatic const char* const bolad[NBOL]={%s};\n'%(len(P.BOL),','.join(map(C,P.BOL))))
    f.write('#define NEDIT %d\nstatic const EDIT edits[NEDIT]={\n%s};\nstatic const unsigned sig[NMIS]={%s};\nstatic const unsigned foes[NMIS]={%s};\n'%(len(ED),',\n'.join('{%d,%d,%d,%s,%s}'%(n,at,l,hx(w),hx(v)) for n,at,l,w,v in ED),','.join('0x%08Xu'%s for s in S),','.join('0x%Xu'%Z.foes(r[0]) for r in R)))
    f.write('static const char* const effname[]={%s};\n'%','.join(C(H.EFF[e][0]) for e in('TURBO','KALKAN')))
print('missions',len(R),'that pay',sum(r[4]>0 for r in R),'points',sum(r[4] for r in R),'numbers for the hard setting',len(ED))
json.dump(sorted({r[3] for r in R}|set(P.BOL)|{H.EFF[e][0] for e in('TURBO','KALKAN')}),open('texts.json','w',encoding='utf-8'),ensure_ascii=False)
