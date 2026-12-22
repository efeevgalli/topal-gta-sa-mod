# mgor.sh tag time parts... : four views of Grove Street with these parts, day (D) or night (N)
B="/c/Program Files/Blender Foundation/Blender 5.3/blender.exe"; tag=$1; w=$2; shift 2; F=""; for p in $*; do F="$F m_$p$w.npz"; done
python - $tag <<'P'
import json,sys; json.dump([[sys.argv[1]+n,*r] for n,*r in json.load(open('mg.json'))],open(f'mg_{sys.argv[1]}.json','w'))
P
[ $w = N ] && export GAIN=.42 AMB=.02 TON="(.80,.86,1.15)" SKY="(.02,.025,.07,1)"
"$B" -b --python gorm.py -- mg_$tag.json 960x600 grove.npz $F 2>&1 | grep -E "rror:|File \"C" | grep -v mpfb
