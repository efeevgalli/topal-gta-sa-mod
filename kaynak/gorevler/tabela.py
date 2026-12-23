"""topalev.txd: the sign over the board says PUAN PANOSU. Only the blocks of that sign change, in every size of the picture."""
import sys,struct,numpy as np; sys.path.insert(0,'.'); import tex; from PIL import Image,ImageDraw
SRC='D:/SteamLibrary/steamapps/common/Grand Theft Auto San Andreas/modloader/Topal Ev/topalev.txd'; OUT=sys.argv[1]; b=bytearray(open(SRC,'rb').read()); W=H=1024
o=24+struct.unpack_from('<I',b,16)[0]
while b[o+32:o+64].split(b'\0')[0]!=b'tev_tabela': o+=12+struct.unpack_from('<I',b,o+4)[0]
q=o+24+88; c5=lambda v:np.stack([(v>>11&31)*255//31,(v>>5&63)*255//63,(v&31)*255//31],-1)
def dec(d,w,h):
    a=np.frombuffer(d,'<u2').reshape(-1,4); c0,c1=a[:,0].astype(int),a[:,1].astype(int); k=a[:,2].astype(np.uint32)|a[:,3].astype(np.uint32)<<16; A,B=c5(c0),c5(c1); P=np.stack([A,B,(2*A+B)//3,(A+2*B)//3],1); f=c0<=c1; P[f,2]=(A[f]+B[f])//2; P[f,3]=0
    i=(k[:,None]>>(2*np.arange(16,dtype=np.uint32)))&3; px=P[np.arange(len(a))[:,None],i]; return px.reshape(h//4,w//4,4,4,3).swapaxes(1,2).reshape(h,w,3).astype('u1')
def enc(px):                                               # one 4x4 block, the ends along the main direction
    p=px.reshape(16,3).astype(float); m=p.mean(0); u,s,v=np.linalg.svd(p-m); t=(p-m)@v[0]; best=None
    for sh in(0,.04,.09):
        lo,hi=t.min(),t.max(); e=(hi-lo)*sh; X=[np.clip(m+v[0]*z,0,255) for z in(hi-e,lo+e)]; C=[int(round(x[0]/255*31))<<11|int(round(x[1]/255*63))<<5|int(round(x[2]/255*31)) for x in X]
        if C[0]<C[1]: C=C[::-1]
        A,B=c5(np.array(C[0])),c5(np.array(C[1])); P=np.stack([A,B,(2*A+B)//3,(A+2*B)//3]) if C[0]>C[1] else np.stack([A]*4); d=((p[:,None]-P[None])**2).sum(2); i=d.argmin(1); er=d.min(1).sum()
        if C[0]==C[1]: i[:]=0
        if best is None or er<best[0]: best=(er,struct.pack('<HHI',C[0],C[1],sum(int(z)<<(2*n) for n,z in enumerate(i))))
    return best[1]
old=dec(bytes(b[q+4:q+4+W*H//2]),W,H); Image.fromarray(old).crop((0,268,1024,386)).save('eski_tabela.png')
p=Image.new('RGB',(512,118),(20,10,40)); h=118; p=tex.neon(p,'PUAN PANOSU',(int(h*.35),int(h*.2),512-int(h*.35),int(h*.8)),'impact.ttf',(90,255,130),w=3); ImageDraw.Draw(p).rectangle([3,3,508,h-4],outline=(90,255,130),width=3)
w=W; n=0; pos=q; full=Image.fromarray(old); full.paste(p,(0,268)); lv=0
while w>=4 and lv<b[o+24+83]:
    sz=struct.unpack_from('<I',b,pos)[0]; assert sz==max(1,w//4)**2*8,(sz,w); pos+=4; f=W//w; now=dec(bytes(b[pos:pos+sz]),w,w).copy(); s=np.array(full.crop((0,268-268%f,512,386)).resize((512//f,(386-268+268%f)//f),Image.LANCZOS)); y0=(268+f-1)//f; y1=386//f; big=np.array(full.resize((w,w),Image.LANCZOS)) if f>1 else np.array(full); now[y0:y1,:512//f]=big[y0:y1,:512//f]
    for by in range(y0//4,(y1+3)//4):
        for bx in range(0,512//f//4): b[pos+(by*(w//4)+bx)*8:pos+(by*(w//4)+bx)*8+8]=enc(now[by*4:by*4+4,bx*4:bx*4+4]); n+=1
    pos+=sz; w//=2; lv+=1
open(OUT,'wb').write(b); a0=open(SRC,'rb').read(); assert len(a0)==len(b); d=np.frombuffer(a0,'u1')!=np.frombuffer(bytes(b),'u1'); w0=np.nonzero(d)[0]; print('blocks',n,'sizes',lv,'bytes changed',int(d.sum()),'from',w0.min(),'to',w0.max(),'texture from',q,'to',o+12+struct.unpack_from('<I',b,o+4)[0])
new=dec(bytes(b[q+4:q+4+W*H//2]),W,H); S=Image.new('RGB',(1024,860)); S.paste(Image.fromarray(old).crop((0,130,1024,480)),(0,0)); S.paste(Image.fromarray(new).crop((0,130,1024,480)),(0,355)); z=q+4+W*H//2+4; S.paste(Image.fromarray(dec(bytes(b[z:z+131072]),512,512)).crop((0,65,512,240)),(0,700)); S.save('tabela_karsi.png')
