#!/bin/bash
# en la carpeta del video: arma voz.wav y transcribe, con los grabadores en pausa
P=$(pgrep -f 'vz.py'); kill -STOP $P 2>/dev/null; trap 'kill -CONT $P 2>/dev/null' EXIT
../cbv/bin/python voz.py "$@" 2>&1 | grep -vi warn | cut -c1-200 | tail -18
python3 asr.py 2>&1 | cut -c1-400 | tail -14
