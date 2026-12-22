import re,sys
for n,W,H in(('y169',2560,1440),('y43',1024,768),('y43b',1920,1440),('y219',3440,1440),('eski',2560,1440)):
    z=None; R={}
    for l in open('wsf/m_%s.txt'%n):
        f=l.split()
        if l.startswith('=='): z=int(f[2]); R[z]={'a':[],'p':[],'s':None,'t':0}
        elif f[0]=='atlas': v=list(map(float,f[1:5]+f[6:10])); R[z]['a'].append(v)
        elif f[0]=='sprite': R[z]['s']=list(map(float,f[1:5]))
        elif f[0]=='tile': R[z]['t']+=1
        elif f[0]=='point': R[z]['p'].append((float(f[1]),float(f[2]),float(f[4]),float(f[5])))
        elif f[0]=='CRASH': print(l)
    for z,r in R.items():
        p=r['p']; (wx0,wy0,sx0,sy0),(wx1,wy1,sx1,sy1)=p[1],p[2]; hu=(sy1-sy0)/(wy1-wy0); k=448/H; ax=(sx1-sx0)/(wx1-wx0)
        # icon units to pixels: y*H/448, x by the unit width of the same screen
        out=[]
        A=r['a']
        if A: 
            x0,u0,x1,u1=A[0][0],A[0][4],A[-1][2],A[-1][6]; y0,v0,y1,v1=A[0][1],A[0][5],A[-1][3],A[-1][7]
        elif r['s']: x0,y1,x1,y0=r['s']; u0=v0=0; u1=v1=1
        else: print(n,z,'tiles',r['t']); continue
        f=lambda wx,wy:((x0+((wx+3000)/6000-u0)/(u1-u0)*(x1-x0)),(y0+((3000-wy)/6000-v0)/(v1-v0)*(y1-y0)))
        S=[(f(q[0],q[1]),q[2],q[3]) for q in p]; sc=(S[1][0][0]-S[2][0][0])/(S[1][1]-S[2][1]); er=[(round(a[0]-b*sc,2),round(a[1]-c*H/448,2)) for a,b,c in S]
        print(n,'zoom',z,'atlas',len(A),'tiles',r['t'],'px per unit %.4f'%sc,'aspect of map %.4f'%((x1-x0)/(u1-u0)/((y1-y0)/(v1-v0))),'icon error px',er)
