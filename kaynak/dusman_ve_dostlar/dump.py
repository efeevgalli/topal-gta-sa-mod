import sys,os,pickle,numpy as np; sys.path[:0]=['..','../city']
from PIL import Image,ImageDraw
from idx import toc,rd; from txdlib import textures,decode; from dfflib import geos
tc=toc()
R='''ballas1 ballas2 ballas3 lsv1 lsv2 lsv3 vla1 vla2 vla3 sfr1 sfr2 sfr3 dnb1 dnb2 dnb3 vmaff1 vmaff2 vmaff3 vmaff4 maffa maffb mafboss
lapd1 sfpd1 lvpd1 csher dsher lapdm1 swat fbi army wmysgrd bmymib wmomib smoke smokev ryder ryder2 ryder3 tenpen pulaski hern tbone jizzy triada triadb'''.split()
if __name__=='__main__':
    M={}
    for m in R:
        if m+'.txd' not in tc: print('NO',m); continue
        b=rd(m+'.txd',tc); T=list(textures(b)); g,n=geos(rd(m+'.dff',tc)); M[m]=[(t['name'],t['w'],t['h']) for t in T]
        print(m,[(t['name'],t['w'],t['h'],t['cc'],t['mips']) for t in T],'geos',len(g),[x['nv'] for x in g],[len(x['tri']) for x in g],'mats',[sorted(set(x['mat'].tolist())) for x in g],'h',round(float(np.ptp(g[0]['V'],0).max()),2))
        for t in T: decode(b,t).save(f"orig/{m}__{t['name']}.png")
    pickle.dump(M,open('m.pkl','wb'))
