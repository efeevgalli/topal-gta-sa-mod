# end the test copy whatever its state (only the process started by me), start again with save $1
cd CALISMA/oyun; export PYTHONUTF8=1 MSYS2_ARG_CONV_EXCL='*'; P=$(cat /d/GTASA_Yedek/Topal_deneme_oyun/pid.txt); timeout 5 python kom.py 3 <<< 'quit' >/dev/null; sleep 1; tasklist /FI "PID eq $P" | grep -q "gta_sa.exe" && taskkill /F /PID $P >/dev/null; sleep 1; bash s_son.sh $1
