#!/bin/bash
# Prepara el programa. Uso: bash instalar.sh [dibujo|voz|todo]. "voz" descarga unos 10 GB.
set -e; cd "$(dirname "$0")"; Q=${1:-todo}
if [ $Q != voz ]; then
  (cd papa && npm ci --silent); for d in camp hanoi papa2; do ln -sfn ../papa/node_modules $d/node_modules; done
fi
if [ $Q != dibujo ]; then
  g(){ [ -s "$2" ] && return; for i in 1 2 3 4 5 6; do curl -sfL -C - -m 900 -o "$2.part" "https://huggingface.co/$1" && { mv "$2.part" "$2"; return; }; sleep 15; done; echo "FALLO $2"; return 1; }
  mkdir -p cb/mod cb/al cb/h papa/voz
  uv venv -q -p 3.12 cbv
  uv pip install -q -p cbv/bin/python torch==2.6.0 torchaudio==2.6.0 transformers==5.2.0 diffusers==0.29.0 conformer==0.3.2 safetensors==0.5.3 librosa==0.11.0 s3tokenizer==0.3.0 resemble-perth==1.0.1 omegaconf pyloudnorm pykakasi==2.3.0 spacy-pkuseg==1.0.2 numpy==1.26.4 scipy 'setuptools<81' soundfile
  uv pip install -q -p cbv/bin/python --no-deps chatterbox-tts==0.1.7
  B=ResembleAI/chatterbox/resolve/main; L=ResembleAI/Chatterbox-Multilingual-es-mx-latam/resolve/main; A=jonatasgrosman/wav2vec2-large-xlsr-53-spanish/resolve/main
  g $L/t3_es_mx_latam.safetensors cb/mod/t3.safetensors; g $B/s3gen_v3.safetensors cb/mod/s3gen.safetensors; g $B/ve.safetensors cb/mod/ve.safetensors; g $B/conds.pt cb/mod/conds.pt; g $L/grapheme_mtl_merged_expanded_v1.json cb/mod/tok.json
  for f in config.json preprocessor_config.json vocab.json pytorch_model.bin; do g $A/$f cb/al/$f; done
  pip install -q sherpa-onnx soundfile numpy scipy
  [ -d papa/voz/sherpa-onnx-whisper-base ] || curl -sfL https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-base.tar.bz2 | tar xj -C papa/voz
fi
echo LISTO
