cmd //c ".\\b.bat cl /nologo /W2 /O2 /MT /D_CRT_SECURE_NO_WARNINGS host.c /link user32.lib kernel32.lib /BASE:0x60000000 /FIXED /DYNAMICBASE:NO" 2>&1 | grep -iE " error|LNK"
