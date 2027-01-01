#!/bin/bash
# guardar.sh proyecto archivo "mensaje"
S=/tmp/claude-0/s/179303607406/scratchpad;cd /home/user/historias-shorts
cp $S/$1/salida.mp4 videos/$2;mkdir -p programa/$1/pas
for f in ens.py ayuda0.js ayuda.js ay3.js sets.py shots.js armar.sh guion.py nuevo.js extra2.js planos.js arma.py mkcues.py cues.py tl.json l.txt mk.py cab.js comun.js filt.txt base.txt escenas.js mejoras.js cortes.json r.js v.js a.html hoja.sh;do [ -f $S/$1/$f ]&&cp $S/$1/$f programa/$1/;done
cp $S/kit/tlfake.py programa/kit/;cp $S/run_full.sh programa/ 2>/dev/null
rmdir programa/$1/pas
git add -A;git status --short|head -20
git commit -qm "$3"
git push -q origin main 2>&1|tail -2;git status -sb|head -2
