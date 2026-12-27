#!/bin/bash
# rehace.sh carpeta : rearma y renderiza un video tras regrabar pasajes (espera si auto.sh esta renderizando)
S=/tmp/claude-0/s/179303607406/scratchpad; cd $S
while pgrep -f run_full.sh >/dev/null; do sleep 3; done
d=$1; cd $S/$d; pkill -STOP -f voz/cola.py
../cbv/bin/python ../kit/voz2.py 2>/dev/null > voz.log
python3 ../voz/as.py pas/*_0.wav 2>/dev/null > asr.txt
../kit/prueba.sh > prueba.log 2>&1
cd $S; ./run_full.sh $d > $d/run.log 2>&1; pkill -CONT -f voz/cola.py
echo "REHECHO $d $(grep ^total $d/voz.log) $(tail -3 $d/run.log | tr '\n' ' ')" >> auto.log
