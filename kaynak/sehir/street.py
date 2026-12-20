"""exports real map corners (models, places, baked light, textures before and after) for the preview renderer"""
import io,contextlib,sys,os,struct,numpy as np,pickle
import place; from place import C,rd,tc,D,I,rot; from mk import textures,decode,pick,NEW; from PIL import Image
src=open(C.__file__,encoding='utf-8').read().replace("if fl&8: p+=4*nv","g['pre']=np.frombuffer(b,'u1',nv*4,p).reshape(-1,4) if fl&8 else None; p+=4*nv if fl&8 else 0"); 
with contextlib.redirect_stdout(io.StringIO()): exec(compile(src,C.__file__,'exec'),C.__dict__)
OUT=os.path.dirname(os.path.abspath(__file__))+'/out/'
_t={}
def tx(t,n,new):
    """(file, name) of a texture png; follows txd parents"""
    k=(t,n.lower(),new)
    if k in _t: return _t[k]
    q=t; r=None
    while q and r is None:
        p=OUT+q+'.txd'; b=open(p,'rb').read() if new and os.path.exists(p) else (rd(q+'.txd',tc) if q+'.txd' in tc else None)
        if b:
            for x in textures(b):
                if x['name'].lower()==n.lower():
                    im=decode(b,x).convert('RGBA'); ch=new and os.path.exists(p) and pick(x['name'],q); r=f"tx/{q}__{''.join(c if c.isalnum() else '_' for c in n.lower())}{'_N' if ch else ''}.png"; os.path.exists(r) or im.save(r); r=(r,im.getchannel('A').getextrema()[0]<250); break
        q=D['par'].get(q)
    _t[k]=r; return r
def export(name,cx,cy,rad):
    B={}; n=0
    for r in I:
        if r[1] not in(0,13) and r[1]<256: continue
        d=np.hypot(r[2]-cx,r[3]-cy); e=D['ide'].get(r[0])
        if not e or d>rad+150: continue
        m,t,dist,_,sec=e
        if m.lower().startswith('lod') or dist>=300 and d>rad and 'lod' in m.lower() or sec=='tobj' and 'nt' in m.lower()[-3:]: continue
        if m.lower()+'.dff' not in tc or m.lower().startswith(('tag_','parktree_spec')) and 0: continue
        try: fo='outd/'+m.lower()+'.dff'; fr,P=C.dff(open(fo,'rb').read() if os.path.exists(fo) else rd(m.lower()+'.dff',tc))
        except Exception: continue
        mx=max(np.abs(g['V']).max() for f,g in P) if P else 0
        if d>rad+mx: continue
        R=rot(r[5:9]); n+=1
        for f,g in P[:1] if sec!='anim' else P:
            W=g['V']@R.T+np.array(r[2:5]); 
            for i,(col,tn) in enumerate(g['mats']):
                T=g['tri'][g['mat']==i]
                if not len(T) or tn.lower() in('kilotray','frontyard','rollin','temple','seville','vagos','aztecas') and m.lower().startswith('tag_'): continue
                a=tx(t.lower(),tn,0) if tn else None; b=tx(t.lower(),tn,1) if tn else None; k=(a[0] if a else '',b[0] if b else '',bool(a and a[1]) or col[3]<250)
                pre=g.get('pre'); c=(pre[T.ravel()].astype('f4')/255 if pre is not None else np.full((T.size,4),.62,'f4')).copy(); c[:,:3]*=np.array(col[:3])/255; c[:,3]=col[3]/255; 
                B.setdefault(k,[]).append((W[T.ravel()].astype('f4'),g['uv'][T.ravel()].astype('f4'),c))
    z={}; 
    for i,(k,L) in enumerate(B.items()): z[f'v{i}'],z[f'u{i}'],z[f'c{i}']=[np.concatenate([l[j] for l in L]) for j in range(3)]
    z['keys']=np.array([f'{a}|{b}|{int(al)}' for a,b,al in B]); np.savez(f'sc/{name}.npz',**z); return name,n,len(B)
SPOT=dict(grove=(2510,-1680,130),tag=(2430,-1690,90),market=(2465,-1765,110),idle=(2080,-1800,140),gym=(2250,-1715,110),cluck=(2405,-1905,110),furn=(2355,-1440,150),cumps=(2130,-1735,90),ammu=(2420,-1975,130),free=(1110,-925,170),burger=(810,-1620,110),down=(1640,-1720,150),jeff=(2115,-1180,120),east=(2490,-1480,120))
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    ns=sys.argv[1:] or list(SPOT)
    with ProcessPoolExecutor(6) as ex: [print(r) for r in ex.map(export,ns,*zip(*[SPOT[n] for n in ns]))]
