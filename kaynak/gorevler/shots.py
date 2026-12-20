import subprocess,sys; from PIL import Image
bg=Image.open('D:/GTASA_Yedek/Topal_hud_kaynak/shots/nohud.png').convert('RGB'); print(bg.size)
W,H=1600,900; bg=bg.resize((W,H),Image.LANCZOS); open('bg.raw','wb').write(bg.tobytes())
L=[]
for s in range(12): subprocess.run(['./shots.exe',str(W),str(H),'bg.raw',f'o{s}.raw',str(s)],check=True); L.append(Image.frombytes('RGB',(W,H),open(f'o{s}.raw','rb').read()))
S=Image.new('RGB',(W*2,H*6)); [S.paste(im,(i%2*W,i//2*H)) for i,im in enumerate(L)]; S.save('prev.png'); [im.save(f'p{i}.png') for i,im in enumerate(L)]
S.resize((W*2*5//8,H*6*5//8),Image.LANCZOS).save('prev_s.png')

S=Image.new('RGB',(1600,1350)); [S.paste(L[k].resize((800,450),Image.LANCZOS),(j%2*800,j//2*450)) for j,k in enumerate((6,7,8,9,10,11))]; S.save('prev_y.png')
