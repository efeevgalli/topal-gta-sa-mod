import pickle,sys; sys.path.insert(0,'..'); from PIL import Image,ImageDraw; from idx import toc,rd; from txdlib import textures,decode
D=pickle.load(open('idx.pkl','rb')); tc=toc(); W={}
for t,L in D['tx'].items():
    for n,w,h,cc in L: W.setdefault(n.lower(),[]).append((w*h,t,n,w,h,cc))
def get(n): _,t,nm,w,h,cc=max(W[n.lower()]); b=rd(t+'.txd',tc); return next((decode(b,x).convert('RGBA'),cc) for x in textures(b) if x['name']==nm)
A=dict(a='homies_1 homies_2 eris_5 eris_3 eris_1 eris_2 heat_04 heat_01 heat_02 heat_03 cokopops_1 bobo_2 bobo_3 bobobillboard1 prolaps01 prolaps02 didersachs01|ads003 copy|billbd1_lae sunbillb03 cj_sprunk_front2 victim_bboard base5_1 zombiegeddon',
 b='grove ganggraf01_la ganggraf02_la ganggraf03_la ganggraf04_la ganggraf01_la_m cleargraf01_la cleargraf02_la mural01_la mural02_la mural03_la mural04_la mural05_la mural06_la mural07_la shutter01la shutter02la shutter03la shutter04la frontyard kilotray rollin vagos temple',
 c='sanpedpawn2 sanpedpawn2c snpedsigx2 downtsign1_la downtsign2_la sjmlashop5 lasclean4 lasclean5 snpedpost1 snpedpost1a snpedpost1b black256 pizzasign_lae pizzasign2la cluckbell02_law cluckbell01_law clukpost1_lae2 burgershotsign1_256 dt_ammu_sign1 dt_ammu_sign2 laspryshpsig1 sprysig2 reeces_lae lastat4',
 d='sl_pornshopla1 sl_pornshopla1b comptsign2_lae bincoslae2_128 laglaswall2 las69str2 sanpshop4 sanpshop2 liqdel1 comptsign3_lae comptsign4_lae greenbot1_lae2 gangsign3_lae gangsign4_lae gangsign5_lae comptsign8_lae comptsign1_lae comptsign7_lae brokesign1 comptfurnitsign1 comptfurnitsign2 comptfurnitsign3 lasplaza8 lasplaza91')
if __name__=='__main__':
    for k,s in A.items():
        L=[x for p in s.split('|') for x in ([p] if p=='ads003 copy' else p.split())]; o=Image.new('RGB',(6*320,4*284),(105,60,115)); d=ImageDraw.Draw(o)
        for i,n in enumerate(L[:24]):
            im,cc=get(n); im.save(f'orig/{n}.png'); f=min(316/im.width,262/im.height); t=im.resize((int(im.width*f),int(im.height*f)),Image.LANCZOS); X,Y=i%6*320,i//6*284; o.paste(t,(X,Y),t); a=im.getchannel('A').getextrema(); d.text((X+2,Y+266),f'{n} {im.width}x{im.height} {cc[:4]} a{a}',fill=(255,255,255))
        o.save(f'big_{k}.png')
