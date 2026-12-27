# cola de voces: env/bin/python cola.py  (lee cola.txt: "carpeta tomas"; se puede ampliar en marcha)
from q import *;import soundfile as sf,sys,re,importlib.util
B='/tmp/claude-0/s/179303607406/scratchpad/';ST='(excited storyteller, very expressive, suspenseful, lively pace)'
def G_(d):
    s=importlib.util.spec_from_file_location('g',B+d+'/guion.py');g=importlib.util.module_from_spec(s);s.loader.exec_module(g);return g.G
def say(cap,sub):
    return ' '.join((lambda b,w:w.replace(b,sub[b]) if sub and b in sub and (b[-1:].isdigit() or sub[b][:1]=="=") else w)(w.strip('.,!¡¿?:'),w) for w in cap.split())
def tramos(G,mx=165):
    P=[];c=[]
    for l in G:
        if c and sum(len(x[2]) for x in c)+len(l[2])>mx:P.append(c);c=[]
        c.append(l)
    return P+[c]
def pend():
    for ln in open(B+'voz/cola.txt'):
        if not ln.strip():continue
        d,n=ln.split()[:2]
        for t in range(int(n)):
            for i,c in enumerate(tramos(G_(d))):
                f=B+f'{d}/pas/{"-".join([c[0][0],c[-1][0]])}_{t}.wav'
                if not os.path.exists(f):return d,f,c,t
if __name__=='__main__':
    m=load(False,False);SR=m.tts_model.sample_rate
    while True:
        x=pend()
        if not x:
            time.sleep(20);continue
        d,f,c,t=x;os.makedirs(os.path.dirname(f),exist_ok=True);X=' '.join(say(l[2],l[3]) for l in c);torch.manual_seed(11+t*31);t0=time.time()
        a=m.generate(text=ST+X,reference_wav_path=B+'papa/m_2_grave_misterio.wav',cfg_value=2.0,inference_timesteps=8);sf.write(f+'.tmp.wav',a,SR);os.rename(f+'.tmp.wav',f);print('Q',d,os.path.basename(f),round(len(a)/SR,1),round(time.time()-t0),flush=True)
