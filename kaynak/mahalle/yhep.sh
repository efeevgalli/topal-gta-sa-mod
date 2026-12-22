# build + render + sheets of the places (all, or the numbers given)
for k in 0 1 2 3 4; do python yerb.py $k 5 > yr/l$k.txt 2>&1 & done; wait; grep -h -A3 Traceback yr/l?.txt | head
python -c "
import json; L=sum((json.load(open(f'yr/k{k}.json')) for k in range(5)),[]); L.sort(key=lambda a:a['i']); json.dump(L,open('yerler.json','w'))"
for k in 0 1 2 3; do "/c/Program Files/Blender Foundation/Blender 5.3/blender.exe" -b --python gor50.py -- yerler.json 480x320 $(for i in $(seq $k 4 49); do printf "y%02d " $i; done) > yr/b$k.txt 2>&1 & done; wait; python yl.py
