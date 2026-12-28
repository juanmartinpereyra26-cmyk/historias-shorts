import torch,json,re,sys,os,subprocess,numpy as np,soundfile as sf,torchaudio
from transformers import Wav2Vec2ForCTC
from scipy.signal import resample_poly
from guion import G
torch.set_num_threads(4);D='../cb/al/';vo=json.load(open(D+'vocab.json'));m=Wav2Vec2ForCTC.from_pretrained(D).eval()
SPD=float(os.environ.get('SPD','1.14'));SR=24000
FILT=f'silenceremove=start_periods=1:start_threshold=-45dB:stop_periods=-1:stop_duration=0.32:stop_threshold=-42dB,atempo={SPD},highpass=f=75,equalizer=f=3500:t=q:w=1:g=2.5,acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=3dB'
def prep(f):
    o=f.replace('.wav','.p.wav');subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f,'-af',FILT,'-ar',str(SR),'-ac','1',o],check=True);a,_=sf.read(o,dtype='float32');z=np.where(abs(a)>.012)[0];return a[max(0,z[0]-200):z[-1]+1600]
def align(a,cap,sub):
    ws=cap.split();tk=[];ix=[]
    for i,w in enumerate(ws):
        s=re.sub(r'[^a-záéíóúñü ]','',(sub or {}).get(w.strip('.,!¡¿?:'),w).lower())
        if tk:tk.append(vo['|']);ix.append(-1)
        for c in s:tk.append(vo['|'] if c==' ' else vo[c]);ix.append(i)
    x=resample_poly(a,2,3).astype('float32');x=(x-x.mean())/x.std()
    with torch.inference_mode():lp=m(torch.tensor(x)[None]).logits.log_softmax(-1)
    al,sc=torchaudio.functional.forced_align(lp,torch.tensor([tk]),blank=vo['[PAD]' if '[PAD]' in vo else '<pad>']);sp=torchaudio.functional.merge_tokens(al[0],sc[0].exp(),blank=vo['[PAD]' if '[PAD]' in vo else '<pad>'])
    f=len(a)/SR/lp.shape[1];W=[[w,None,None,[]] for w in ws]
    for s,i in zip(sp,ix):
        if i<0:continue
        if W[i][1] is None:W[i][1]=s.start*f
        W[i][2]=s.end*f;W[i][3].append(s.score)
    return W
def pv(a):
    o=[]
    for i in range(0,len(a)-1200,1200):
        w=a[i:i+1200]
        if w.std()<.03:continue
        c=np.correlate(w,w,'full')[1199:];k=60+c[60:340].argmax()
        if c[k]>.5*c[0]:o.append(SR/k)
    o=np.array(o);return np.std(12*np.log2(o/np.median(o)))
force=dict(x.split('=') for x in sys.argv[1:])
t=0;out=[];T=[]
for id,base,cap,sub,p in G:
    best=None;R=[]
    for n in range(6):
        f=f'../cb/h/{base}_{n}.wav'
        if not os.path.exists(f):continue
        a=prep(f);W=align(a,cap,sub);wm=[float(np.mean(w[3])) for w in W];mean=np.mean(wm);lo=min(wm);tail=len(a)/SR-W[-1][2];a=a[:int((W[-1][2]+.26)*SR)];e=pv(a)
        q=mean+.35*lo+.02*min(e,7)-.3*max(0,tail-.35);R.append((n,round(q,2),f'conf{mean:.2f} min{lo:.2f}({W[int(np.argmin(wm))][0]}) cola{tail:.2f} ent{e:.1f} {len(a)/SR:.1f}s'))
        if (id in force and int(force[id])==n) or (id not in force and (best is None or q>best[0])):best=(q,n,a,W)
    print(id,'->',best[1],R);_,_,a,W=best;a=a/abs(a).max()*.88;a=a.copy();a[-600:]*=np.linspace(1,0,600);s=t
    out+=[a,np.zeros(int(p*SR))];T.append(dict(id=id,s=round(s,3),e=round(t+(len(a)+int(p*SR))/SR,3),w=[[w[0],round(s+w[1],3),round(s+w[2],3)] for w in W]));t+=(len(a)+int(p*SR))/SR
sf.write('voz.wav',np.concatenate(out),SR);json.dump(T,open('tl.json','w'),ensure_ascii=False);print('total',round(t,1))
