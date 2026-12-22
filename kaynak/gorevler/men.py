from PIL import Image,ImageDraw; import sys; sys.path.insert(0,'CALISMA'); from txdlib import *
G='D:/SteamLibrary/steamapps/common/Grand Theft Auto San Andreas/modloader/Topal Menu/models/'; I=[]
for f in('fronten2.txd','txd/loadscs.txd'):
    b=open(G+f,'rb').read(); [I.append((t['name'],decode(b,t).convert('RGB').resize((480,270)))) for t in textures(b) if t['name']!='map']
S=Image.new('RGB',(5*480,-(-len(I)//5)*270))
for k,(n,i) in enumerate(I): d=ImageDraw.Draw(i); [d.line([(x,0),(x,270)],fill=(0,255,0),width=2) for x in(60,420)]; d.text((4,4),n,fill='white'); S.paste(i,(k%5*480,k//5*270))
S.save('men.png'); print(len(I))
