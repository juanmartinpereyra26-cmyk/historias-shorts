#!/bin/bash
# prueba de sonido con voz muda: ../kit/prueba.sh (dentro de la carpeta)
[ -s voz.wav ] && { echo "ya hay voz real"; exit; }
python3 - <<'P'
import json,numpy as np,wave
d=json.load(open('tl.json'));tl=d if isinstance(d,list) else d.get('tl')
w=wave.open('voz.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(24000);w.writeframes((np.random.randn(int(tl[-1]['e']*24000))*3000).astype('<i2').tobytes());w.close()
P
python3 ../kit/mix.py 2>&1 | tail -4; rm -f voz.wav
