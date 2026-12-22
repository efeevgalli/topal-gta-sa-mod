import struct,numpy as np
G='D:/SteamLibrary/steamapps/common/Grand Theft Auto San Andreas/audio/'
PK=['FEET','GENRL','PAIN_A','SCRIPT','SPC_EA','SPC_FA','SPC_GA','SPC_NA','SPC_PA']
_b=open(G+'CONFIG/BankLkup.dat','rb').read()
def bank(k):
    pk,off,sz=struct.unpack_from('<B3xII',_b,12*k); f=open(G+'SFX/'+PK[pk],'rb'); f.seek(off); h=f.read(4804); n=struct.unpack_from('<H',h)[0]; d=f.read(sz); R=[]
    for i in range(n):
        o,lp,hz,hr=struct.unpack_from('<IiHh',h,4+12*i); e=struct.unpack_from('<I',h,4+12*(i+1))[0] if i+1<n else sz
        R.append((np.frombuffer(d[o:e],'<i2').astype(float)/32768,hz,lp,hr))
    return PK[pk],R
