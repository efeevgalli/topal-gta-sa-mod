s=open('friends.py',encoding='utf-8').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("p.r((137,17,201,236),f=(p.lum<140)&~p.skin())*(1-L(p,7,8))","p.r((137,17,201,236),f=(p.lum<140)&~p.skin()&((p.o[...,1]>p.o[...,0]*1.25)&(p.sat>20)))*(1-L(p,5,7,8))")
r(" p.uvput(txt('TOPAL','I',CR,GD,9),166,14,222,38);","")
r("p.put(mah(),'B',1.33,.28)" if "p.put(mah()" in s else ".put(mah(),'B',1.33,.28)",".put(mah(),'B',1.33,.26,cx=-.02)")
r("p.wipe((27,103,114,134),","p.wipe((19,101,116,136),")
r("(txt('KUMANDA BENDE','D',LAC),.95)],.05),'B',1.34,.26)","(txt('KUMANDA BENDE','D',LAC),1.)],.05),'B',1.36,.20,cx=-.03)")
r("(txt('HIRDAVAT','B',(50,28,14)),1.)],.035),'B',1.30,.29)","(txt('HIRDAVAT','B',(50,28,14)),1.)],.035),'B',1.31,.25,cx=-.02)")
r("; p.uvput(ic('smile',LAC,Y),77,224,97,262)","")
open('friends.py','w',encoding='utf-8').write(s)
# builder: take any list of characters
k=open('mkped.py',encoding='utf-8').read(); a="    L=list(A)+list(B)\n"; assert k.count(a)==1
k=k.replace(a,"    from friends import J as FR\n    L=list(FR) if 'friends' in sys.argv else list(A)+list(B)\n").replace("open(f'out/{m}.txd'","open(f'{OUT}/{m}.txd'").replace("def make(m):","OUT='outf' if 'friends' in sys.argv else 'out'\ndef make(m):",1); open('mkped.py','w',encoding='utf-8').write(k)
