#!/bin/bash
# hoja.sh frac [cols] : compila, saca un cuadro por plano y arma hoja.jpg
python3 ../kit/gen.py && node r.js sheet $1 A && ffmpeg -v error -y -framerate 1 -i sA/%02d.jpg -vf "scale=250:-1,tile=${2:-9}x3" -frames:v 1 hoja$1.jpg
