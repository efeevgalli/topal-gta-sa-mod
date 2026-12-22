import sys; sys.argv=['x']
exec(open('tex.py',encoding='utf8').read().split('if __name__')[0])
im=Image.new('RGB',(1024,96),(14,8,28)); im=neon(im,'GİZLİ FİGÜRLER',(170,14,854,84),'arialbd.ttf',(176,66,232),w=4)
for x in(56,968): q=ImageDraw.Draw(im); q.polygon([(x+30*np.sin(k*np.pi/5)*(1 if k%2==0 else .45),50-30*np.cos(k*np.pi/5)*(1 if k%2==0 else .45)) for k in range(10)],fill=(255,196,70))
im.resize((512,64),Image.LANCZOS).save('tx/tev_raf.png')
