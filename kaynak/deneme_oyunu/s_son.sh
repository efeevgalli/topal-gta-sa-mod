# new build of the three add-ons into the test copy, start, load save $1
cd CALISMA/oyun; export PYTHONUTF8=1; D=/d/GTASA_Yedek/Topal_deneme_oyun/modloader
timeout 12 python kom.py 3 <<< 'quit' >/dev/null; sleep 2; cp ../gorev2/TopalGorev.asi "$D/Topal Gorevler/"; cp ../silah/asi/TopalSilah.asi "$D/Topal Silahlar/"; cp ../isaret/TopalIsaret.asi "$D/Topal Isaretler/"; timeout 60 bash baslat.sh $1 $2 | grep -E "state|USER|user" | cut -c1-230
