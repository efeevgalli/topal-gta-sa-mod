import json; from PIL import Image,ImageDraw
L=json.load(open('final.json')); o=Image.new('RGB',(4*480,12*272)); d=ImageDraw.Draw(o)
for i,j in enumerate(L):
    for k,m in enumerate('on'): o.paste(Image.open(f"rn/{j['name']}_{m}.png").convert('RGB').resize((478,269)),((i%2*2+k)*480,i//2*272))
    d.text((i%2*960+4,i//2*272+3),j['name'],fill=(255,255,0))
o.save('fin.png')
