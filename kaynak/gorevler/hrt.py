import re,json
M={}
for l in open('hrt/h.map',encoding='latin1'):
    m=re.match(r'\s*[0-9a-f]{4}:[0-9a-f]{8}\s+(\?*[_@]?\S+)\s+([0-9a-f]{8})',l)
    if m: M.setdefault(m[1].split('@')[0] if m[1].startswith('_') else m[1],int(m[2],16)-0x10000000)
o=json.load(open('../oyun/harita.json')); need=set(o['M'])|{'_OY','_AK','_AC','_AO','_Z','_oy','_PT','_finish','_EL','_ANM','_P','_ZK','_apk_','_ncp','_MN','_RS','_SCH','_BM'}
print('missing',[n for n in need if n not in M]); json.dump(dict(M={n:M[n] for n in need if n in M},N=o['N']),open('../oyun/harita.json','w')); print(len(M),{n:hex(M[n]) for n in('_OY','_oy','_finish','_T') if n in M})
s=open('logic.c',encoding='latin1').read(); t=re.search(r'enum\{(T_OLAY.*?)NTYPE',s,re.S)[0]; t=re.sub(r'/\*.*?\*/','',t); T=re.findall(r'T_(\w+)',t); h=open('../oyun/harness_names.py').read().split('\n'); g=open('gorgen.h',encoding='latin1').read()
i=next(i for i,l in enumerate(h) if l.startswith('T=')); h[i]='T=%r'%T; open('../oyun/harness_names.py','w').write('\n'.join(h)); print(len(T),T[-9:])
