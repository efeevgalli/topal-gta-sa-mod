import sys,json; from PIL import Image
L=[c[0] for c in json.load(open(sys.argv[1]))]; k=int(sys.argv[3]); I=[Image.open(f'rn/{n}.png').convert('RGB') for n in L]; w,h=I[0].size; o=Image.new('RGB',(w*k,h*((len(I)+k-1)//k))); [o.paste(im,(i%k*w,i//k*h)) for i,im in enumerate(I)]; o.save(sys.argv[2])
