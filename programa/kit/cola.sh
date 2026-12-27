#!/bin/bash
# cola.sh W : genera voces de las carpetas listadas en cola.txt, en orden, y espera nuevas
cd "$(dirname $0)"; n=1
while true; do v=$(sed -n ${n}p cola.txt); if [ -z "$v" ]; then sleep 10; continue; fi
[ "$v" = FIN ] && exit; ../cbv/bin/python vz.py $v $1 2 > vz_${v}_$1.out 2>&1; echo $v >> hecho_$1.txt; n=$((n+1)); done
