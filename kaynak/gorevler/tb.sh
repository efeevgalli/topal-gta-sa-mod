# builds the named tests side by side; prints only errors
b(){ t=$1; mkdir -p b_$t; rm -f $t.exe; cmd //c ".\\b.bat cl /nologo /W3 /O2 /MT /D_CRT_SECURE_NO_WARNINGS /DSELFTEST $t.c /Fob_$t\\ /Fe$t.exe" > b_$t/log.txt 2>&1; [ -e $t.exe ] || { echo "== $t NOT BUILT"; iconv -f cp1254 -t utf-8 -c b_$t/log.txt | sed 's/.*gorev_v7.//' | grep -aE "error|LNK" | sort -u | cut -c1-220 | head -${2:-10}; }; }
for t in "$@"; do b $t & done; wait
