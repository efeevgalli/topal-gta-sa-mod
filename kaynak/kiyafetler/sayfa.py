from PIL import Image; import sys; sys.path[:0]=['city']; from kit import T,grad,CYAN,VIO
N=['Grove Kapüşonlusu','Adana Forması','Sultan Pilotu','Gece Takımı','Maskeli Efsane']; P=[150,180,230,270,350]
a=Image.open(sys.argv[1]).convert('RGB'); w,h=a.size; o=Image.new('RGB',(w,h+90),(20,12,34)); o.paste(a,(0,90)); o.paste(grad((w,4),CYAN,VIO),(0,86))
for k in range(5): x=k*w//5; T(o,(x+15,10,x+w//5-15,46),N[k],'impact.ttf',c=(255,255,255)); T(o,(x+60,54,x+w//5-60,78),f'{P[k]} PUAN','impact.ttf',c=(255,196,70))
o.save(sys.argv[2])
