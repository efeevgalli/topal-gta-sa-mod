# baslat.sh PLACE : start the test copy and load a save
python kom.py ac >/dev/null; sleep 6
[ "$2" = menu ] && printf "wait 1500\nshot menu2\n" | python kom.py 30 | head -1
printf "w BA6797 b 0\nw BA6798 b 0\nstart $1\n" | python kom.py 25 | tail -1; for i in $(seq 25); do sleep 1; printf 'r C8D4C0 d\nr C3EFAB b\n' | python kom.py 12 | tr '\n' ' ' | grep -q "C8D4C0 = 9 .* = 0 " && break; done; printf 'state\n' | python kom.py 5

bash bekci.sh
