D='/nologo /W3 /O2 /MT /D_CRT_SECURE_NO_WARNINGS'; L='/link user32.lib kernel32.lib winmm.lib gdi32.lib /SUBSYSTEM:WINDOWS,5.01'
rm -f TopalGorev.asi st/TopalGorev.asi
cmd //c ".\\b.bat cl $D /LD TopalGorev.c /Fe:TopalGorev.asi $L" 2>&1 | grep -E "error|warning C4(013|700|715)"
cmd //c ".\\b.bat cl $D /DSELFTEST /LD TopalGorev.c /Fo:st\\ /Fe:st\\TopalGorev.asi $L" 2>&1 | grep -E "error|warning C4(013|700|715)"
cp topalgor.dat st/
