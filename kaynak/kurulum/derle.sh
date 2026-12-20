#!/bin/bash
# kaldirma programi, sonra icine gomuldugu kurulum programi
cd "$(dirname "$0")"; C=/c/Windows/Microsoft.NET/Framework64/v4.0.30319/csc.exe
export MSYS2_ARG_CONV_EXCL='*'
R="/r:System.dll /r:System.Core.dll /r:System.Drawing.dll /r:System.Windows.Forms.dll /r:System.IO.Compression.dll /r:System.IO.Compression.FileSystem.dll"
"$C" /nologo /codepage:65001 /optimize+ /target:winexe /win32icon:topal.ico /define:KALDIR $R /out:kaldir.exe Kurulum.cs || exit 1
"$C" /nologo /codepage:65001 /optimize+ /target:winexe /win32icon:topal.ico $R /resource:..\\cikti\\Topal_Mod_Kurulumsuz.zip,paket.zip /resource:kaldir.exe,kaldir.exe /resource:afis.png,afis.png /out:..\\cikti\\Topal_Mod_Kurulum.exe Kurulum.cs || exit 1
