# -*- coding: utf-8 -*-
import zor as Z,json,sys,icerik as I,metin as H,zlib,kapi as K,degisim as G
D=json.load(open('mis.json',encoding='utf-8')); TY='COL CONE RING SPEED TOP AIRT HOP WHEEL DRIFT NEAR CLEAN KILL HEAD NOHURT CARS HONK REACH RAMP RIVAL CHASE ESCAPE THUGS BOSS DANCE STOP HUNT TAIL'.split()
COND=dict(COL='C_DRIVE',CONE='C_DRIVE',RING='C_FLY',SPEED='C_DRIVE',TOP='C_DRIVE',AIRT='C_DRIVE',HOP='C_BIKE',WHEEL='C_BIKE',DRIFT='C_CAR',NEAR='C_DRIVE',CLEAN='C_DRIVE',KILL='C_ANY',HEAD='C_ANY',NOHURT='C_ANY',CARS='C_ANY',HONK='C_DRIVE',REACH='C_ANY',RAMP='C_DRIVE',RIVAL='C_DRIVE',CHASE='C_DRIVE',ESCAPE='C_DRIVE',THUGS='C_FOOT',BOSS='C_FOOT',DANCE='C_FOOT',STOP='C_ANY',HUNT='C_DRIVE',TAIL='C_DRIVE')
HARD=dict(COL=1,CONE=1,RING=1.2,SPEED=1,TOP=.8,AIRT=1.3,HOP=.8,WHEEL=1.4,DRIFT=1.3,NEAR=1.5,CLEAN=1,KILL=1,HEAD=1.5,NOHURT=1.2,CARS=1.2,HONK=.5,REACH=1.2,RAMP=1.2,RIVAL=2,CHASE=1.8,ESCAPE=1.4,THUGS=1.3,BOSS=2,DANCE=.6)
def enc(s):
    b=s.replace('₺','\x80').encode('latin1') if s.isascii() else b''.join(b'\x80' if c=='₺' else c.encode('cp1254') for c in s); return b
def C(s):
    if not s: return '""'
    o='"'; hx=False
    for c in enc(s):
        if c<128 and c>=32:
            ch=chr(c)
            if hx and ch in '0123456789abcdefABCDEF': o+='""'
            o+='\\'+ch if ch in '"\\' else ch; hx=False
        else: o+='\\x%02x'%c; hx=True
    return o+'"'
err=[]; OUT=[]; NM=[]; tot={}; texts=[]
tier=lambda i:0 if i<39 else 1 if i<49 else 2 if i<84 else 3 if i<104 else 4
for i in sorted(I.MIS):
    m=I.MIS[i]; d=D[str(i)]; have=set(d['keys']); ks=[]; B=[]
    for gi,b in enumerate(m['beats']):
        keys=b['key'] if isinstance(b['key'],tuple) else (b['key'],)
        for k in keys:
            if k and k not in have and not (d['tab'] and isinstance(b['key'],tuple)): err.append((i,k))
            if k and k not in ks: ks.append(k)
            f=dict(key=ks.index(k) if k else -1,grp=gi,kind={'say':'K_SAY','task':'K_TASK','help':'K_HELP','bar':'K_BAR'}[b['k']],type='0',cond='C_ANY',gift='0',d=b['d'],a=0,b=0,c=0,x=0,y=0,z=0,h=0,who='',msg='',text='',win='',lose='',rew=0)
            if b['k']=='say':
                L=list(b['lines'])+['','','']; f.update(who=b['who'],msg=L[0],text=L[1],win=L[2]); assert len(b['lines'])<=3
            elif b['k']=='task':
                t=b['typ']; n=t[0]; f.update(type='T_'+n,cond='C_FOOT' if n=='COL' and t[3] else COND[n],gift="'%s'"%b['gift'] if b['gift'] else '0',a=t[1],b=t[2],c=t[3],h=t[4],who=b['who'],msg=b['msg'],text=b['text'],win=b['win'],lose=b['lose'])
                if len(t)>5: f.update(x=t[5][0],y=t[5][1],z=t[5][2])
                h=HARD[n]; f['rew']=5 if h<=.8 else 8 if h<1.2 else 10 if h<1.35 else 15 if h<1.9 else 20; tot[n]=tot.get(n,0)+1
                if n in('COL','CONE','RAMP','RIVAL','CHASE','ESCAPE','THUGS','BOSS'): pass
            elif b['k']=='help': f.update(who=b['who'],msg=b['msg'],a=H.EORD.index(b['eff']),cond='C_DRIVE' if b['eff'] in('TURBO','RADYO','TAMIR','BOS') else 'C_ANY')
            elif b['k']=='bar': f.update(a=int(b['var'][0]=='g'),b=b['var'][1],c=b['car'],text=b['name'])
            for q in('who','msg','text','win','lose'): texts.append((i,b['k'],q,f[q]))
            B.append(f)
    assert len(m['beats'])<40
    OUT.append(f"static const char* const k{i}[]={{{','.join(chr(34)+k+chr(34) for k in ks) or '0'}}};\nstatic const BEAT b{i}[]={{"+(',\n '.join("{%d,%d,%s,%s,%s,%s,%d,%d,%d,%d,%sf,%sf,%sf,%sf,%s,%s,%s,%s,%s,%d}"%(f['key'],f['grp'],f['kind'],f['type'],f['cond'],f['gift'],f['d'],f['a'],f['b'],f['c'],float(f['x']),float(f['y']),float(f['z']),float(f['h']),C(f['who']),C(f['msg']),C(f['text']),C(f['win']),C(f['lose']),f['rew']) for f in B) or '{0}')+'};')
    NM.append('{"%s","%s",%s,k%d,%d,b%d,%d,%d,%d}/*%d*/'%(d['name'],d['passid'],C(m['title']),i,len(ks),i,len(B),m['quiet'],tier(i),i))
# ---- changes inside the missions: new steps, swapped cars and weapons, hour and weather
order={i:n for n,i in enumerate(sorted(I.MIS))}; MB=[]; GT=[]; ED=[]; AMB=[(-1,-1)]*len(order); SIG=[0]*len(order); nstep={}
for i,n in order.items():
    c=K.b[K.off[i]:K.off[i]+64]; SIG[n]=zlib.crc32(c)
assert len(set(SIG))==len(SIG)
for i,d in G.DEG.items():
    n=order[i]; AMB[n]=(-1 if d['saat'] is None else d['saat'],-1 if d['hava'] is None else d['hava'])
    for w,f in((d['arac'],0),(d['silah'],1)):
        if w:
            r,odd=K.swaps(i,w,f); assert r,i
            for at,was,now,k in r: assert at>=64,(i,at); ED.append((n,at,was,now,0))
    for a in d['adim']:
        t=a['typ']; nm=t[0]; nstep[nm]=nstep.get(nm,0)+1; cond='C_ANY' if nm in('THUGS','BOSS') or nm=='STOP' and not t[3] else 'C_DRIVE' if nm=='STOP' else COND[nm]; x,y=(t[5][0],t[5][1]) if len(t)>5 else (0,0)
        for key in a['key']:
            o,ln,xy,j,k=K.place(i,key); L,S=K.fl(i)
            if a['at']: j=next(q for q,z in enumerate(L) if z[0]==a['at']); o,ln=L[j][0],S[j]
            assert 7<=ln<=44 and o>=64 and L[j][1]&0x7fff not in(0x4D,0xD6,0x2,0x51),(i,key,o,ln); xy=a['to'] or (xy if xy and (xy[0] or xy[1]) else None) or (0,0); raw=K.b[K.off[i]+o:K.off[i]+o+8]
            GT.append((n,len(MB),o,ln,a['post'],xy[0],xy[1],raw)); 
        MB.append("{-1,-1,K_TASK,T_%s,%s,%s,0,%d,%d,%d,%sf,%sf,0.f,%sf,%s,%s,%s,%s,%s,0}"%(nm,cond,"'%s'"%a['gift'] if a['gift'] else '0',t[1],t[2],t[3],float(x),float(y),float(t[4]),*(C(a[q]) for q in('who','msg','text','win','lose'))))
        for q in('who','msg','text','win','lose'): texts.append((i,'adim',q,a[q]))
for i,at,was,now,_a,_b in Z.clocks():
    if i in order: assert at>=64; ED.append((order[i],at,was,now,1))
GT.sort(key=lambda g:(g[0],g[2])); hx=lambda bs,n:'{'+','.join('0x%02x'%c for c in bs)+'}'
with open('gorgen.h','w',encoding='ascii') as f:
    f.write('/* made by gen.py */\ntypedef struct{unsigned char r,g,b;}BYTE3;\n'+'\n'.join(OUT)+'\n#define NMIS %d\nstatic const MIS mis[NMIS]={\n'%len(NM)+',\n'.join(NM)+'};\n')
    f.write('#define NMB %d\nstatic const BEAT mb[NMB]={\n%s};\n#define NGATE %d\nstatic const GATE gates[NGATE]={\n%s};\n'%(len(MB),',\n'.join(MB),len(GT),',\n'.join('{%d,%d,%d,%d,%d,%.1ff,%.1ff,%s}'%(*g[:7],hx(g[7],8)) for g in GT)))
    f.write('#define NEDIT %d\nstatic const EDIT edits[NEDIT]={\n%s};\nstatic const signed char amb[NMIS][2]={%s};\nstatic const unsigned sig[NMIS]={%s};\n'%(len(ED),',\n'.join('{%d,%d,%d,%s,%s,%d}'%(n,at,len(w),hx(w,5),hx(v,5),z) for n,at,w,v,z in ED),','.join('{%d,%d}'%x for x in AMB),','.join('0x%08Xu'%x for x in SIG)))
    f.write('static const unsigned foes[NMIS]={%s};\n'%','.join('0x%Xu'%Z.foes(i) for i in sorted(I.MIS)))
    f.write('#define NWIN %d\n#define NLOSE %d\nstatic const char* const wintext[]={%s};\nstatic const char* const losetext[]={%s};\n'%(len(H.WIN),len(H.LOSE),','.join(map(C,H.WIN)),','.join(map(C,H.LOSE))))
    f.write('static const char* const effname[]={%s};\nstatic const char* const efftext[]={%s};\n'%(','.join(C(H.EFF[e][0]) for e in H.EORD),','.join(C(H.EFF[e][0]+': '+H.EFF[e][1]) for e in H.EORD)))
print('steps inside missions',len(MB),nstep,'places',len(GT),'swapped numbers',len(ED),'hour/weather',sum(a!=(-1,-1) for a in AMB)); print('missions',len(NM),'kinds',dict(sorted(tot.items(),key=lambda x:-x[1])),'tasks',sum(tot.values())); print('PROBLEMS',err)
json.dump(sorted({t for *_,t in texts if t}|set(H.WIN)|set(H.LOSE)|{x for v in H.EFF.values() for x in v}),open('texts.json','w',encoding='utf-8'),ensure_ascii=False)
