#!/bin/bash
# regra.sh carpeta pasaje : espera la regrabacion, la transcribe y rearma el video
cd /tmp/claude-0/s/179303607406/scratchpad
until [ -f $1/pas/$2_0.wav ]; do sleep 3; done; sleep 2
grep "^Q $1 $2" voz/cola.log|tail -1; python3 voz/as.py $1/pas/$2_0.wav 2>/dev/null|tail -1
until grep -q "^LISTO $1 .*Peak" auto.log; do sleep 3; done
./rehace.sh $1; grep $2 $1/voz.log; ./ver.sh $1|grep -E "I:|Peak|dur"
