"""read-only look at the running game: which code bytes did the other add-ons change (compared with the exe)"""
import ctypes as c,subprocess,sys; from ctypes import wintypes as w; from exe import at
k=c.windll.kernel32; pid=int(next(l.split()[1] for l in subprocess.run('tasklist',capture_output=True,text=True,errors='ignore').stdout.splitlines() if l.lower().startswith('gta-sa.exe')))
k.OpenProcess.restype=w.HANDLE; h=k.OpenProcess(0x0410,False,pid)
def rd(a,n): b=c.create_string_buffer(n); r=c.c_size_t(); assert k.ReadProcessMemory(w.HANDLE(h),c.c_void_p(a),b,c.c_size_t(n),c.byref(r)),k.GetLastError(); return b.raw
def diff(a,b):
    x,y=rd(a,b-a),at(a,b-a); i=0; o=[]
    while i<b-a:
        if x[i]!=y[i]:
            j=i
            while j<b-a and x[j:j+6]!=y[j:j+6]: j+=1
            o.append((hex(a+i),y[i:j].hex(),x[i:j].hex())); i=j
        i+=1
    return o
if __name__=='__main__':
    for r in sys.argv[1:]:
        a,b=[int(v,16) for v in r.split('-')]; print(r); [print('  ',*d) for d in diff(a,b)]
