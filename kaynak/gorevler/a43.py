import subprocess; from PIL import Image; W,H=1200,900; S=Image.new('RGB',(1600,1200+450))
for i,s in enumerate((30,31,32,33)):
    r=subprocess.run(['./odashots.exe',str(W),str(H),'b43.raw','tel/a.raw',str(s)]); print(s,r.returncode); S.paste(Image.frombytes('RGB',(W,H),open('tel/a.raw','rb').read()).resize((800,600)),(i%2*800,i//2*600))
import PIL; bg=Image.frombytes('RGB',(W,H),open('b43.raw','rb').read()).resize((1600,900)); open('b169.raw','wb').write(bg.tobytes()); subprocess.run(['./odashots.exe','1600','900','b169.raw','tel/a.raw','31']); S.paste(Image.frombytes('RGB',(1600,900),open('tel/a.raw','rb').read()).resize((800,450)),(0,1200)); S.save('a43.png')
