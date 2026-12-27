#!/bin/bash
# auto.sh carpeta... : espera la voz de cada una, la arma, comprueba y renderiza
S=/tmp/claude-0/s/179303607406/scratchpad; cd $S
while pgrep -f "run_full.sh papa2" >/dev/null; do sleep 3; done
pgrep -f voz/cola.py >/dev/null || nohup voz/env/bin/python voz/cola.py >> voz/cola.log 2>&1 &
for d in "$@"; do
  grep -q "^LISTO $d .*Peak" auto.log && continue  # ya LISTO
  until ls $S/$d/pas/*-fin_0.wav >/dev/null 2>&1; do sleep 5; done
  cd $S/$d; C=$(pgrep -f cola.py); kill -STOP $C
  ../cbv/bin/python ../kit/voz2.py 2>/dev/null > voz.log
  T=$(awk '/^total/{print $2}' voz.log); P=$(python3 -c "t=$T;print(round(max(.94,t/46.5),3) if t<46 else 1 if t<=55 else round(min(1.1,t/55),3))")
  [ "$P" != 1 ] && SPD=$P ../cbv/bin/python ../kit/voz2.py 2>/dev/null > voz.log; echo "spd $P" >> voz.log
  python3 ../voz/as.py pas/*_0.wav 2>/dev/null > asr.txt
  ../kit/prueba.sh > prueba.log 2>&1; ../kit/hoja.sh .5 9 >/dev/null 2>&1
  cd $S; ./run_full.sh $d > $d/run.log 2>&1; pkill -CONT -f cola.py
  echo "LISTO $d $(grep ^total $d/voz.log) $(tail -3 $d/run.log | tr '\n' ' ')"
done
