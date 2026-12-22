"""where in its mission each added chain comes: share of the mission's own objective texts that are shown before it"""
import json,re,kapi as K,degisim as D
MIS=json.load(open('mis.json',encoding='utf-8')) if __import__('os').path.exists('mis.json') else json.load(open('../gorev2/mis.json',encoding='utf-8'))
rows=[]
for i,d in sorted(D.DEG.items()):
    for z in d['adim']:
        if not z: continue
        key=z['key'][0]; L=K.fl(i)[0]; keys=set(MIS[str(i)]['keys'])
        try: o=z['at'] or K.place(i,key)[0]
        except Exception as e: print(i,key,'?',e); continue
        T=[]                                                     # objectives in the order of the script, each once
        for oo,op,A in L:
            if op&0x7fff in(0xBC,0xBB,0x3E5,0xBA):
                v=A[0][1] if isinstance(A[0],(list,tuple)) else A[0]
                if v in keys and v not in [t for _,t in T]: T.append((oo,v))
        b=sum(1 for oo,_ in T if oo<o); rows.append((i,MIS[str(i)]['name'],key,len(z['adim']),b,len(T),o/L[-1][0]))
for r in rows: print(r[0],r[1],r[2],'steps',r[3],'objective',r[4]+1,'of',r[5],'script %.0f%%'%(100*r[6]))
n=len(rows); f=[(r[4])/max(1,r[5]-1) if r[5]>1 else 0 for r in rows]; first=sum(1 for r in rows if r[4]==0)
print('chains',n,'before the very first objective',first,'| first third',sum(x<1/3 for x in f),'middle',sum(1/3<=x<2/3 for x in f),'last third',sum(x>=2/3 for x in f)); print('missions with more than one place',[r[0] for r in rows if [q[0] for q in rows].count(r[0])>1])
