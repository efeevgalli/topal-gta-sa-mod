import sys,os,struct,collections; sys.path[:0]=['..','../city']
from idx import toc,rd; from txdlib import textures,decode; from PIL import Image
tc=toc()
CARS='greenwoo picador glendale glenshit savanna remingtn voodoo camper topfun broadway walton towtruck stretch buffalo majestic tahoma oceanic tornado hermes sabre stallion blade buccanee manana tampa sentinel admiral feltzer sultan stratum elegy copcarla copcarsf copcarvg copcarru copbike enforcer fbiranch fbitruck swatvan barracks patriot securica polmav rancher washing huntley mule pony bfinject'.split()
SEC=((3,),)
def walk(b,o,e,d=0):
    while o+12<=e:
        t,s,v=struct.unpack_from('<III',b,o)
        yield d,t,o+12,s
        if t in(0x10,0x1A,0x0E,0x0F,0x08,0x07,0x06,0x14,0x03): yield from walk(b,o+12,o+12+s,d+1)
        o+=12+s
def info(m):
    b=rd(m+'.dff',tc); G=[]; cur=None; names=[]
    for d,t,o,s in walk(b,0,len(b)):
        if t==0x0F: cur=dict(mats=[],ext=[]); G.append(cur)
        elif t==1 and cur is not None and 'nt' not in cur and s>16:
            f,nt,nv,nm=struct.unpack_from('<IIII',b,o); cur.update(f=f,nt=nt,nv=nv)
        elif t==7 and cur is not None:
            c=b[o+12+4:o+12+8]; cur['mats'].append([tuple(c),None])
        elif t==2 and cur is not None and cur['mats']:
            n=b[o:o+s].split(b'\0')[0].decode('latin1')
            if n and cur['mats'][-1][1] is None: cur['mats'][-1][1]=n
        elif t==0x253F2FE: names.append(b[o:o+s].decode('latin1'))
    return b,G,names
if __name__=='__main__':
    for m in CARS:
        if m+'.dff' not in tc: print('NO',m); continue
        b,G,N=info(m); T=list(textures(rd(m+'.txd',tc))); C=collections.Counter()
        for g in G:
            for c,n in g['mats']: C[(c[:3],n)]+=1
        print('==',m,len(b)//1024,'KB geos',len(G),'nt',sum(g['nt'] for g in G),'flags',set(hex(g['f']) for g in G),[(t['name'],t['w'],t['h'],t['cc'][:4]) for t in T])
        print('   ',[(k[0],k[1],v) for k,v in C.most_common(14)])
        bt=rd(m+'.txd',tc)
        for t in T:
            try: decode(bt,t).save(f"car/orig/{m}__{t['name']}.png") if 0 else decode(bt,t).save(f"orig/{m}__{t['name']}.png")
            except Exception as e: print(m,t['name'],e)
    print([ (k) for k in tc if k.startswith(('savanna','remingt','blade','tornado','broadway','sultan','stratum','elegy','camper')) and k.endswith('.txd')])
