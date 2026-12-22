cmd //c ".\\b.bat cl /nologo /W2 /O2 /MT /D_CRT_SECURE_NO_WARNINGS /LD hjob.c /Fe:wsf\\probe.dll /link user32.lib kernel32.lib" 2>&1 | grep -E " error |LNK"; cd wsf
run(){ n=$1; shift; rm -f m.txt crash.txt; env "$@" timeout 20 ./p.exe; echo "== $n $(tail -1 w.txt | cut -c1-60)"; [ -f crash.txt ] && cat crash.txt; mv m.txt m_$n.txt 2>/dev/null; cat TopalHud.log | grep map; }
run y169 HUD=1 W=2560 H=1440 ASP=1.77778; run y43 HUD=1 W=1024 H=768 ASP=1.33333; run y43b HUD=1 W=1920 H=1440 ASP=1.33333; run y219 HUD=1 W=3440 H=1440 ASP=2.38889; run eski HUD=1 OLDMAP=1
