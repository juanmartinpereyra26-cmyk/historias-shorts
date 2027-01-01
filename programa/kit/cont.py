# continua una toma real de Corea (misma voz y misma forma de contar). uso: cont.py carpeta tomas pasajes...
from q import *;import soundfile as sf,sys
from cola import G_,say,B
d,n,P=sys.argv[1],int(sys.argv[2]),sys.argv[3:]
C=[('abuela-sangre_0','¿Quieres visitar a tu abuela en otra provincia? ¡Necesitas un permiso! ¿Y tu trabajo? Puede depender... de lo que hizo tu bisabuelo.')]
G=G_(d);ids=[l[0] for l in G];m=load(False,False);SR=m.tts_model.sample_rate
for t in range(n):
    for k in P:
        f=B+f'{d}/pasC/{k}_{t}.wav'
        if os.path.exists(f):continue
        a,b=[ids.index(x) for x in k.split('-')];X=' '.join(say(l[2],l[3]) for l in G[a:b+1]).replace('Navy SEAL','Neivi Sil').replace('troodon','trodón').replace('Ironman','Áironman').replace('Down','Daun').replace('Chris','Cris');torch.manual_seed(7+t*53);t0=time.time();r,x=C[0]
        w=m.generate(text=X,prompt_wav_path=B+f'corea/pas/{r}.wav',prompt_text=x,reference_wav_path=B+'papa/m_2_grave_misterio.wav',cfg_value=float(os.environ.get('CFG','2.0')),inference_timesteps=int(os.environ.get('PASOS','8')));sf.write(f+'.tmp.wav',w,SR);os.rename(f+'.tmp.wav',f);print(k,t,round(len(w)/SR,1),round(time.time()-t0),flush=True)
