# Postaví index.html ze zdroje/. Jednou předem: ln -s SLOŽKA_HRY /home/claude/jojo-souboj; mkdir -p /home/claude/zaloha /home/claude/jt; git show e7c4a9e:index.html > /home/claude/zaloha/index-2026.12.29.22.html
# Číslo verze si vezme z verze.txt, zkontroluje, že se kód dá přečíst, a teprve potom přepíše hru
set -e
D=/home/claude/jojo-souboj; mkdir -p /tmp/w9; cp $D/zdroj/stavba/*.py /tmp/w9/; O=/tmp/w9/nova.html
python3 /tmp/w9/pW.py /home/claude/zaloha/index-2026.12.29.22.html $O; python3 /tmp/w9/vloz.py $O $O; python3 /tmp/w9/pKon.py $O $O
V=$(cat $D/verze.txt); python3 - "$O" "$V" <<'P'
import sys,re
f,v=sys.argv[1:];s=open(f,encoding='utf8').read();s,n=re.subn(r"const VER='[^']*'","const VER='%s'"%v.strip(),s);assert n==1;open(f,'w',encoding='utf8').write(s)
P
node -e "const s=require('fs').readFileSync('$O','utf8');for(const m of s.matchAll(/<script(?![^>]*src)(?![^>]*json)[^>]*>([\s\S]*?)<\/script>/g))new Function(m[1])" && mv $O $D/index.html && echo POSTAVENO $V
