#!/bin/bash
# master.sh: mix.wav -> master.wav a -14 LUFS (en la carpeta del video)
lu(){ ffmpeg -hide_banner -i "$1" -af ebur128 -f null - 2>&1 | grep "I:" | tail -1 | grep -oE '\-?[0-9.]+ LUFS' | cut -d' ' -f1; }
G=$(python3 -c "print(-14-($(lu mix.wav)))")
for i in 1 2 3 4; do
 ffmpeg -v error -y -i mix.wav -af "volume=${G}dB,acompressor=threshold=0.5:ratio=3:attack=4:release=90,aresample=192000,alimiter=limit=0.78:level=false:attack=2:release=60,aresample=48000" master.wav
 I=$(lu master.wav); G=$(python3 -c "print($G+(-14-($I)))"); echo "vuelta $i: $I"
 python3 -c "exit(0 if abs($I+14)<.25 else 1)" && break
done
