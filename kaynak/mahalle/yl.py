from PIL import Image,ImageDraw; import json,sys
L=json.load(open('yerler.json'))
for r in range(5):
    o=Image.new('RGB',(1920,960*1)); d=ImageDraw.Draw(o)
    o=Image.new('RGB',(1920,1600)); d=ImageDraw.Draw(o)
    for j,a in enumerate(L[r*10:r*10+10]):
        for q,s in enumerate('ab'): 
            x,y=(j%2)*960+q*480,(j//2)*320
            try: o.paste(Image.open(f"yr/y{a['i']:02d}{s}.png").convert('RGB'),(x,y))
            except Exception as e: print(e)
        d.rectangle(((j%2)*960,(j//2)*320,(j%2)*960+250,(j//2)*320+14),fill=(0,0,0)); d.text(((j%2)*960+3,(j//2)*320+1),f"{a['i']} {a['reg']} {a['x']:.0f},{a['y']:.0f},{a['z']:.1f} {a['nm']}",fill=(255,255,0))
    o.save(f'yr/s{r}.png')
