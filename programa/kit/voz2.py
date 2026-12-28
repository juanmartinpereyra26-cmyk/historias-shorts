# arma voz.wav + tl.json desde pas/ (dentro de la carpeta): ../cbv/bin/python ../kit/voz2.py [tramo=n]
import torch,json,re,sys,os,glob,subprocess,numpy as np,soundfile as sf,torchaudio
sys.path.insert(0,'.')
from transformers import Wav2Vec2ForCTC
from scipy.signal import resample_poly
from guion import G
torch.set_num_threads(2);D='../cb/al/';vo=json.load(open(D+'vocab.json'));m=Wav2Vec2ForCTC.from_pretrained(D).eval();SR=48000;PAD=vo['[PAD]' if '[PAD]' in vo else '<pad>']
SPD=float(os.environ.get('SPD','1'));GAP=float(os.environ.get('GAP','.55'))
FILT=(f'atempo={SPD},' if SPD!=1 else '')+(open('filt.txt').read().strip() if os.path.exists('filt.txt') else 'highpass=f=65,equalizer=f=3200:t=q:w=1.2:g=1.5,acompressor=threshold=-20dB:ratio=2:attack=12:release=160:makeup=2dB')
def prep(f):
    o=f[:-4]+'.p.wav.tmp';subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f,'-af',FILT,'-ar',str(SR),'-ac','1','-f','wav',o],check=True);a,_=sf.read(o,dtype='float32');os.remove(o);return a
def align(a,L):
    ws=[(l[0],w,(l[3] or {}).get(w.strip('.,!¡¿?:'),w)) for l in L for w in l[2].split()];tk=[];ix=[]
    for i,(_,w,s) in enumerate(ws):
        s=re.sub(r'[^a-záéíóúñü ]','',s.lower())
        if tk:tk.append(vo['|']);ix.append(-1)
        for c in s:tk.append(vo['|'] if c==' ' else vo[c]);ix.append(i)
    x=resample_poly(a,1,3).astype('float32');x=(x-x.mean())/x.std()
    with torch.inference_mode():lp=m(torch.tensor(x)[None]).logits.log_softmax(-1)
    al,sc=torchaudio.functional.forced_align(lp,torch.tensor([tk]),blank=PAD);sp=torchaudio.functional.merge_tokens(al[0],sc[0].exp(),blank=PAD)
    f=len(a)/SR/lp.shape[1];W=[[l,w,None,None,[]] for l,w,_ in ws]
    for s,i in zip(sp,ix):
        if i<0:continue
        if W[i][2] is None:W[i][2]=s.start*f
        W[i][3]=s.end*f;W[i][4].append(s.score)
    return W
force=dict(x.split('=') for x in sys.argv[1:]);ids=[l[0] for l in G];P={}
for f in glob.glob('pas/*_?.wav'):
    k,n=os.path.basename(f)[:-4].rsplit('_',1);a,b=k.split('-');P.setdefault((ids.index(a),ids.index(b)),[]).append((n,f))
t=0;out=[];TL=[]
for (i,j),F in sorted(P.items()):
    L=G[i:j+1];best=None;k=f'{ids[i]}-{ids[j]}';R=[]
    for n,f in sorted(F):
        a=prep(f);W=align(a,L);wm=[float(np.mean(w[4])) for w in W];lo=int(np.argmin(wm));ext=len(a)/SR-W[-1][3]+W[0][2]
        q=np.mean(wm)+.35*wm[lo]-.2*max(0,ext-.8);R.append(f'{n}: q{q:.2f} conf{np.mean(wm):.2f} min{wm[lo]:.2f}({W[lo][1]}) {len(a)/SR:.1f}s')
        if force.get(k)==n or (k not in force and (best is None or q>best[0])):best=(q,n,a,W)
    print(k,'->',best[1],R);_,_,a,W=best
    # recorte: principio, final y pausas largas
    seg=[];x0=max(0,W[0][2]-.06);sh=x0;Z=[]
    for q,w in enumerate(W):
        Z.append([w[0],w[1],w[2]-sh,w[3]-sh])
        if q+1<len(W):
            g=W[q+1][2]-w[3]
            if g>GAP:c0=w[3]+GAP*.62;c1=W[q+1][2]-GAP*.38;seg.append((x0,c0));x0=c1;sh+=c1-c0
    seg.append((x0,min(len(a)/SR,W[-1][3]+.24)));o=[]
    for u,v in seg:
        y=a[int(u*SR):int(v*SR)].copy();n=int(.012*SR);y[:n]*=np.linspace(0,1,n);y[-n:]*=np.linspace(1,0,n);o.append(y)
    y=np.concatenate(o);r=y[abs(y)>.01];y=np.tanh(y*(.16/np.sqrt((r**2).mean()))*.9)/.9;p=L[-1][4];out+=[y,np.zeros(int(p*SR))];T=t+(len(y)+int(p*SR))/SR;s=t
    for h,l in enumerate(L):
        w=[z for z in Z if z[0]==l[0]];nx=[z for z in Z if h+1<len(L) and z[0]==L[h+1][0]]
        e=t+(nx[0][2]-.05 if nx else 0) if nx else T
        TL.append(dict(id=l[0],s=round(s,3),e=round(e,3),w=[[z[1],round(t+z[2],3),round(t+z[3],3)] for z in w]));s=e
    t=T
assert [x['id'] for x in TL]==ids,'faltan tramos'
o=np.concatenate(out);sf.write('voz.wav',o/max(1,abs(o).max()/.95),SR);json.dump(TL,open('tl.json','w'),ensure_ascii=False);print('total',round(t,1))
