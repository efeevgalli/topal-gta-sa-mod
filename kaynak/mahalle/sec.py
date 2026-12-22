"""ten places in every region: high marks first, far from each other"""
import json,math,sys; L=json.load(open('aday.json')); O=[]
ROOM=[(2486.4,-1645.1),(2495,-1687)]
for reg,D in(('LS',330),('KIR',330),('SF',260),('COL',330),('LV',300)):
    C=[a for a in L if a['reg']==reg and all(math.dist((a['x'],a['y']),r)>60 for r in ROOM)]; S=[]; d=D
    C.sort(key=lambda a:-a['sc'])
    while len(S)<10 and d>40:
        for a in C:
            if len(S)<10 and all(math.dist((a['x'],a['y']),(b['x'],b['y']))>d for b in S): S.append(a)
        d*=.85
    # swap towards spread: farthest point with a good mark
    print(reg,len(C),len(S),'smallest distance',round(min(math.dist((a['x'],a['y']),(b['x'],b['y'])) for a in S for b in S if a is not b))); O+=S
for i,a in enumerate(O): a['i']=i; print(i,a['reg'],round(a['x'],1),round(a['y'],1),round(a['z'],1),'mark',round(a['sc'],1),a['nm'],a['base'],round(a['up'],1))
json.dump(O,open('sec.json','w'))
