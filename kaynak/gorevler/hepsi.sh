# every check at once: 12 mission runs, phone, room, the real exe in both ways of loading, pictures
b(){ t=$1; mkdir -p b_$t; rm -f $t.exe; cmd //c ".\\b.bat cl /nologo /W3 /O2 /MT /D_CRT_SECURE_NO_WARNINGS /DSELFTEST $t.c /Fob_$t\\ /Fe$t.exe" 2>&1 | grep -a " error" | grep -av "^C:" | head -12; }
(b teltest; timeout 80 ./teltest.exe > teltest.txt 2>&1; echo "phone: $(tail -1 teltest.txt)") &
(b odatest; timeout 80 ./odatest.exe > odatest.txt 2>&1; echo "room: $(tail -1 odatest.txt)") &
(bash h.sh 80 > r3.txt 2>&1; HOOKED=1 ./host.exe "D:/SteamLibrary/steamapps/common/Grand Theft Auto San Andreas/gta_sa.exe" > r4.txt 2>&1; echo "exe: $(grep -a '^wrong' r3.txt) / hooked: $(grep -a '^wrong' r4.txt)") &
(H=20 bash t.sh ${1:-1} > r5.txt 2>&1; echo "missions:"; cat r5.txt; grep -h "new steps" tout??.txt | awk '{w+=$4;l+=$6;d+=$9} END{print "all steps: won",w,"lost",l,"let go",d}') &
(python mkoniz.py; b onizle; for h in 0 17 34 50 67 84; do SNAP=1 PL=0 M0=$h M1=$((h+17>100?100:h+17)) timeout 60 ./onizle.exe 1 > onz/log$h.txt 2>&1 & done; wait; python onz.py; echo pictures $(cat onz/log*.txt | grep -c "^shot")) & wait
