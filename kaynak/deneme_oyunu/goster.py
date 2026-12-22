import sys; from PIL import Image
T='D:/GTASA_Yedek/Topal_deneme_oyun/resim/'
for n in sys.argv[2:]:
    im=Image.open(T+n+'.bmp').convert('RGB'); w=int(sys.argv[1]); im.resize((w,im.height*w//im.width),Image.LANCZOS).save(n+'.png')
