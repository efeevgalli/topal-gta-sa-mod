import measure,head2; from cmp import *
if __name__=='__main__':
    measure.apply(); d,x,C0=measure.load_fit(); p,lm=parts(d); box=(400,300,520,470); r=row([[clay.hpart(d,d['g_body'],clay.flat((196,150,122)))],p[:3]],x[:6],C0,0,box,760); r.save(f'{H}/skin/zoom.png'); print(r.size)
    n=d['V']; 
    for k in d: 
        if k.startswith('g_helper') or k in('g_body','g_lips','g_ears','g_scalp'): print(k,int(d[k].sum()),n[d[k]].min(0).round(2),n[d[k]].max(0).round(2))
