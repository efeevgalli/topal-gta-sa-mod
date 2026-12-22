b(){ t=$1; mkdir -p b_$t; rm -f $t.exe; cmd //c ".\\b.bat cl /nologo /W3 /O2 /MT /D_CRT_SECURE_NO_WARNINGS /DSELFTEST $t.c /Fob_$t\\ /Fe$t.exe" 2>&1 | grep -a "error" | head -12; }; b $1
