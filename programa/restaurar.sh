#!/bin/bash
# Rearma el espacio de trabajo en un chat nuevo. Uso: bash restaurar.sh /ruta/del/scratchpad [dibujo|voz|todo]
# "voz" descarga unos 11 GB. Se puede repetir: no pisa lo que ya exista.
set -e; P=$(cd "$(dirname "$0")"; pwd); S=${1:?falta la carpeta de trabajo}; Q=${2:-todo}; mkdir -p "$S"; S=$(cd "$S"; pwd)
[ "$(basename "$S")" = scratchpad ] || { echo "La carpeta de trabajo tiene que llamarse scratchpad"; exit 1; }
cp -rn "$P"/. "$S"/; cp -rn "$P"/fuentes/. "$S"/
grep -rlIE --include=*.sh --include=*.py --exclude-dir={env,cbv,node_modules} --exclude=restaurar.sh '/tmp/[^ "'"'"']*scratchpad' "$S" | xargs -r sed -Ei "s#/tmp/[^ \"']*scratchpad#$S#g"
cd "$S"; bash instalar.sh $Q
for d in */; do [ -f $d/guion.py ] && [ ! -e $d/node_modules ] && ln -s ../papa/node_modules $d/node_modules; mkdir -p $d/pas $d/pasC; done
if [ $Q != dibujo ]; then
  H=https://huggingface.co; mkdir -p voz/m2
  [ -d voz/env ] || uv venv -q -p 3.12 voz/env
  uv pip install -q -p voz/env/bin/python voxcpm==2.0.3 torch==2.7.1 torchaudio==2.7.1 transformers==5.27.1 soundfile==0.14.0
  for f in audiovae.pth config.json model.safetensors special_tokens_map.json tokenization_voxcpm2.py tokenizer.json tokenizer_config.json; do [ -s voz/m2/$f ] || { curl -sfL --retry 6 -C - -o voz/m2/$f.part $H/openbmb/VoxCPM2/resolve/main/$f && mv voz/m2/$f.part voz/m2/$f; }; done
  [ -d wsm/sherpa-onnx-whisper-small ] || { mkdir -p wsm; curl -sfL --retry 6 https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-small.tar.bz2 | tar xj -C wsm; }
  [ -s voz/spk.onnx ] || curl -sfL --retry 6 -o voz/spk.onnx $H/csukuangfj/speaker-embedding-models/resolve/main/wespeaker_en_voxceleb_resnet34_LM.onnx
fi
echo "ESPACIO LISTO en $S"
