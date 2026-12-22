D='/nologo /W3 /O2 /MT /D_CRT_SECURE_NO_WARNINGS'; L='/link user32.lib kernel32.lib /SUBSYSTEM:WINDOWS,5.01'
cmd //c ".\\b.bat cl $D /LD TopalSilah.c /Fe:TopalSilah.asi $L" 2>&1 | grep -E "error|warning"
cmd //c ".\\b.bat cl $D /DSELFTEST /LD TopalSilah.c /Fo:st\\ /Fe:st\\TopalSilah.asi $L" 2>&1 | grep -E "error|warning"
cp topalsil.dat st/; ls -la TopalSilah.asi st/TopalSilah.asi
