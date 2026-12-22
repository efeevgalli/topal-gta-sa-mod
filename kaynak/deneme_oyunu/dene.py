from kom import gonder
import re
def r(*k):                       # mission locals
    t=gonder(''.join('r %X %s\n'%(0xA48960+4*int(str(i).strip('f')),'f' if str(i).endswith('f') else 'd') for i in k),6); return re.findall(r'= (-?[\d.]+)',t)
def g(t,s=30): return gonder(t if t.endswith('\n') else t+'\n',s)
