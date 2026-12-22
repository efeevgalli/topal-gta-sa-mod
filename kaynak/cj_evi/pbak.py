from PIL import Image
o=Image.new('RGB',(2100,1500),(90,150,220)); x=y=h=0
for n in('cam_salon','cam_salon2','cam_oda','cam_mutfak','cam_koridor','man_kuzey','man_kapi','man_yatak','man_mutS','man_mutE'):
    im=Image.open(f'rn/{n}.png').convert('RGBA'); im.thumbnail((640,460))
    if x+im.width>2100: x=0; y+=h+8; h=0
    o.paste(im,(x,y),im); x+=im.width+8; h=max(h,im.height)
o.save('rn/pencereler.png')
