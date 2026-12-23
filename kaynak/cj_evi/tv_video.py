"""frames of the TV: every picture with all its smaller levels in the form the graphics card reads -> televizyon.dat"""
import sys,struct,glob; from PIL import Image; from multiprocessing import Pool
sys.path.insert(0,'../cjev')
def one(f):
    from txdlib import enc; im=Image.open(f).convert('RGBA'); w,h=im.size; o=b''
    while 1:
        o+=enc(im.resize((w,h),Image.LANCZOS) if im.size!=(w,h) else im,b'DXT1')
        if min(w,h)<=4: break
        w//=2; h//=2
    return o
if __name__=='__main__':
    F=sorted(glob.glob('f_*.png'))
    with Pool(8) as p: L=p.map(one,F)
    assert len({len(x) for x in L})==1; open('televizyon.dat','wb').write(struct.pack('<4s5I',b'TTV1',512,256,len(L),15,len(L[0]))+b''.join(L)); print(len(L),'frames',len(L[0]),'bytes each',round(sum(map(len,L))/1e6,1),'MB')
