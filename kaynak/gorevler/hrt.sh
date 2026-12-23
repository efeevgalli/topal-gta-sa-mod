# the build for the test copy, with a list of addresses (oyun/harita.json)
cd CALISMA/gorev_v7; rm -f hrt/TopalGorev.asi
cmd //c ".\\b.bat cl /nologo /W3 /O2 /MT /D_CRT_SECURE_NO_WARNINGS /LD TopalGorev.c /Fo:hrt\\ /Fe:hrt\\TopalGorev.asi /link user32.lib kernel32.lib winmm.lib gdi32.lib /SUBSYSTEM:WINDOWS,5.01 /MAP:hrt\\h.map" 2>&1 | grep -E "error|C4013|C4700|C4715"
python hrt.py
