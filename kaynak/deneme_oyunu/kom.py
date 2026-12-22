"""send commands to the test game and print the answer: python kom.py [seconds] < commands ; start: python kom.py ac"""
import sys,os,time,subprocess
T='D:/GTASA_Yedek/Topal_deneme_oyun/'
def alive():
    o=subprocess.run(['tasklist','/FI','IMAGENAME eq gta_sa.exe','/FO','CSV','/NH'],capture_output=True,text=True).stdout; return 'gta_sa.exe' in o
def ac():
    for f in('cevap.txt','komut.txt','komut.tmp'):
        if os.path.exists(T+f): os.remove(T+f)
    p=subprocess.Popen([T+'gta_sa.exe'],cwd=T,creationflags=0x00000008|0x00000200); open(T+'pid.txt','w').write(str(p.pid)); print('started',p.pid)
def gonder(txt,sn=60):
    a=os.path.getsize(T+'cevap.txt') if os.path.exists(T+'cevap.txt') else 0
    open(T+'komut.tmp','w',newline='\n').write(txt); os.replace(T+'komut.tmp',T+'komut.txt'); t=time.time(); b=''
    while time.time()-t<sn:
        time.sleep(.1)
        if os.path.exists(T+'cevap.txt'):
            f=open(T+'cevap.txt','rb'); f.seek(a); b=f.read().decode('cp1252','replace'); f.close()
            if '\nbitti' in '\n'+b: return b.replace('bitti\n','')
        if int((time.time()-t)*10)%20==0 and not alive(): return b+'\n!! THE GAME IS GONE'
    return b+'\n!! no end in %d s'%sn
if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='ac': ac()
    else: print(gonder(sys.stdin.read(),float(sys.argv[1]) if len(sys.argv)>1 else 60))
