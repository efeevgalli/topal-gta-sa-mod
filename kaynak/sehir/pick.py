import pickle,numpy as np,collections,sys,io,contextlib
with contextlib.redirect_stdout(io.StringIO()): import scm
X=scm.X; jam=scm.jam
E,sc,who,I=pickle.load(open('near.pkl','rb')); C=[n for n,_ in pickle.load(open('cand.pkl','rb'))]; D=pickle.load(open('idx.pkl','rb'))
IDS='''74 131 140 146 148 155 161 212 226 233 242 247 260 261 262 283 285 296 323 324 325 329 339 345 349 350 351 383 403 414 415 416 430 448 464 467 469 473 479 480 481 500 515 529 545 555 571 575 578 579 591 594 613 618 621 624 629 631 633 634 655 671 687 688 691 696 706 708 716 724 747 748 750 752 753 759 760 764 781 796 824 827 835 830 831 832 837 840 841 843 847 852 854 894 933 932 934 935 940 941 942 943 944 945 946 959 965 973 974 976 979 984 1071 1079 1080 1081 1093 1099 1103 1104 1106 1111 1140 1141 1165 1166 1218 1224 1230 1235 1237 1238 1249 1253 1256 1257 1261 1269 1273 1283 1288 1292 1293 1294 1315 1355 1391 1400 1407 1409 1418 1421 1426 1428 1429 1430 1432 1433 1443 1447 1448 1453 1459 1469 1470 1471 1477 1496 1498 1515 1517 1594 1595 1643 1663 1687 1688 1690 1691 1694 1695 1698 1705 1712 1723 1724 1727 1728 1743 1744 1747 1762 1812 1813 1814 1817 1830 1905 1927 1948 1955 1956 1957 1960 1962 1966 1971 1993 1994 2015 2020 2035 2043 2112'''.split()
MN={i:(X.get(jam(k)) or ('',''))[1] for i,k in {13:'SWEET_1',14:'SWEET_2',19:'SWEET_6',20:'SWEET_7',36:'CESAR_1',37:'DRUGS_4',109:'RIOT_4'}.items()}
if __name__=='__main__':
    print(MN); import re
    for k in ('INTRO_1','INTRO_2','SWEET_1','SWEET1B','SWEET_2','SWEET_3','SWEET_4','SWEET_5','SWEET_6','SWEET_7','HOOD_5','HOODS_5','CRASH_1','CRASH_4','DRUGS_1','DRUGS_3','DRUGS_4','RYDER_1','RYDER_2','RYDER_3','SMOKE_1','SMOKE_2','SMOKE_3','MUSIC_1','MUSIC_2','MUSIC_3','MUSIC_5','CESAR_1','LA1FIN1','LA1FIN2','LAFIN_2','GROVE_1','GROVE_2','RIOT_1','RIOT_2','RIOT_4','MANSI_1','MANSI_2','MANSI_3','MANSI_5'):
        v=X.get(jam(k)); print(k,v[1] if v else None,end=' | ')
    print()
    J=np.array([r[2:5] for r in I])
    for q in IDS:
        n=C[int(q)]; e=E[n]; js=[j for _,j in e[1]]; js.sort(key=lambda j:-sc[j]); la=[j for j in js if 0<J[j][0]<3000 and -2800<J[j][1]<-700]
        if not la: print(q,n,'-- not LS'); continue
        ms=sorted(set(m for j in la for m in who[j] if m<=38 or m>=102)); top=[(D['ide'][I[j][0]][0],int(J[j][0]),int(J[j][1]),sc[j]) for j in la[:2]]
        print(q,n,'LSmis',len(ms),ms[:14],'obj',len(la),top,sorted(e[2])[:3])
