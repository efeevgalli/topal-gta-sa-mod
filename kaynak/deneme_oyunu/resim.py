from s3 import *
g('op 01B6 1\nop 00C0 12 0\nop 01B4 0 0\nop 00A1 ped 2496.1 -1708.3 1013.75\nop 0173 ped 0.0\nwait 2500\n'+cam((2496.05,-1711.6,1015.75),0,-.07)+'wait 500\nshot rs',9); im=Image.open(cizgi.T+'rs.bmp').convert('RGB'); print(im.size); im.resize((1600,900),Image.LANCZOS).save('cj_evi_ici.jpg',quality=88)
