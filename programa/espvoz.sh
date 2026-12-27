#!/bin/bash
# espvoz.sh carpeta : espera la voz completa y muestra el control
cd /tmp/claude-0/s/179303607406/scratchpad; d=$1
until ls $d/pas/*-fin_0.wav >/dev/null 2>&1 && [ $d/prueba.log -nt $d/asr.txt ] && [ $(wc -l < $d/asr.txt) -ge 5 ]; do sleep 5; pgrep -f auto.sh >/dev/null && pgrep -f guardia.sh >/dev/null || { echo MURIO; break; }; done
cut -c1-110 $d/voz.log; cat $d/asr.txt
