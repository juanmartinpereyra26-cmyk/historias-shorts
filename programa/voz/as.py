import sherpa_onnx as s,soundfile as sf,sys,numpy as np
from scipy.signal import resample_poly
d='/tmp/claude-0/s/179303607406/scratchpad/papa/voz/sherpa-onnx-whisper-base/base-'
r=s.OfflineRecognizer.from_whisper(d+'encoder.int8.onnx',d+'decoder.int8.onnx',d+'tokens.txt',language='es',num_threads=2)
for f in sys.argv[1:]:
    a,sr=sf.read(f,dtype='float32')
    if sr==48000:a=resample_poly(a,1,3).astype('float32');sr=16000
    st=r.create_stream();st.accept_waveform(sr,a[:29*sr]);r.decode_stream(st);print(f,'-',st.result.text)
