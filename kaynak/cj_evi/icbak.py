from sahne import *
from PIL import Image,ImageDraw
L=[]
for t in('carlslounge','carls_kit1','carls_kit2','crlsbits','carlspics','carlsflr'):
    for n,im in tex(t).items(): L.append((t,n,im)); im.save(f'tx/i_{t}__{n}.png')
o=Image.new('RGB',(8*200,((len(L)+7)//8)*220),(40,40,40)); d=ImageDraw.Draw(o)
for i,(t,n,im) in enumerate(L): q=im.convert('RGB'); s=im.size; q.thumbnail((190,180)); o.paste(q,(i%8*200+5,i//8*220+5)); d.text((i%8*200+5,i//8*220+190),f'{t}\n{n} {s[0]}x{s[1]}',fill=(255,255,0))
o.save('rn/ictex.png'); print(len(L))
D=[1491,1492,1493,1494,1495,1496,1497,1498,1499,1500,1501,1502,1504,1505,1506,1507,1522,1523,1532,1533,1535,1536,1537,1556,1557,1569]; o=Image.new('RGB',(13*150,2*230)); d=ImageDraw.Draw(o)
for i,m in enumerate(D):
    if m not in IDE: continue
    try:
        x=model(m)[0]; T=x[0]; im=None
        while T and im is None: im=tex(T).get(x[1]); T=PAR.get(T)
    except Exception as e: print(m,repr(e)); continue
    if im: q=im.convert('RGB').resize((140,190)); o.paste(q,(i%13*150,i//13*230)); d.text((i%13*150,i//13*230+195),f'{m} {IDE[m][0]}',fill=(255,255,0))
o.save('rn/kapilar.png')
