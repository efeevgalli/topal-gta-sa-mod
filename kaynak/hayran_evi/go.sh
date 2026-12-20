B="/c/Program Files/Blender Foundation/Blender 5.3/blender.exe"
python mesh.py && "$B" -b --python bake.py 2>&1 | grep -E "BAKE|rror:" ; python shade.py && "$B" -b --python look.py -- ${1:-cams.json} ${2:-1000x600} x 180 2>&1 | grep -E "rror:|line"; python - <<'P'
from PIL import Image
o=Image.new('RGB',(2000,1800))
for i,n in enumerate('abcdef'): o.paste(Image.open(f'rn/{n}.png').convert('RGB').resize((1000,600)),(i%2*1000,i//2*600))
o.save('rn/all.png')
P
