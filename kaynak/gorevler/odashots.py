import subprocess; from PIL import Image
E='CALISMA/ev/rn/'; W,H=1600,900; L=[]
for s,b in((12,'s0'),(13,'s3'),(14,'s7'),(15,'s2'),(16,'s2'),(17,'s1'),(18,'s5')):
    open('bgo.raw','wb').write(Image.open(E+b+'.png').convert('RGB').resize((W,H)).tobytes()); subprocess.run(['./odashots.exe',str(W),str(H),'bgo.raw','oo.raw',str(s)],check=True); im=Image.frombytes('RGB',(W,H),open('oo.raw','rb').read()); im.save(f'p{s}.png'); L.append(im)
for s in(0,2,3,6,8,10): subprocess.run(['./odashots.exe',str(W),str(H),'bg.raw','oo.raw',str(s)],check=True); im=Image.frombytes('RGB',(W,H),open('oo.raw','rb').read()); im.save(f'p{s}.png'); L.append(im)
S=Image.new('RGB',(2000,7*562)); [S.paste(im.resize((1000,562),Image.LANCZOS),(i%2*1000,i//2*562)) for i,im in enumerate(L)]; S.save('prev_oda.png')
