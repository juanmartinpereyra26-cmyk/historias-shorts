#!/bin/bash
# ver.sh carpeta : resumen del video terminado + hoja fin.jpg
cd /tmp/claude-0/s/179303607406/scratchpad/$1
grep "LISTO $1" ../auto.log | grep -oE "total [0-9.]+|I: +-[0-9.]+ LUFS +L|Peak: +-[0-9.]+"
cut -c1-120 voz.log; cat asr.txt
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 salida.mp4); echo dur $D
ffmpeg -v error -y -i salida.mp4 -vf "fps=21/$D,scale=216:-1,tile=7x3" -frames:v 1 fin.jpg
