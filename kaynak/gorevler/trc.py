# -*- coding: utf-8 -*-
"""turns the Turkish letters inside the texts of oda.src.c into the game's own codes -> oda.c; collects the texts for the letter check"""
import re,json
T=[]
def C(t):
    o='"'; hx=False
    for c in t.encode('cp1254'):
        if c<128:
            ch=chr(c)
            if hx and ch in '0123456789abcdefABCDEF': o+='""'
            o+=ch; hx=False
        else: o+='\\x%02x'%c; hx=True
    return o+'"'
def f(m): T.append(m[1]); return C(m[1])
for n in('oda','odadraw','tel','teldraw','sahne','sahnedraw','figur','figyer','figurdraw','mahalle','sokak','kayit','son','sondraw','saka'):
    s=open(n+'.src.c',encoding='utf-8').read(); o='\n'.join(l if l.startswith('#include') else re.sub(r'"((?:[^"\\\n]|\\.)*)"',f,l) for l in s.split('\n')); assert o.isascii(),[c for c in o if ord(c)>127][:9]
    open(n+'.c','w',encoding='ascii').write(o)
json.dump(T,open('texts_oda.json','w',encoding='utf-8'),ensure_ascii=False); print('texts',len(T))
