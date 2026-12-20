import struct,sys,os
NM={0x10:'Clump',0x1A:'GeometryList',0x0F:'Geometry',0x14:'Atomic',0x0E:'FrameList',0x116:'Skin',0x50E:'BinMesh',0x253F2FE:'NodeName',0x11E:'HAnim',0x06:'Texture',0x08:'MatList',0x07:'Material'}
CON={0x10,0x1A,0x0F,0x14,0x0E,0x03,0x06,0x08,0x07}
def walk(b,o,e,d=0):
    while o+12<=e:
        t,s,v=struct.unpack_from('<III',b,o)
        if t==0 or o+12+s>e: break
        yield t,o+12,s,d
        if t in CON: yield from walk(b,o+12,o+12+s,d+1)
        o+=12+s
for p in sys.argv[1:]:
    b=open(p,'rb').read(); g=0; out=[]; names=[];tex=[]
    par=0
    for t,o,s,d in walk(b,0,len(b)):
        if t==0x0F:
            fl,nt,nv,nm=struct.unpack_from('<IIII',b,o+12); out.append(f'geo{g}: verts {nv} tris {nt} morph {nm} flags {fl:#x}'); g+=1
        if t==0x253F2FE: names.append(b[o:o+s].decode('latin1'))
        if t==0x116: out.append(f'  skin bones={b[o]} used={b[o+1]} maxw={b[o+2]}')
        if t==0x06:
            q=o+12+struct.unpack_from('<I',b,o+4)[0]; tex.append(b[q+12:q+12+struct.unpack_from('<I',b,q+4)[0]].split(b'\0')[0].decode('latin1'))
    print(os.path.basename(p),'| tex',sorted(set(tex)),'| frames',len(names),names[:3]); [print('   ',x) for x in out]
