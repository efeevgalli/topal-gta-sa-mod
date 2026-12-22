# -*- coding: utf-8 -*-
"""every model number of the steps and extras with its name in the game's own lists"""
import glob,re,sys,collections,os
G='D:/SteamLibrary/steamapps/common/Grand Theft Auto San Andreas/'
P={};V={};O={}
for l in open(G+'data/peds.ide',errors='replace'):
    a=[x.strip() for x in l.split(',')]
    if len(a)>5 and a[0].isdigit(): P[int(a[0])]=(a[1],a[3])
for l in open(G+'data/vehicles.ide',errors='replace'):
    a=[x.strip() for x in l.split(',')]
    if len(a)>8 and a[0].isdigit(): V[int(a[0])]=(a[1],a[3])
for f in glob.glob(G+'data/**/*.ide',recursive=True):
    for l in open(f,errors='replace'):
        a=[x.strip() for x in l.split(',')]
        if len(a)>3 and a[0].isdigit(): O.setdefault(int(a[0]),a[1])
import degisim as D,ekler,icerik as I
use=collections.defaultdict(set)
def ped(m,i): use['ped',m].add(i)
def car(m,i): use['car',m].add(i)
def obj(m,i): use['obj',m].add(i)
R=dict(KONUS='p..',DINLE='pp.',FOTO='pp.',SINYAL='..o',SIZ='p..',TASI='o..',KUR='.o.',SAVUN='p..',KORU='pp.',YAYA='p..',SORGU='p..',GOLGE='p..',YAKIT='o..',YANYANA='cp.',KONVOY='cp.',PAKET='o..',DEVRIYE='cp.',BIRAK='o..',CHASE='cp.',ESCAPE='cp.',HUNT='cp.',TAIL='cp.',THUGS='p..',BOSS='p..',COL='o..',RIVAL='cp.',RAMP='o..',CONE='o..')
def add(i,t,a,b,c,z=0,h=0):
    for k,v in zip(R.get(t,'...'),(a,b,c)):
        if v and k!='.': {'p':ped,'c':car,'o':obj}[k](v,i)
    if t=='KONVOY': car(int(z),i); ped(int(h),i)
for i,d in D.DEG.items():
    for a in d['adim']:
        for e in a['adim']: add(i,e['typ'],e['a'],e['b'],e['c'],e['z'],e['h'])
for i,m in I.MIS.items():
    for b in m['beats']:
        if b['k']=='task': t=b['typ']; add(i,t[0],*t[1:4])
for n,b in D.BOS.items(): (car if b[4]==D.ARAC else ped)(b[1],n); (ped(b[2],n) if b[4]==D.ARAC else 0); (ped(b[5],n) if b[5] else 0)
for (k,m),w in sorted(use.items()):
    n={'ped':P,'car':V,'obj':O}[k].get(m); print(k,m,n,sorted(map(str,w))[:12],'' if n else '  <<<<<< MISSING')
