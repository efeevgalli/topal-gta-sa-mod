from puan_dene import *
for i in(290,291,292): wr(S(i),struct.pack('<i',0))
time.sleep(1.5); due=sum(t[2] for t in TAB if t[3] and i4(0xA49960+t[3])>=t[4]); print('counters say',due,'points now',pts(),'bits %X'%sbits(), 'passed missions',sum(1 for t in TAB if t[3] and i4(0xA49960+t[3])>=t[4])); g('shot tel0',8); time.sleep(3); print('later',pts())
