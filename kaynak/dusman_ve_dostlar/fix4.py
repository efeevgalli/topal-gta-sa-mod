def ed(p,L):
    s=open(p,encoding='utf-8').read()
    for a,b in L: assert s.count(a)==1,(p,s.count(a),a); s=s.replace(a,b)
    open(p,'w',encoding='utf-8').write(s)
ed('law.py',[("A=p.r((94,408,146,498),f=p.lum<70)","A=p.r((94,408,146,512),(238,219,248,227),f=p.lum<70)"),
 ("p.uvput(stack([(txt('POLİS','B',W),1.),(txt(sub,'D',W),.86)],.05),cx-23,306,cx+23,340).put(","(p.uvput(stack([(txt('POLİS','B',W),1.),(txt(sub,'D',W),.86)],.05),cx-28,292,cx+28,330) if p.m=='pulaski' else p).put(")])
ed('gangs.py',[("'B',1.26,.28) if 0 else p.uvput(baba(),40,22,92,72,flip=Image.ROTATE_180)","'B',1.27,.27)"),("51,158,85,196)","50,170,86,208)")])
