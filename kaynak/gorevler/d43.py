import subprocess; from PIL import Image; from concurrent.futures import ThreadPoolExecutor
W,H=1200,900; bg=Image.open('D:/GTASA_Yedek/Topal_hud_kaynak/shots/nohud.png').convert('RGB'); w=bg.height*4//3; bg=bg.crop(((bg.width-w)//2,0,(bg.width+w)//2,bg.height)).resize((W,H),Image.LANCZOS); open('b43.raw','wb').write(bg.tobytes())
J=[('telshots',s) for s in(0,2,6,9,11,14)]+[('odashots',s) for s in(0,3,12,13,14,15,17,18,20)]
def one(j): e,s=j; r=subprocess.run([f'./{e}.exe',str(W),str(H),'b43.raw',f'tel/q{e}{s}.raw',str(s)]); return Image.frombytes('RGB',(W,H),open(f'tel/q{e}{s}.raw','rb').read()) if r.returncode==0 else None
with ThreadPoolExecutor(8) as ex: L=list(ex.map(one,J))
S=Image.new('RGB',(5*480,3*360))
for i,im in enumerate(L):
    if im: S.paste(im.resize((480,360),Image.LANCZOS),(i%5*480,i//5*360))
S.save('d43.png'); print([j for j,i in zip(J,L) if i is None])
