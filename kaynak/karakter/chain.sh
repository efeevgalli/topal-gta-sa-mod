B="/c/Program Files/Blender Foundation/Blender 5.3/blender.exe"
python -W ignore prep.py | grep -E "ear|knuck|Error" && { "$B" -b --factory-startup --python ao.py 2>&1 | grep -E "^AO|Error" & "$B" -b --factory-startup --python decim.py 2>&1 | grep -E "DEC|Error" & wait; } && python -W ignore export.py | grep -E "hand tri|total|Error"
