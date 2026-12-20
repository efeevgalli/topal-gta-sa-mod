import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from dfflib import *; from txdlib import textures,decode
from PIL import ImageDraw
O=os.path.join(os.path.dirname(os.path.abspath(__file__)),'skin','orig')
for f in 'head cs_head elvishair slope tshirt hands jeans sneaker neck glasses01 glasses03 glasses04'.split():
    g,nm=geos(open(f'{O}/{f}.dff','rb').read())
    tops=[n for n in nm if n.lower().strip() in('ripped','fat','normal')]
    print(f,tops,'mats',[sorted(set(x['mat'])) for x in g][:1]); 
    for x in g: print('   min',x['V'].min(0).round(3),'max',x['V'].max(0).round(3),'uv',x['uv'].min(0).round(2),x['uv'].max(0).round(2),'bones',sorted(set(x['bi'][x['bw']>0])))
g,_=geos(open(f'{O}/head.dff','rb').read()); x=g[-1]
T={t['name']:decode(b,t) for f in['player_face.txd'] for b in[open(f'{O}/{f}','rb').read()] for t in textures(b)}
im=T['face'].convert('RGB').resize((1024,1024),Image.NEAREST); d=ImageDraw.Draw(im)
for t in x['tri']:
    q=[tuple(x['uv'][k]*1024) for k in t]; d.line(q+[q[0]],fill=(0,255,160))
im.save(os.path.join(O,'..','head_uv.png'))
