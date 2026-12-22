import subprocess; from PIL import Image; from concurrent.futures import ThreadPoolExecutor
W,H=1600,900; bg=Image.open('D:/GTASA_Yedek/Topal_hud_kaynak/shots/nohud.png').convert('RGB').resize((W,H),Image.LANCZOS); open('bgt.raw','wb').write(bg.tobytes())
def one(s): subprocess.run(['./telshots.exe',str(W),str(H),'bgt.raw',f'tel/o{s}.raw',str(s)],check=True); return Image.frombytes('RGB',(W,H),open(f'tel/o{s}.raw','rb').read())
with ThreadPoolExecutor(8) as ex: L=list(ex.map(one,range(16)))
[im.save(f'tel/s{i}.png') for i,im in enumerate(L)]; S=Image.new('RGB',(4*350,4*620))
for i,im in enumerate(L): S.paste(im.crop((1250,280,1600,900)) if i!=12 else im.resize((350,197)),(i%4*350,i//4*620))
S.save('tel/sheet.png')
