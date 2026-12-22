B="/c/Program Files/Blender Foundation/Blender 5.3/blender.exe"
(timeout 110 "$B" -b --python isikic.py -- gun icev.npz icev_gun.npz 2>&1 | grep -E "BAKE|Error|Trace|line") & (timeout 110 "$B" -b --python isikic.py -- gece icev.npz icev_gece.npz 2>&1 | grep -E "Error|Trace") & wait
python renk.py icev && AMB=.16 GAIN=1.0 CULL=1 timeout 100 "$B" -b --python gor.py -- c_ic.json 900x560 ic_yan.npz icev_gun_g.npz 2>&1 | grep -E "Error|Trace"; python tek.py c_ic.json rn/ic_yeni.png 2
