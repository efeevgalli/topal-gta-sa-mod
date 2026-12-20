# go.sh scene... : geometry, then two Blender renders side by side, then ink
BL="/c/Program Files/Blender Foundation/Blender 5.3/blender.exe"
python -W ignore scenes.py "$@" 2>&1 | grep -E "grip|Error|missing"
a=(); b=(); i=0; for n in "$@"; do if [ $((i++%2)) = 0 ]; then a+=($n); else b+=($n); fi; done
"$BL" -b --factory-startup --python rend.py -- "${a[@]}" 2>&1 | grep -E "Error|error|line [0-9]" | head -5 &
[ ${#b[@]} -gt 0 ] && { "$BL" -b --factory-startup --python rend.py -- "${b[@]}" 2>&1 | grep -E "Error|error|line [0-9]" | head -5 & }
wait
