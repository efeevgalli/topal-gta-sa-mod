import sys,importlib,traceback; from concurrent.futures import ProcessPoolExecutor
def job(a):
    mod,n=a
    try:
        from pk import Ped; m=importlib.import_module(mod); p=Ped(n); m.J[n](p); p.save(); return n,[x for x in getattr(p,'prints',[]) if x[1]==0] or 'ok'
    except Exception: return n,traceback.format_exc()[-700:]
if __name__=='__main__':
    mod=sys.argv[1]; J=importlib.import_module(mod).J; L=sys.argv[2:] or list(J)
    with ProcessPoolExecutor(6) as ex: R=list(ex.map(job,[(mod,n) for n in L]))
    [print(*r) for r in R if r[1]!='ok']; print(len(R),'drawn')
    import psheet as sheet
    for k in range(0,len(L),12): sheet.go(L[k:k+12],'new',f's_{mod}{k//12}.png',4)
