import ctypes,time
from ctypes import wintypes as w
U=ctypes.WinDLL('user32'); U.PostMessageW.argtypes=[w.HWND,w.UINT,w.WPARAM,w.LPARAM]
def pencere():
    pid=int(open('D:/GTASA_Yedek/Topal_deneme_oyun/pid.txt').read()); out=[]
    P=ctypes.WINFUNCTYPE(w.BOOL,w.HWND,w.LPARAM)
    def f(h,l):
        q=w.DWORD(); U.GetWindowThreadProcessId(h,ctypes.byref(q)); c=ctypes.create_unicode_buffer(80); U.GetClassNameW(h,c,80)
        if q.value==pid and c.value.startswith('Grand theft'): out.append(h)
        return True
    U.EnumWindows(P(f),0); return out[0]
def bas(vk,sn=.15):
    h=pencere(); sc=U.MapVirtualKeyW(vk,0); e=1<<24 if vk in(0x25,0x26,0x27,0x28,0x2D,0x2E) else 0
    U.PostMessageW(h,0x100,vk,1|sc<<16|e); time.sleep(sn); U.PostMessageW(h,0x101,vk,1|sc<<16|e|3<<30)
def tut(vk,on):
    h=pencere(); sc=U.MapVirtualKeyW(vk,0); e=1<<24 if vk in(0x25,0x26,0x27,0x28) else 0; U.PostMessageW(h,0x100 if on else 0x101,vk,1|sc<<16|e|(0 if on else 3<<30))
