from common import *; from PIL import Image,ImageDraw; from concurrent.futures import ProcessPoolExecutor
C=['gangs/leanidle','ghands/gsign1','ghands/gsign2','ghands/gsign3','ghands/gsign4','ghands/gsign5','rapping/rap_a_loop','rapping/rap_b_loop','rapping/rap_c_loop','smoking/m_smk_drag','smoking/m_smklean_loop','cop_ambient/coplook_loop','cop_ambient/coplook_think','car/sit_relaxed','ped/car_sit','ped/car_sitp','lowrider/rap_a_loop','int_office/off_sit_type_loop','int_office/off_sit_watch','int_house/lou_loop','attractors/stepsit_loop','misc/seat_lr','scratching/scmid_l','on_lookers/point_loop','on_lookers/shout_01','ped/idle_chat','ped/fucku','ped/endchat_03','riot/riot_angry','riot/riot_challenge','shop/rob_loop','shop/shp_gun_aim','buddy/buddy_fire','colt45/colt45_fire_2hands','rifle/rifle_fire','uzi/uzi_crouchfire','ped/idle_rocket','python/python_crouchfire','bmx/bmx_pedal','bmx/bmx_bunnyhop','bikes/bikes_ride','biked/biked_ride','drivebys/gang_drivebytop_lhs','drivebys/gang_drivebylhs','playidles/shldr','misc/plyr_shkhead','gangs/prtial_gngtlkh','police/coptraf_stop']
if __name__=='__main__':
    P=allanim(); v.GG=v.load(); J=[]; U=[]
    for n in C:
        if n not in P: print('missing',n); continue
        a=P[n]; T=max(x[1][-1] for x in a.values()); M=A.world(a,T*.45); c=M[A.ids.index(1)][3,:3][[1,0,2]]+[0,0,.05]; U.append(n); q=[(p['V'][:,[1,0,2]],p['N'][:,[1,0,2]],p['uv'],p['tri'],p['tex']) for p in topal(M)]; J.append((q,40,(200,260),c,118))
    with ProcessPoolExecutor(8) as ex: I=list(ex.map(v.R,J))
    o=Image.new('RGB',(2000,-(-len(I)//10)*260)); d=ImageDraw.Draw(o)
    for k,i in enumerate(I): o.paste(i,(k%10*200,k//10*260)); d.text((k%10*200+3,k//10*260+2),U[k],fill='white')
    o.save(H+'/poses.png')
