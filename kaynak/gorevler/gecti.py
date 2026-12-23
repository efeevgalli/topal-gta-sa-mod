# which global numbers a mission changes when it is passed (0318 = the game writes down "last mission passed")
import json,kapi as K,icerik as I
M=json.load(open('mis.json',encoding='utf-8')); out={}
for i in sorted(map(int,M)):
    m=M[str(i)]
    try: L=K.fl(i)[0]
    except Exception as e: print(i,m['name'],'??',e); continue
    ps=[n for n,(o,op,A) in enumerate(L) if op==0x318]; g=[]
    for p in ps:
        for o,op,A in L[max(0,p-14):p+30]:
            if op in(0x8,0x4): g.append(('%s'%('+=' if op==8 else '='),A))
    out[i]=g; print(i,m['name'],'|',(I.MIS[i]['title'] if i in I.MIS else '-- not in table: '+str(m.get('passid'))),'| passes',len(ps),'|',' '.join('%s%s'%(a,b) for a,b in g)[:150])
