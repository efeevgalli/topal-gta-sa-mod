U="KULLANICI/Documents/GTA San Andreas User Files"; n=$(ls "$U" | wc -l); b=$(head -5 CALISMA/saka/once_sha.txt | sha256sum -c - 2>/dev/null | grep -c ": OK")
[ "$n $b" = "8 5" ] && echo "user folder: unchanged" || { echo "USER FOLDER CHANGED ($n entries, $b of 5 the same)"; ls -la "$U"; }
