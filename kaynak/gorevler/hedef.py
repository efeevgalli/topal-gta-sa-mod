import json,re,kapi as K,ast
D=json.load(open('mis.json',encoding='utf-8'))
for i in sorted(map(int,D)):
    d=D[str(i)]
    if i<11 or i>112: continue
    t=ast.literal_eval(d['text']) if isinstance(d['text'],str) else d['text']
    o=[]
    for k,v in t.items():
        if v.startswith('~r~') or not v: continue
        if '~' not in v: continue
        v=re.sub('~[a-zA-Z]~','',v); o.append(k+': '+v[:105])
    print(i,d['name'],'|',' / '.join(o))
