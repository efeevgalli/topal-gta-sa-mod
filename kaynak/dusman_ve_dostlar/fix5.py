import re
def ed(p,L):
    s=open(p,encoding='utf-8').read()
    for a,b in L: assert s.count(a)==1,(p,s.count(a),a); s=s.replace(a,b)
    open(p,'w',encoding='utf-8').write(s)
ed('law.py',[("(p.uvput(stack([(txt('POLİS','B',W),1.),(txt(sub,'D',W),.86)],.05),cx-28,292,cx+28,330) if","(p.put(stack([(txt('POLİS','B',W),1.),(txt(sub,'D',W),.86)],.05),'B',1.37,.27) if")])
ed('gangs.py',[("'B',1.27,.27)","'B',1.27,.20,cx=-.008)"),("50,170,86,208)","53,159,83,193)")])
s=open('mkped.py').read(); i=s.index("            W,H=im.size;"); j=s.index("    assert done==1"); s=s[:i]+"""            W,H=im.size; fmt,d3d,_,_,dep,mips,rt,comp=struct.unpack_from('<IIHHBBBB',b,d+72); ff,=struct.unpack_from('<I',b,d+4); ff=(ff&~0xFF)|6; f2=(((fmt&~0x9000)&0xFFFFFFFF)|0x8000)&~0xF00|0x200
            hd=b[d:d+4]+struct.pack('<I',ff)+b[d+8:d+72]+struct.pack('<I4sHHBBBB',f2,b'DXT1',W,H,16,n,rt,8); ext=b[o2+24+struct.unpack_from('<I',b,o2+16)[0]:o2+12+s2]; body+=ck(0x15,ck(1,hd+px,v2)+ext,v2); done+=1
        new=ck(0x16,head+body,v)
"""+s[j:]; open('mkped.py','w').write(s)
