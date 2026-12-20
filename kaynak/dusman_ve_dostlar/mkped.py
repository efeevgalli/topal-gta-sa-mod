"""builds the characters' txd files: only the clothes picture changes, every other picture is copied byte for byte"""
import sys,os,struct,numpy as np; sys.path[:0]=['..','../city']
from PIL import Image; from dump import tc,rd; from txdlib import textures,decode,chunks,enc; from gangs import J as A; from law import J as B
ck=lambda t,d,v:struct.pack('<III',t,len(d),v)+d
OUT='outf' if 'friends' in sys.argv else 'out'
def make(m):
    b=rd(m+'.txd',tc); L=list(chunks(b,0,len(b))); body=b''; done=0
    for ty,o,s,v in L:
        if ty!=0x16: continue
        inner=list(chunks(b,o+12,o+12+s)); st=inner[0]; head=b[st[1]:st[1]+12+st[2]]; tail=[]; nt=0
        for t2,o2,s2,v2 in inner[1:]:
            raw=b[o2:o2+12+s2]
            if t2!=0x15: body+=raw; continue
            nt+=1; d=o2+24; nm=b[d+8:d+40].split(b'\0')[0].decode('latin1'); f=f'new/{m}__{nm}.png'
            if not os.path.exists(f): body+=raw; continue
            im=Image.open(f).convert('RGB'); w,h=im.size; px=b''; n=0
            while 1:
                q=im if im.size==(w,h) else im.resize((w,h),Image.BOX); e=enc(q,b'DXT1'); px+=struct.pack('<I',len(e))+e; n+=1
                if min(w,h)<=4: break
                w//=2; h//=2
            W,H=im.size; fmt,d3d,_,_,dep,mips,rt,comp=struct.unpack_from('<IIHHBBBB',b,d+72); ff,=struct.unpack_from('<I',b,d+4); ff=(ff&~0xFF)|6; f2=(((fmt&~0x9000)&0xFFFFFFFF)|0x8000)&~0xF00|0x200
            hd=b[d:d+4]+struct.pack('<I',ff)+b[d+8:d+72]+struct.pack('<I4sHHBBBB',f2,b'DXT1',W,H,16,n,rt,8); ext=b[o2+24+struct.unpack_from('<I',b,o2+16)[0]:o2+12+s2]; body+=ck(0x15,ck(1,hd+px,v2)+ext,v2); done+=1
        new=ck(0x16,head+body,v)
    assert done==1,(m,done); open(f'{OUT}/{m}.txd','wb').write(new)
    T=list(textures(new)); Q=list(textures(b)); assert [t['name'] for t in T]==[t['name'] for t in Q]
    for t,q in zip(T,Q):
        im=decode(new,t)
        if os.path.exists(f"new/{m}__{t['name']}.png"): e=np.abs(np.array(im.convert('RGB')).astype(int)-np.array(Image.open(f"new/{m}__{t['name']}.png").convert('RGB'))).mean(); assert e<6,(m,e)
        else: assert im.tobytes()==decode(b,q).tobytes()
    return m,len(b),len(new),[(t['w'],t['h'],t['cc'],t['mips']) for t in T]
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    from friends import J as FR
    L=list(FR) if 'friends' in sys.argv else list(A)+list(B)
    with ProcessPoolExecutor(8) as ex: R=list(ex.map(make,L))
    print(len(R),'files',sum(r[1] for r in R)//1024,'->',sum(r[2] for r in R)//1024,'KB'); print(R[0],R[5],R[-1])
