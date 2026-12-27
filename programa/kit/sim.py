import sherpa_onnx as s,soundfile as sf,numpy as np,glob,sys
from f0 import st
x=s.SpeakerEmbeddingExtractor(s.SpeakerEmbeddingExtractorConfig(model='voz/spk.onnx',num_threads=1))
def e(f):
    a,sr=sf.read(f,dtype='float32');q=x.create_stream();q.accept_waveform(sr,a);q.input_finished();v=np.array(x.compute(q));return v/np.linalg.norm(v)
C=[e(f) for f in glob.glob('corea/pas/*_0.wav')];c=np.mean(C,0);c/=np.linalg.norm(c)
print('corea consigo misma',[round(float(v@c),2) for v in C])
for d in sys.argv[1:]:
    for f in sorted(glob.glob(d)):print(round(float(e(f)@c),2),f,st(f)[:50])
