import ctypes as c,sys; from ctypes import wintypes as w; from canli import h,rd
ps=c.windll.psapi; H=w.HANDLE(h); M=(c.c_void_p*1024)(); n=w.DWORD(); ps.EnumProcessModulesEx(H,M,c.sizeof(M),c.byref(n),1)
class I(c.Structure): _fields_=[('b',c.c_void_p),('s',w.DWORD),('e',c.c_void_p)]
L=[]
for i in range(n.value//8):
    if not M[i]: continue
    s=c.create_unicode_buffer(260); ps.GetModuleBaseNameW(H,c.c_void_p(M[i]),s,260); x=I(); ps.GetModuleInformation(H,c.c_void_p(M[i]),c.byref(x),c.sizeof(x)); L.append((x.b,x.s,s.value))
who=lambda a:next((f'{n}+{a-b:X}' for b,s,n in L if b<=a<b+s),'?')
if __name__=='__main__':
    from exe import at; import struct
    print([n for b,s,n in L if n.lower().endswith(('.asi','.exe','.cleo'))]); print('58E842 ->',who(0x58E847+struct.unpack('<i',rd(0x58E843,4))[0]))
    # every changed call/jump in the code section and who owns it
    a0,a1=0x401000,0x857000; x,y=rd(a0,a1-a0),at(a0,a1-a0); import numpy as np
    d=np.nonzero(np.frombuffer(x,'u1')!=np.frombuffer(y,'u1'))[0]; print(len(d),'bytes differ'); R=[]; p=-99
    for i in d:
        if i-p>6: R.append([i,i])
        R[-1][1]=i; p=i
    for i,j in R:
        for k in(i-1,i,i-2):
            if x[k] in(0xE8,0xE9):
                t=a0+k+5+struct.unpack_from('<i',x,k+1)[0]
                if who(t)!='?' and not who(t).lower().startswith('gta'): print(hex(a0+k),'call' if x[k]==0xE8 else 'jmp',who(t)); break
