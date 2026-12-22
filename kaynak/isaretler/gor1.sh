G="D:/SteamLibrary/steamapps/common/Grand Theft Auto San Andreas/gta_sa.exe"
go(){ ./sahne.exe "$G" $1.txt $2 $3 $4 $1_$4.raw ${5:-60000}; python -c "
from PIL import Image; Image.frombytes('RGB',($3,$4),open('$1_$4.raw','rb').read()).save('$1_$4.png')"; }


for s in s1 s2 s3 s4 s5; do go $s b1.raw 1920 1080 & done; for s in s1 s2 s4; do go $s b43.raw 1024 768 63000 & done; go m1 bm.raw 1024 768 & wait
