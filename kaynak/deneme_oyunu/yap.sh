cmd //c ".\\b.bat cl /nologo /W3 /O2 /MT /D_CRT_SECURE_NO_WARNINGS /LD Deneme.c /Fe:Deneme.asi /link user32.lib kernel32.lib" 2>&1 | grep -aE "error|warning C4(013|700|715)" | iconv -f cp1254 -t utf-8 -c
cp Deneme.asi /d/GTASA_Yedek/Topal_deneme_oyun/ && echo "driver in place"
