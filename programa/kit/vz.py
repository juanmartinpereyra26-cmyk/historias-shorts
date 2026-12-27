import sys;V=sys.argv[1];W=int(sys.argv[2]);NT=int(sys.argv[3]) if len(sys.argv)>3 else 2;sys.argv=['x','[]','2']
import torch,soundfile as sf,time
exec(open('gen.py').read().split("if __name__")[0])
sys.path.insert(0,'../'+V);from guion import G
L={}
for _,b,c,s,_p in G:
    for k,v in (s or {}).items():c=c.replace(k,v)
    L[b]=c
m=load();m.prepare_conditionals('../papa/m_2_grave_misterio.wav',exaggeration=.85);print('listo',flush=True)
for i,(k,n) in enumerate([(k,n) for n in range(NT) for k in L]):
    if i%2!=W:continue
    torch.manual_seed(40+n);t=time.time();a=m.generate(L[k],'es',exaggeration=(.95,1.1,1.0)[n],cfg_weight=(.4,.35,.35)[n])[0].numpy()
    sf.write(f'h/{k}_{n}.wav',a,m.sr);print('OK',k,n,round(len(a)/m.sr,1),round(time.time()-t),flush=True)
print('FIN',flush=True)
