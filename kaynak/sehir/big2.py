import big,sys; from PIL import Image,ImageDraw
B=dict(e='sanpedmot4 lasplaza92 downtsign12_la downtsign4_la downtsign3_la downtsign6_la downtsign9_la downtsign10_la downtsign11_la downtsign14_la hollysign05_law ja_sgcombo3 ja_multisign_lae2 comptsign5_lae gangsign1_lae gangsign2_lae gangshop10_lae gangshop7_lae gangshop3_lae gangshop4_lae spanshop2_lae momapapa lamexfood1 snpedmat92',
 f='carwash_sign carwash_sign2 autosign_lae2 marksgn_lae2 ja_marketsgnlae2 waresigns1_lae forlease_law scrapmet1_lae tacostand1_lae lastripx2a venfood01_law shopawning1_lan glasprinshop1lae discwa1_lae2 snpedshptst3 sanpedton5 sjmbarber21 ladocksig1 ladocksig2 ladocksig3 taxico1_64 chillidog_sign sprysig1 burgershotmenu256',
 g='gb_shop01 gb_canopy01b bigs01_law parking1_lae2 bincowin sanpshop3 swapmall1 gymshops1_lae savsig4 rippost01_la melrsign01_la melrsign03_la melrsign05_la donutlawn standardet1_la lasuburbansgn1 transmishop1lae gardenshop1lae papercuts cokopops_2 homies_1_128 sprunk_temp ws_ammu-awning downtsign8_la')
for k,s in B.items():
    o=Image.new('RGB',(6*320,4*284),(105,60,115)); d=ImageDraw.Draw(o)
    for i,n in enumerate(s.split()):
        im,cc=big.get(n); im.save(f'orig/{n}.png'); f=min(316/im.width,262/im.height); t=im.resize((int(im.width*f),int(im.height*f)),Image.LANCZOS); X,Y=i%6*320,i//6*284; o.paste(t,(X,Y),t); d.text((X+2,Y+266),f'{n} {im.width}x{im.height} {cc[:4]} a{im.getchannel("A").getextrema()}',fill=(255,255,255))
    o.save(f'big_{k}.png')
import pickle; D=pickle.load(open('idx.pkl','rb'))
for m in('scumgym1_lae','grnd_alpha6','hub_graffitti','liquorstore02_lae2'): print(m,D['md'][m+'.dff'][0] if m+'.dff' in D['md'] else D['md'][m][0])
