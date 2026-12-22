import json,math; L=[a for a in json.load(open('aday2.json')) if a['yol']]; O=[]; ELE=json.load(open('ele.json')) if __import__('os').path.exists('ele.json') else []
L=[a for a in L if not any(math.dist((a['x'],a['y']),e)<3 for e in ELE)]
for reg in('LS','KIR','SF','COL','LV'):
    C=[a for a in L if a['reg']==reg]; S=[max(C,key=lambda a:a['sc'])]
    while len(S)<10: S.append(max((a for a in C if a not in S),key=lambda a:min(700,min(math.dist((a['x'],a['y']),(b['x'],b['y'])) for b in S))+a['sc']*22))
    print(reg,'smallest distance',round(min(math.dist((a['x'],a['y']),(b['x'],b['y'])) for a in S for b in S if a is not b))); O+=S
for i,a in enumerate(O): a['i']=i; print(i,a['reg'],round(a['x'],1),round(a['y'],1),round(a['z'],1),a['nm'],a['base'],'roof',round(a['up'],1),'way',a['yol'])
json.dump(O,open('sec.json','w'))
