"""rooms for the window pictures = the new rooms + a made-up bedroom with a new bed"""
s=open('icev.py',encoding='utf8').read(); i=s.index("o={}; K=[]; tot={}"); s=s[:i]+'''
CUR='esya'; G=1017.36
bx(2494.55,2496.70,-1703.75,-1701.85,G+.08,G+.30,tex=CV); cushion(2494.6,2496.62,-1703.70,-1701.90,G+.30,G+.56,c='white'); cushion(2494.5,2495.95,-1703.78,-1701.82,G+.36,G+.62,c='violet',r=.06); cushion(2494.52,2495.0,-1703.79,-1701.81,G+.40,G+.645,c='gold',r=.05); bx(2496.60,2496.72,-1704.7,-1700.9,G,G+1.25,tex='cje_ahsap',tile=2.6)
for y in(-1703.3,-1702.3): cushion(2496.05,2496.55,y-.38,y+.38,G+.56,G+.80,c='white',r=.09); cushion(2495.9,2496.15,y-.22,y+.22,G+.60,G+.90,c='vdark',r=.07)
for y in(-1704.35,-1701.25): bx(2496.2,2496.62,y-.24,y+.24,G+.12,G+.48,tex=CV); lathe((2496.4,y,G+.48),[(.09,0),(.09,.02),(.02,.05),(.02,.26)],'gold',12); lathe((2496.4,y,G+.72),[(.15,0),(.10,.22)],'cream',14,kind=1)
bx(2491.5,2494.3,-1704.6,-1701.0,G,G+.02,tex='cji_kilim',tile=3.6); pic('W',2496.73,-1703.6,-1702.0,1018.85,1019.65,512,384,512,128,'dark',1); pic('W',2496.73,-1705.25,-1704.75,1018.6,1019.35,256,0,256,384); pic('W',2496.73,-1700.7,-1700.2,1018.6,1019.35,768,0,256,384)
with part('esya',(2495.9,-1705.35,G)): plant(1.2,18,.45)
G3={k:v for k,v in G3.items() if k[1]!='cje_x'}
'''+s[i:].replace("'icev.npz'","'camoda.npz'"); exec(compile(s,'camsus','exec'))
