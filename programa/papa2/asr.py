import sherpa_onnx as s,soundfile as sf,json,os
pass;d='../papa/voz/sherpa-onnx-whisper-base/base-'
r=s.OfflineRecognizer.from_whisper(d+'encoder.int8.onnx',d+'decoder.int8.onnx',d+'tokens.txt',language='es',num_threads=2)
a,sr=sf.read('voz.wav',dtype='float32')
for x in json.load(open('tl.json')):
    st=r.create_stream();st.accept_waveform(sr,a[int(x['s']*sr):int(x['e']*sr)]);r.decode_stream(st);print('-',st.result.text)
