# kurulumsuz paketi (ve setup'in icine gomulen ayni paketi) hazirlar
import zipfile,os,sys
M=sys.argv[1].rstrip('/')+'/'; K=os.path.dirname(os.path.abspath(__file__)).replace('\\','/')+'/'; O=K+'../cikti/Topal_Mod_Kurulumsuz.zip'
F=['Topal Arabalar','Topal CJ Evi','Topal Dostlar','Topal Dusmanlar','Topal Ev','Topal Gorevler','Topal HUD','Topal Isaretler','Topal Menu','Topal Sehir','Topal Silahlar','Topal Skin']; n=s=0; seen=set()
A=[('cleo5',lambda x:not x.startswith('cleo_readme/')),('modloader',lambda x:x.startswith('modloader')),('silentpatch',lambda x:x!='ReadMe.txt'),('widescreenfix',lambda x:x.startswith('scripts/'))]
with zipfile.ZipFile(O,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
    z.write(K+'BENIOKU.txt','BENIOKU.txt')
    for x in sorted(os.listdir(K+'lisans')): z.write(K+'lisans/'+x,'lisanslar/'+x)
    for a,ok in A:
        with zipfile.ZipFile(K+'yukleyici/'+a+'.zip') as y:
            for i in y.infolist():
                if ok(i.filename): assert i.filename not in seen,i.filename; seen.add(i.filename); z.writestr(i,y.read(i),compress_type=zipfile.ZIP_DEFLATED,compresslevel=9)
    for f in F:
        B=next(q for q in [x.rstrip('/')+'/' for x in sys.argv[:1:-1]]+[M] if os.path.isdir(q+f))      # sonraki klasorler oncekilerin yerine gecer
        for d,_,L in os.walk(B+f):
            for x in sorted(L):
                if x.lower().endswith('.log'): continue
                p=os.path.join(d,x); z.write(p,'modloader/'+os.path.relpath(p,B).replace('\\','/'),compresslevel=6); n+=1; s+=os.path.getsize(p)
print(n,'topal files',s//2**20,'MB, loader files',len(seen),'->',os.path.getsize(O)//2**20,'MB')
