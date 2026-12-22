import os; H=os.path.dirname(os.path.abspath(__file__)); src=open(H+'/dec.py').read(); i=src.index('def one('); j=src.index('WANT=dict'); import bpy,numpy as np; exec(src[i:j]); z=np.load(H+'/kman.npz'); o={}
W=dict(head=1300,shirt=1700,legs=1100,arms=800,hair=600); W5=dict(head=1500,hair=900)
for n in sorted({k[:-2] for k in z.files if k.endswith('_V')}):
    k,s=n.split('_'); w=450 if k[0]=='r' else (W5.get(s,W[s]) if k=='5' else W[s])
    if n=='2_legs': w=1500
    q=one(z[n+'_V'],z[n+'_U'],z[n+'_F'],.0003,w); o[n+'_P'],o[n+'_T'],o[n+'_N']=q; print('DEC',n,len(z[n+'_F']),len(q[0]))
np.savez(H+'/kman_lo.npz',**o)
