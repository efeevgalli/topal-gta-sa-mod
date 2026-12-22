import subprocess; from PIL import Image; W,H=1600,900; L=[]
for s,b in((20,'kt'),(21,'km2'),(22,'km5')):
    open('bgo.raw','wb').write(Image.open(f'../evf/rn/{b}.png').convert('RGB').resize((W,H)).tobytes()); subprocess.run(['./odashots.exe',str(W),str(H),'bgo.raw','oo.raw',str(s)],check=True); im=Image.frombytes('RGB',(W,H),open('oo.raw','rb').read()); im.save(f'p{s}.png'); L.append(im)
S=Image.new('RGB',(W,H*3//2)); S.paste(L[0].resize((W//2,H//2)),(0,0)); S=Image.new('RGB',(1600,1350)); S.paste(L[0].resize((1600,900)),(0,0)); S.paste(L[1].resize((800,450),Image.LANCZOS),(0,900)); S.paste(L[2].resize((800,450),Image.LANCZOS),(800,900)); S.save('prev_kiyafet.png')
