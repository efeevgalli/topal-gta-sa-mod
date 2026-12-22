import ctypes,sys
from ctypes import wintypes as w
K=ctypes.WinDLL('kernel32',use_last_error=True); PS=ctypes.WinDLL('psapi')
K.OpenProcess.restype=w.HANDLE; PS.EnumProcessModulesEx.argtypes=[w.HANDLE,ctypes.c_void_p,w.DWORD,ctypes.c_void_p,w.DWORD]; PS.GetModuleBaseNameW.argtypes=[w.HANDLE,ctypes.c_void_p,ctypes.c_wchar_p,w.DWORD]
def taban(name):
    pid=int(open('D:/GTASA_Yedek/Topal_deneme_oyun/pid.txt').read()); h=K.OpenProcess(0x410,0,pid); m=(ctypes.c_void_p*600)(); n=w.DWORD(); PS.EnumProcessModulesEx(h,m,ctypes.sizeof(m),ctypes.byref(n),3)
    for i in range(n.value//ctypes.sizeof(ctypes.c_void_p)):
        b=ctypes.create_unicode_buffer(260); PS.GetModuleBaseNameW(h,m[i],b,260)
        if b.value.lower()==name.lower(): return m[i]
if __name__=='__main__':
    from dene import *
    B=taban('TopalGorev.asi'); print(hex(B)); rd=lambda off,n: [int(x,16) for x in re.findall(r'\(([0-9A-F]+)\)',g(''.join('r %X d\n'%(B+off+4*i) for i in range(n)),6))]
    s=lambda x: x-(1<<32) if x>>31 else x
    print('opt_saka',rd(0x97690,1),'cm',s(rd(0x9704c,1)[0])); print('R',[s(x) for x in rd(0x97068,12)]); print('SKA',[s(x) for x in rd(0x99d20,12)]); print('T',[hex(x) for x in rd(0x98440,4)]); print('CH',[s(x) for x in rd(0x98538,6)]); print('g',[hex(x) for x in rd(0x98088,60)])
