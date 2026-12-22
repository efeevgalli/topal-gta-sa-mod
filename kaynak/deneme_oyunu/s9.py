from s8 import *
x,y,z=[float(a) for a in sys.argv[3:6]]; H=[int(a) for a in sys.argv[6:]]
o=Image.new('RGB',(1920,360*len(H)))
g(f'op 015D 1.0\nop 01B6 1\nop 00C0 21 0\nop 04E4 {x} {y}\nop 03CB {x} {y} {z}\nop 00A1 ped {x} {y} {z-2}\n'+cam((x,y,z),0,-.2)+'wait 2200',9)
for i,h in enumerate(H):
    for j,b in enumerate((117,235)):
        g(f'op 015D 1.0\nw 70FA88 b {b}\n'+cam((x,y,z),h,-.22)+f'wait 300\nop 015D 0.0\nwait 60\nshot p{b}a',6); g(f'w 71162C b 0\nwait 50\nshot p{b}b\nw 71162C b 50',5); d=kare(f'p{b}b')-kare(f'p{b}a')
        o.paste(Image.fromarray(np.clip(d*10,0,255).astype('uint8')).resize((640,360),Image.BOX).point(lambda v:min(255,v*3)).convert('RGB'),(640*(j+1),360*i))
    o.paste(Image.open(cizgi.T+'p235a.bmp').convert('RGB').resize((640,360),Image.LANCZOS),(0,360*i))
o.save('o.png'); g('op 015D 1.0',2)
