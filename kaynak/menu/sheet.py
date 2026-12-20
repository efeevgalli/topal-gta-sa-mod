import sys; from PIL import Image
I=[Image.open(f'pv/{n}.png').convert('RGB').resize((640,360),1) for n in sys.argv[1:]]; o=Image.new('RGB',(1920,-(-len(I)//3)*360)); [o.paste(i,(k%3*640,k//3*360)) for k,i in enumerate(I)]; o.save('pv/sheet.png')
