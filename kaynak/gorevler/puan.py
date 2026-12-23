# -*- coding: utf-8 -*-
"""Points for a finished story mission. Paid once: every mission raises a story counter of the game by one when it is passed (see gecti.py)."""
BOL=['Los Santos','Kırsal','San Fierro','Çöl','Las Venturas',"Los Santos'a dönüş"]                 # parts of the story, for the board and the phone
PAY=[15,20,25,25,30,40]                                                                               # the usual reward of each part
def bol(i): return 0 if i<39 else 1 if i<49 else 2 if i<75 else 3 if i<84 else 4 if i<102 else 5
FARK={}                                                                                               # what a mission gives more or less than usual
for i in(11,12,14,15,16,22): FARK[i]=-5                                                               # the first ones, short drives
for i in(47,49,58,59,67,84,95): FARK[i]=-5
for i in(20,24,25,26,29,30,34): FARK[i]=5                                                             # Los Sepulcros, Home Invasion, Catalyst, Robbing Uncle Sam, Wrong Side, Just Business, House Party
for i in(42,46,53,56,62,64,73,74,77,79,80,83,88,90,91,98,100,105): FARK[i]=5
for i in(37,38,57,63,81,92,102,103,107,109): FARK[i]=10                                               # Reuniting the Families, The Green Sabre, Da Nang Thang, Yay Ka-Boom-Boom, Black Project, Saint Mark's Bistro ...
FARK[101]=20; FARK[112]=40                                                                            # Breaking the Bank at Caligula's, End Of The Line
YOK={36,110,111}                                                                                      # no end of their own
def odul(i): return 0 if i in YOK else PAY[bol(i)]+FARK.get(i,0)
# the counter of each strand and the order in which its missions come; flags count as a strand of one
KOL={1792:[11,12],1808:[13,14,15,16,17,18,19,20,21],1812:[24,25,26],1816:[27,28,29,30],1820:[31,32,33,34],1824:[22,23],1832:[37,38],1972:[39],1964:[46,47],9200:[35],
 2856:[41],2860:[42],2864:[43],2868:[44],2164:[49,50],2184:[51,52],2172:[53,54,55,56,57],2180:[58,59,65,66,60,61,64,62,63],2176:[67,68,69,70],344:[71],2168:[72,73,74],
 2372:[75,76,77,78,83,79,80,81,82],2388:[84,85,86,88,89,90,87,91,92],2392:[93,94],2396:[95],2400:[96,97,98,99,100,101],2504:[102,103,104,105],2508:[106,107],2516:[108,109,110,111,112]}
YER={i:(v,n+1) for v,L in KOL.items() for n,i in enumerate(L)}
YER[48]=(1968,5)                                                                                       # Wu Zi Mu: that script raises its counter on the way as well, so a fixed value counts
ESIK={48:5}
if __name__=='__main__':
    import icerik as I
    T=[i for i in sorted(I.MIS)]; assert all(i in YER or i in YOK for i in T),[i for i in T if i not in YER]
    # things that are bought once: (name, price, the mission that opens it)
    ST=[('Can 1',60,0),('Can 2',90,0),('Can 3',120,0),('Ağır zırh',100,0),('Nefes',80,0),('Şarjör',70,0),('Ateş',70,0),('Ustalık',90,0),('Renk 120',120,0),('Renk 60',60,0),('Renk 80',80,0)]
    KI=[('Grove kapüşonlusu',150,37),('Adana forması',180,46),('Sultan pilotu',230,49),('Gece takımı',270,84),('Maskeli Efsane',350,102)]
    tot=sum(map(odul,T)); one=sum(p for _,p,_ in ST+KI); print('missions that pay',sum(odul(i)>0 for i in T),'all together',tot,'| everything that is bought once',one,'| left for ammo, minigun, jetpack, taxi',tot+20-one)
    c=20
    for b,n in enumerate(BOL):
        L=[i for i in T if bol(i)==b]; s=sum(map(odul,L)); c+=s; print('%-20s %3d missions %4d points, so far %4d'%(n,len(L),s,c))
    c=20; spent=0
    for i in T:
        c+=odul(i)
        for n,p,m in KI:
            if m==i: spent+=p; print('after',I.MIS[i]['title'],': earned',c,', new outfit',n,p,', left when only outfits were bought',c-spent)
