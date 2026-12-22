# -*- coding: utf-8 -*-
"""SAHIN 01: Topal's jet pack. X right, Y forward (the back of the wearer is at Y = -.19), Z up. The two nozzles are parts of their own: the game swings them."""
from tasarim import *; import json
J=H+'/../jet/'; NZ=(.262,-.318,-.182)                       # where the right nozzle turns
def MIRX(k):
    for o in PARTS[k:]:
        bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.scale(bm,verts=bm.verts,vec=(-1,1,1)); bmesh.ops.reverse_faces(bm,faces=bm.faces); me=bpy.data.meshes.new('m'); bm.to_mesh(me); bm.free(); _p=o['g']; q=bpy.data.objects.new('p',me); bpy.context.scene.collection.objects.link(q); q['m']={'g_yesil':'g_kirmizi'}.get(o['m'],o['m']); q['g']='sol_nozul' if _p=='sag_nozul' else _p; PARTS.append(q)
def RIB(pts,wd,hw,t,mat,closed=False,b=.0010):
    """ribbon: line pts, wd the direction of its width, t thickness to the outside"""
    C=[Vector(p) for p in pts]; wd=Vector(wd).normalized(); n=len(C); bm=bmesh.new(); R=[]
    for i,c in enumerate(C):
        d=(C[(i+1)%n if closed else min(i+1,n-1)]-C[(i-1)%n if closed else max(i-1,0)]).normalized(); o=wd.cross(d).normalized(); R.append([bm.verts.new(c+wd*a+o*u) for a,u in((-hw,0),(hw,0),(hw,t),(-hw,t))])
    for i in range(n if closed else n-1):
        for k in range(4): bm.faces.new([R[i][k],R[i][(k+1)%4],R[(i+1)%n][(k+1)%4],R[(i+1)%n][k]])
    if not closed: bm.faces.new(R[0]); bm.faces.new(R[-1])
    return lib_add(bm,mat)
def sym(L): return L+[(-x,z) for x,z in L[::-1]]
W_=(232,232,240)
@w('jetpack',[('r','dog',.066,0,.254),('t','TOPAL','b',.034,0,.016,BE),('l',[(-.085,-.016),(.085,-.016)],.0022,CY),('t','ŞAHİN','i',.026,0,-.040,AL),('p',[(-.088,-.157),(-.066,-.157),(-.066,-.113),(-.088,-.113)],(30,70,170)),('t','TR','a',.0095,-.077,-.147,W_),('t','01 TOPAL 01','a',.0175,.0115,-.135,(18,18,24)),
 ('t','01','b',.028,.262,.150,(24,16,44)),('t','01','b',.028,-.262,.150,(24,16,44)),('l',[(.335,.085),(.452,-.020)],.007,AL),('l',[(-.335,.085),(-.452,-.020)],.007,AL),('l',[(.335,.058),(.440,-.036)],.003,CY),('l',[(-.335,.058),(-.440,-.036)],.003,CY),
 ('t','DİKKAT SICAK','a',.0085,0,-.232,(255,210,70))])
def jetpack():
    # padding against the back
    P(sym([(.082,.275),(.112,.235),(.112,.02),(.098,-.12),(.080,-.245)]),(-.214,-.182),'kaucuk',.010)
    for z in(.20,.13,.06,-.01,-.08,-.15,-.21): B(-.094+max(0,-z)*.10,.094-max(0,-z)*.10,-.186,-.176,z-.024,z+.024,'siyah',.004)
    # body: violet shell, black spine plate, gold edge
    P(sym([(.070,.318),(.120,.268),(.132,.120),(.112,-.080),(.092,-.215),(.060,-.268)]),(-.352,-.208),'mor',.022,edges='all')
    P(sym([(.060,.300),(.102,.258),(.112,.120),(.094,-.076),(.076,-.200),(.050,-.246)]),(-.366,-.340),'siyah',.007); P(sym([(.064,.306),(.108,.262),(.118,.120),(.099,-.078),(.080,-.205),(.053,-.252)]),(-.356,-.340),'altin',.003)
    P(sym([(.046,.292),(.084,.250),(.088,.215),(-.0,.215)])[:3]+[(-.088,.215),(-.084,.250),(-.046,.292)],(-.3725,-.360),'mor',.003)
    # the heart: a ring that glows
    c=(0,-.360,.122); L([(0,.074),(.016,.074),(.022,.068),(.022,.056),(.010,.052)],c,(0,-1,0),'altin',32,cap=False); L([(.0,.053),(.0105,.053),(.0106,0)],c,(0,-1,0),'g_cyan',28,cap=False); L([(.008,.022),(.018,.020),(.021,.012),(.021,0)],c,(0,-1,0),'altin',16,cap=False)
    for k in range(3): a=pi/2+2*pi*k/3; v=Vector((cos(a),0,sin(a))); T(Vector(c)+v*.018+Vector((0,-.0125,0)),Vector(c)+v*.056+Vector((0,-.0125,0)),.0050,'siyah',8)
    for k in range(12): a=2*pi*(k+.5)/12; T((c[0]+.065*cos(a),c[1]-.020,c[2]+.065*sin(a)),(c[0]+.065*cos(a),c[1]-.0245,c[2]+.065*sin(a)),.0035,'koyu',6,ch=.0005)
    # number plate and warning strip
    B(-.092,.092,-.3745,-.362,-.160,-.110,'beyaz',.0025); [T((x,-.374,-.116),(x,-.3765,-.116),.0026,'celik',6,ch=.0004) for x in(-.060,.084)]; B(-.050,.050,-.3715,-.362,-.242,-.222,'siyah',.002)
    [B(-.056,.056,-.3705,-.362,-.186-i*.011,-.180-i*.011,'delik',.0008) for i in range(3)]
    # carrying handle and a small mast
    W([(-.050,.306),(-.046,.334),(.046,.334),(.050,.306)],.011,.011,'altin',b=.003,y=-.270); T((.078,-.300,.280),(.078,-.300,.372),.0026,'koyu',6); BALL((.078,-.300,.375),.0062,'g_kirmizi',1)
    # ---- right side, then its mirror image
    k=len(PARTS); ex,ey,ez=NZ; o=(ex,ey,0)
    L([(-.150,.046),(-.140,.060),(-.110,.069),(-.02,.079),(.085,.0835),(.195,.0815),(.232,.0755)],o,(0,0,1),'mor',26,cap=False); L([(.100,.0850),(.1005,.0862),(.198,.0846),(.1985,.0820)],o,(0,0,1),'beyaz',26,cap=False)
    L([(.222,.0785),(.228,.0835),(.246,.0850),(.258,.0800),(.258,.0700),(.246,.0665),(.190,.0660)],o,(0,0,1),'altin',26,cap=False); L([(.196,.067),(.1965,0)],o,(0,0,1),'delik',20,cap=False); L([(.197,.022),(.228,.021),(.250,.014),(.262,0)],o,(0,0,1),'altin',14,cap=False)
    for j in range(9):                                       # the fan
        a=2*pi*j/9; r=Vector((cos(a),sin(a),0)); s=Vector((-sin(a),cos(a),0)); bm=bmesh.new(); q=[Vector(o)+r*.018+s*-.006+Vector((0,0,.222)),Vector(o)+r*.064+s*-.017+Vector((0,0,.214)),Vector(o)+r*.064+s*.017+Vector((0,0,.238)),Vector(o)+r*.018+s*.008+Vector((0,0,.232))]; V=[bm.verts.new(x) for x in q]+[bm.verts.new(x-Vector((0,0,.003))) for x in q]; bm.faces.new(V[:4]); bm.faces.new(V[4:][::-1]); [bm.faces.new([V[i],V[(i+1)%4],V[4+(i+1)%4],V[4+i]]) for i in range(4)]; lib_add(bm,'celik')
    for z in(.064,-.044): L([(z-.007,.0800 if z>0 else .0745),(z-.006,.0868 if z>0 else .0800),(z+.006,.0874 if z>0 else .0808),(z+.007,.0800)],o,(0,0,1),'altin' if z>0 else 'g_cyan',26,cap=False)
    for j in range(5): a=-pi/2+(j-2)*.42; r=Vector((cos(a),sin(a),0)); q=Vector(o)+r*.0725; T(q+Vector((0,0,-.096)),q+Vector((0,0,-.062)),.0052,'koyu',8)
    for i in range(3): L([(-.152+i*.013,.044+i*.005),(-.150+i*.013,.056+i*.006),(-.144+i*.013,.057+i*.006),(-.142+i*.013,.048+i*.005)],o,(0,0,1),'bakir',22,cap=False)
    L([(-.150,.048),(-.149,.0)],o,(0,0,1),'delik',18,cap=False)
    # arms that carry the engine, fuel hoses
    P([(.105,.190),(.190,.165),(.196,.110),(.118,.105)],(-.330,-.290),'koyu',.006); P([(.105,-.015),(.194,-.030),(.200,-.075),(.096,-.090)],(-.330,-.290),'koyu',.006); [T((x,-.334,z),(x,-.286,z),.011,'altin',10) for x,z in((.150,.144),(.146,-.050))]
    S3([(.100,-.325,.060),(.130,-.352,.050),(.165,-.352,.022),(.190,-.338,.000)],.0085,'kirmizi',8); S3([(.100,-.325,.082),(.135,-.362,.078),(.172,-.360,.052),(.193,-.342,.030)],.0065,'altin',8)
    # wing with a light at the tip
    P([(.330,.118),(.352,.112),(.478,-.004),(.500,-.052),(.488,-.086),(.440,-.060),(.336,-.030)],(-.329,-.309),'mor',.0045); P([(.350,.122),(.482,.002),(.505,-.052),(.497,-.054),(.474,-.004),(.346,.112)],(-.332,-.306),'altin',.002); PX([(-.352,-.070),(-.352,-.030),(-.330,.030),(-.300,.030),(-.296,-.070)],.492,.503,'siyah',.0025); B(.502,.508,-.345,-.302,-.058,-.044,'g_yesil',.0015); P([(.345,-.034),(.436,-.062),(.442,-.074),(.345,-.050)],(-.326,-.312),'koyu',.002)
    # nozzle: a ball joint and a bell of petals
    lib_part('sag_nozul'); BALL(NZ,.0455,'celik',2); L([(.026,.040),(.040,.044),(.075,.049),(.118,.060),(.140,.062)],NZ,(0,0,-1),'bakir',20,cap=False); L([(.140,.0625),(.1405,.0555),(.060,.036),(.058,0)],NZ,(0,0,-1),'g_cyan',20,cap=False); L([(.036,.046),(.037,.0505),(.047,.0520),(.048,.048)],NZ,(0,0,-1),'altin',20,cap=False); L([(.130,.0600),(.131,.0660),(.141,.0668),(.1425,.0610),(.1415,.0560)],NZ,(0,0,-1),'koyu',20,cap=False)
    for j in range(10): a=2*pi*(j+.5)/10; r=Vector((cos(a),sin(a),0)); T(Vector(NZ)+r*.0525+Vector((0,0,-.056)),Vector(NZ)+r*.0635+Vector((0,0,-.131)),.0055,'koyu',6)
    lib_part('ana')
    # harness over the shoulder and down the chest
    K=json.load(open(J+'askı.json' if 0 else J+'aski.json')); RIB([(.098,y,z) for y,z in K['omuz']],(1,0,0),.021,-.0085,'siyah'); q=K['omuz']; i=min(range(len(q)),key=lambda i:abs(q[i][1]-.055)+(0 if q[i][0]>0 else 9)); y,z=q[i]; B(.072,.124,y-.004,y+.013,z-.017,z+.017,'altin',.004); i=max(range(len(q)),key=lambda i:q[i][1]); a=max(2,i-3); RIB([(.098,y_,z_+.006) for y_,z_ in q[a:i+4]],(1,0,0),.026,-.010,'mor')
    MIRX(k)
    q=K['bel']; RIB([(x,y,K['z']) for x,y in q],(0,0,1),.019,.0085,'siyah',closed=True); x,y=max((p for p in q if abs(p[0])<.03),key=lambda p:p[1]); B(-.036,.036,y-.002,y+.016,K['z']-.028,K['z']+.028,'altin',.005); B(-.022,.022,y+.012,y+.019,K['z']-.015,K['z']+.015,'mor',.003)
    # left hand: control arm with the stick, and a small screen
    P_=[(-.112,-.262,-.165),(-.175,-.240,-.172),(-.232,-.165,-.180),(-.246,-.050,-.186),(-.243,.080,-.192),(-.222,.220,-.198),(-.186,.350,-.204),(-.138,.470,-.208)]; S3(P_,[.020,.020,.019,.017,.016,.0155,.015,.014],'koyu',10); BALL(P_[2],.027,'altin',2); T((-.246,-.052,-.186),(-.243,.072,-.192),.0235,'mor',14,ch=.004); T((-.2445,.000,-.189),(-.2438,.020,-.1895),.0250,'g_cyan',14)
    T((-.134,.482,-.222),(-.134,.482,-.192),.026,'siyah',16,ch=.004); T((-.134,.482,-.196),(-.134,.482,-.020),.0150,'kaucuk',12); [T((-.134,.482,z),(-.134,.482,z+.007),.0172,'siyah',12) for z in(-.160,-.128,-.096,-.064)]; T((-.134,.482,-.026),(-.134,.482,-.004),.0205,'mor',14,ch=.005); T((-.134,.482,-.005),(-.134,.482,.004),.0095,'g_kirmizi',10)
    k=len(PARTS); B(-.034,.034,-.024,.024,-.004,.004,'siyah',.003); B(-.029,.029,-.019,.019,.0035,.0052,'g_cyan',.0004); [B(x-.004,x+.004,-.015,-.015+h,.0050,.0062,m,.0003) for x,h,m in((-.019,.022,'g_altin'),(-.006,.028,'g_altin'),(.007,.016,'g_kirmizi'),(.020,.025,'g_altin'))]; XF(k,Matrix.Translation((-.196,.300,-.172))@Matrix.Rotation(.75,4,'X')@Matrix.Rotation(-.25,4,'Y')); T((-.204,.290,-.202),(-.198,.298,-.176),.007,'koyu',8)
