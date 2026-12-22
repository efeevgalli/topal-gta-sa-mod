from olcses import *
def pr(ad,x,hz):
    x=x[:int(.1*hz)]; b=np.array(B(x,hz)); print(f'{ad:14s}',' '.join(f'{v-b.max():5.0f}' for v in b))
if __name__=='__main__':
    print(' '*14,'  45    90   180   355   710  1400  2800  5600 11200')
    R=bank(143)[1]
    for i in (0x00,0x03,0x06,0x15,0x1A,0x24,0x28,0x3B): pr('eski %02X'%i,R[i][0],R[i][1])
    for i,a in ((0x34,'topal01'),(0x4D,'fisilti'),(0x35,'yedibela'),(0x49,'pompa'),(0x4A,'uclu'),(0x1E,'davul'),(0x1D,'ari'),(0x11,'cekirge'),(0x12,'poyraz'),(0x41,'iznik'),(0x19,'tr1'),(0x1A,'osmanli'),(0x1B,'simsek'),(0,'g0'),(3,'g1'),(6,'g2'),(0x15,'g3'),(0x24,'govde'),(0x28,'yuz'),(0x3B,'ezme')): pr(a,*rd(143,i))
    R=bank(27)[1]
    for i in (1,4,7,0xA,0xD,0x10,0x13): pr('eski27 %02X'%i,R[i][0],R[i][1]); pr('yeni27',*rd(27,i))
    R=bank(52)[1]
    for i in (1,2,3,4): pr('eski52 %02X'%i,R[i][0],R[i][1]); pr('yeni52',*rd(52,i))
