"""true pictures of the rooms, seen through each window from outside: blender -b --python camoda.py -- <name>"""
import sys; NAME=sys.argv[-1]; sys.argv=['x','--','gece','camoda.npz','x.npz']
s=open('isikic.py').read(); s=s[:s.index('out={}\ndef bake')].replace("s=t.nodes.new('ShaderNodeBsdfDiffuse'); t.links.new(im.outputs[0],s.inputs[0])","s=t.nodes.new('ShaderNodeBsdfPrincipled'); t.links.new(im.outputs[0],s.inputs['Base Color']); s.inputs['Roughness'].default_value=.42; s.inputs['Specular IOR Level'].default_value=.35"); s=s.replace("O=np.array","__file__=H+'/x'; O=np.array") if 0 else s
__file__=__import__('os').getcwd()+'/x.py'; exec(s)
from mathutils import Vector
ob('lit',[(z[f'P{i}'],z[f'U{i}'],mat(k[1],0)) for i,k in enumerate(K) if k[0]!='x' and k[2] in '04'])
# name: eye, window centre, width, height of the window (metres), picture size
V=dict(salon=((2492.6,-1689.4,1015.75),(2492.75,-1693.95,1015.25),3.05,2.55,(614,512)),salon2=((2486.2,-1697.6,1015.75),(2490.55,-1697.7,1015.3),4.3,2.32,(948,512)),oda=((2484.6,-1702.8,1019.45),(2490.5,-1702.8,1018.95),5.9,1.95,(1208,400)),mutfak=((2487.6,-1708.6,1015.8),(2492.0,-1708.9,1015.3),4.9,2.66,(832,452)),koridor=((2496.0,-1689.0,1015.6),(2495.95,-1692.0,1015.1),2.2,2.45,(460,512)))
e,c,w,h,(pw,ph)=V[NAME]; e=np.array(e)-O; c=np.array(c)-O; d=c-e; ax=int(np.argmax(abs(d[:2]))); f=np.zeros(3); f[ax]=np.sign(d[ax]); D=abs(d[ax])
cam=bpy.data.objects.new('c',bpy.data.cameras.new('c')); S.collection.objects.link(cam); S.camera=cam; q=cam.data; q.sensor_fit='HORIZONTAL'; q.sensor_width=36; q.lens=36*D/w; r=np.cross(f,(0,0,1)); q.shift_x=float((d@r)/w); q.shift_y=float(d[2]/w); q.clip_start=D+.02; q.clip_end=60; cam.location=e; cam.rotation_euler=Vector(f).to_track_quat('-Z','Y').to_euler()
S.render.resolution_x,S.render.resolution_y=pw,ph; S.render.film_transparent=False; S.cycles.samples=56; S.cycles.use_denoising=True; S.view_settings.view_transform='AgX'; S.view_settings.exposure=1.05; S.render.filepath=f'{H}/rn/cam_{NAME}.png'; bpy.ops.render.render(write_still=True)
