call "C:\Program Files (x86)\Microsoft Visual Studio\2022\BuildTools\VC\Auxiliary\Build\vcvarsamd64_x86.bat" >nul
cd /d "%~dp0"
cl /nologo /W3 /O2 /MT /D_CRT_SECURE_NO_WARNINGS /LD TopalTest.c /Fe:TopalTest.asi /link user32.lib kernel32.lib /SUBSYSTEM:WINDOWS,5.01
