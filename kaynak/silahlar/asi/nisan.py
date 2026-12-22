import sys; sys.path.insert(0,'..'); from isaret import *; import sayfa; from PIL import ImageDraw
T=lambda cls,who=0,fl=0,boom=0,rel=-1,gap=12,spin=0: f'S0 4 960 540 {cls} {who} {fl} {boom} {rel} FFFFFFFF {gap} {spin}'
Z=5
def shot(x,z=Z,bg=(70,84,98)):
    r=dump([x,'D0']); L=layer(r[0]); im=np.zeros((1080,1920,3),'f4'); im[:]=bg; im=over(im,L); h=int(150/z*1.0*3.2/2); return Image.fromarray(im.astype('u1')).crop((960-48,540-48,960+48,540+48)).resize((288,288),Image.LANCZOS)
N_=[('Tabanca',0,15),('Hafif makineli',1,14),('Pompalı',2,22),('Tüfek',3,10),('Minigun',4,20),('Roket',5,0),('Alev',6,18)]
ROW=[('normal',{}),('ateş ederken',dict(boom=.8)),('düşmanda',dict(who=1)),('dostta',dict(who=2)),('şarjör azalınca',dict(fl=1)),('şarjör değişirken',dict(rel=65))]
o=Image.new('RGB',(210+7*300,60+6*300),(24,20,32)); d=ImageDraw.Draw(o)
for i,(n,c,g) in enumerate(N_): d.text((210+i*300+144,30),n,font=sayfa.F(34),fill=(255,255,255),anchor='mm')
for j,(n,k) in enumerate(ROW):
    d.text((105,60+j*300+144),n.replace(' ','\n',1),font=sayfa.F(28),fill=(255,255,255),anchor='mm',align='center')
    for i,(_,c,g) in enumerate(N_): o.paste(shot(T(c,gap=g+(6 if 'boom' in k else 0),spin=.4*j,**k)),(210+i*300,60+j*300))
o.save('../rn/p_nisan.png'); o.resize((o.width//2,o.height//2),Image.LANCZOS).save('../rn/p_nisan_k.png')
