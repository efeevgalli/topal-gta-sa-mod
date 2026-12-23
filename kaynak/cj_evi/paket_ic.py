# -*- coding: utf-8 -*-
"""renews only the rooms in the finished mod folder: models and solid shapes; outside of the house and all pictures stay as they are"""
import shutil,os,filecmp; KUR='D:/SteamLibrary/steamapps/common/Grand Theft Auto San Andreas/modloader/Topal CJ Evi'; s=open('paket.py',encoding='utf8').read()
cutp=lambda a,b:s[s.index(a):s.index(b)]
h=s[:s.index("z,K=load('ev'); BD={}")].replace("shutil.rmtree(OUT,ignore_errors=True); os.makedirs(OUT+'data/maps/topal'); os.makedirs(OUT+'stream')","shutil.rmtree(OUT,ignore_errors=True); shutil.copytree(KUR,OUT)")
exec(compile(h,'h','exec'))
exec(compile(cutp("def hidden(n)","for i in(17697").replace("hidden('tcj_bos'); ",""),'a','exec')); TXD={}
exec(compile(cutp("zi,Ki=load('icev')","hidden(IDE[14478][0]); TXD"),'b','exec'))
import txdlib
def names_(f): b=open(f,'rb').read(); import re; return b
for t,u in TXD.items():
    b=open(KUR+'/stream/'+t+'.txd','rb').read(); miss=[x for x in u if x.encode()+b'\0' not in b]; 
    if miss: open(OUT+'stream/'+t+'.txd','wb').write(txd(u)); print('new picture file',t,miss)
exec(compile(cutp("def colm(","J=json.load("),'c','exec')); exec(compile(cutp("def redo(","bare=lambda"),'d','exec')); exec(compile(cutp("def room(","def ipl("),'e','exec'))
print(INFO); assert all(v[0]<65000 and v[1]<65000 for v in INFO.values())
for d,_,ff in os.walk(OUT):
    for f in ff:
        p=os.path.join(d,f); q=KUR+'/'+os.path.relpath(p,OUT)
        if not filecmp.cmp(p,q,False): print('changed',os.path.relpath(p,OUT),os.path.getsize(q),'->',os.path.getsize(p))
