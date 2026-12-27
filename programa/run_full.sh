#!/bin/bash
# run_full.sh carpeta : pausa las voces propias, mezcla, renderiza, arma salida.mp4 y las reanuda
cd /tmp/claude-0/s/179303607406/scratchpad/$1
V=$(pgrep -f "vz.py"); [ -n "$V" ] && kill -STOP $V
trap '[ -n "$V" ] && kill -CONT $V' EXIT
rm -f salida.mp4 p[0-3].mp4
python3 ../kit/gen.py && python3 ../kit/mix.py && node r.js full > full.log 2>&1 && ffmpeg -v error -y -f concat -i l.txt -i mix.wav -c:v copy -af "loudnorm=I=-14:TP=-2.5:LRA=11,aresample=192000,alimiter=limit=0.78:level=false:attack=2:release=60,aresample=48000" -ar 48000 -c:a aac -b:a 224k -shortest -movflags +faststart salida.mp4
ls -la salida.mp4; ffmpeg -i salida.mp4 -af ebur128=peak=true -vn -f null - 2>&1 | grep -E "Duration|I:|Peak:"
