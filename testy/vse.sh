#!/bin/bash
# VŠECHNY ZKOUŠKY PŘED NAHRÁNÍM. bash testy/vse.sh [světy, třeba "1 2 3"]. Výstup do /tmp/vse/, nakonec souhrn.
# Snímky /tmp/w9/strkac*.png a testy/film.py je potřeba projít očima, čísla nevidí, co je zakryté.
cd "$(dirname "$0")/.."; mkdir -p /tmp/vse /tmp/w9; rm -f /tmp/vse/*; S=${1:-1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16}
python3 testy/planovac.py '[]' >/dev/null
for w in $S; do a=$(( (w-1)*10 )); (timeout 900 python3 testy/rekvizity.py $a $((a+9)) > /tmp/vse/rek$w.txt 2>&1; timeout 900 python3 testy/rekvizity.py $a $((a+9)) donut vata > /tmp/vse/rekd$w.txt 2>&1) & while [ $(jobs -r | wc -l) -ge 4 ]; do sleep 1; done; done; wait
for w in $S; do timeout 400 python3 testy/strkac.py $w > /tmp/vse/foto$w.txt 2>&1 & while [ $(jobs -r | wc -l) -ge 4 ]; do sleep 1; done; done; wait
(timeout 1200 python3 testy/hrac.py '[0,1,2,3,4,10,11,13,17,20,22,24,26,28,30,32,34,36,38,40,42,44,46,48,50,52,54,56,58,60,62,64,66,68,70,72,74,76,78,80,82,84,86,88,90,92,94,96,98,100,102,104,106,108,110,112,114,116,118,120,122,124,126,128,130,132,134,136,138,140,142,144,146,148,150,152,154,156,158]' 8 > /tmp/vse/hrac1.txt 2>&1 & timeout 1200 python3 testy/hrac.py '[5,6,7,8,12,14,15,16,18,21,23,25,27,31,33,35,37,41,43,45,47,51,53,55,57,61,63,65,67,71,73,75,77,81,83,85,87,91,93,95,97,101,103,105,107,111,113,115,117,121,123,125,127,131,133,135,137,141,143,145,147,151,153,155,157]' 8 > /tmp/vse/hrac2.txt 2>&1 & timeout 1200 python3 testy/hrac.py '[0,1,2,3,4,10,11,13,17,20,22,24,26,28,30,32,34,36,38,40,42,44,46,48,50,52,54,56,58]' 6 donut vata > /tmp/vse/hrac3.txt 2>&1 & timeout 1200 python3 testy/hrac.py '[5,6,7,8,12,14,15,16,18,21,23,25,27,31,33,35,37,41,43,45,47,51,53,55,57]' 6 donut vata > /tmp/vse/hrac4.txt 2>&1 & wait)
(timeout 600 python3 testy/zele_strkac.py > /tmp/vse/zele.txt 2>&1 & timeout 600 python3 testy/obrazovky_svety.py > /tmp/vse/obrazovky.txt 2>&1 & timeout 600 python3 testy/plosinovka_dotyk.py > /tmp/vse/dotyk.txt 2>&1 & timeout 600 python3 testy/ukazky_svety.py 0 175 > /tmp/vse/ukazky.txt 2>&1 & wait)
(timeout 600 python3 testy/metla_robot.py start bavlna 6 > /tmp/vse/boss.txt 2>&1 & timeout 600 python3 testy/honicka.py > /tmp/vse/honicka.txt 2>&1 & timeout 600 python3 testy/opice.py '[0,1,2,3,4,5,6,7,8]' 3 > /tmp/vse/opice.txt 2>&1 & timeout 600 python3 testy/od_nuly.py > /tmp/vse/od_nuly.txt 2>&1 & wait)
echo "== REKVIZITY"; tail -qn1 /tmp/vse/rek*.txt; grep -h "→" /tmp/vse/rek*.txt | sort | uniq -c
echo "== HRÁČ"; grep -h "LEVEL\|konec" /tmp/vse/hrac*.txt
echo "== UKÁZKY s chybou"; grep -c "NE" /tmp/vse/ukazky.txt; echo "== OBRAZOVKY"; tail -n1 /tmp/vse/obrazovky.txt; echo "== BOSS"; cat /tmp/vse/boss.txt; echo "== OPICE"; tail -n1 /tmp/vse/opice.txt; echo "== OD NULY"; tail -n5 /tmp/vse/od_nuly.txt; echo "== HONIČKA"; tail -n1 /tmp/vse/honicka.txt
python3 testy/pred_levelem.py > /tmp/vse/pred.txt 2>&1; echo "== OBRAZOVKA PŘED LEVELEM"; tail -n1 /tmp/vse/pred.txt; python3 testy/kdo_v_levelu.py > /tmp/vse/kdo.txt 2>&1; echo "== KOHO POTKÁŠ"; tail -n1 /tmp/vse/kdo.txt
echo "== PÁDY PROGRAMU"; grep -l "Traceback\|TypeError\|ReferenceError" /tmp/vse/*.txt
echo "== RYTÍŘ SE VRACÍ"; python3 testy/rytir_zpet.py | tr "|" "\n" | grep -c ROZBITÝ
