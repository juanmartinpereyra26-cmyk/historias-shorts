import soundfile as sf,numpy as np,json,re
from scipy.signal import butter,sosfilt
from kokoro_onnx import Kokoro
v=np.load('k/voices-v1.0.bin');st=.6*v['em_alex']+.4*v['am_fenrir'];K=Kokoro('k/kokoro-v1.0.onnx','k/voices-v1.0.bin')
# (id, [(hablado, subtitulo)], pausa)
L=[('hook',[('¿Por qué sentaron a un papa muerto en el banquillo?',0)],.3),
('odio',[('Roma, año ochocientos noventa y siete.','Roma, año 897.'),('El papa Esteban Sexto quiere condenar a Formoso, un papa anterior.','El papa Esteban VI quiere condenar a Formoso, un papa anterior.')],.12),
('problema',[('Pero hay un problema:',0),('Formoso lleva meses muerto.',0)],.25),
('tumba',[('¿Su solución?',0),('Sacarlo de la tumba.',0)],.25),
('trono',[('Lo visten de papa y lo sientan en un trono, delante de los obispos.',0)],.2),
('gritos',[('Esteban le grita preguntas al cadáver.',0),('Y como no contesta, un diácono tiene que responder por él.',0)],.2),
('cargos',[('Lo acusan de jurar en falso, y de llegar a papa sin derecho.',0)],.25),
('veredicto',[('¿El veredicto?',0),('¡Culpable!',0)],.3),
('dedos',[('Le cortan los tres dedos con los que bendecía,',0),('y tiran su cuerpo al río Tíber.',0)],.25),
('venganza',[('Muchos historiadores creen que fue una venganza política:',0),('Formoso había coronado a un emperador rival.',0)],.2),
('carcel',[('Pero Roma se indignó.',0),('Ese mismo año, a Esteban lo encerraron, y lo estrangularon en la cárcel.',0)],.35),
('rescate',[('¿Y Formoso?',0),('Rescataron su cuerpo del río, y lo enterraron con honores en San Pedro.',0)],.2),
('fin',[('Y la Iglesia lo dejó claro:',0),('nunca más se juzga a un muerto.',0)],.9)]
SR=24000
def fx(a):
    a=sosfilt(butter(2,85,'high',fs=SR,output='sos'),a);a=a+.35*sosfilt(butter(1,[2500,6500],'band',fs=SR,output='sos'),a)
    e=np.sqrt(np.maximum(sosfilt(butter(1,12,fs=SR,output='sos'),a*a),1e-8));return a*np.minimum(1,(.12/np.maximum(e,.12))**.45)
t=0;out=[];T=[]
for k,S,p in L:
    s0=t;W=[]
    for i,(x,c) in enumerate(S):
        a=fx(K.create(x,voice=st,speed=1.2,lang='es-419')[0]);nz=np.where(abs(a)>.01)[0];a=a[nz[0]:nz[-1]+900];a=a/abs(a).max()*.85
        d=len(a)/SR;w=(c or x).split();g=[len(re.sub(r'\W','',q))+1.6+(4 if q[-1] in ',:' else 0)+(17 if q.startswith('897') else 4 if q=='VI' else 0) for q in w];u=t
        for q,z in zip(w,g):W.append([q,round(u,3),round(u+z/sum(g)*d,3)]);u+=z/sum(g)*d
        out.append(a);t+=d
        q=p if i==len(S)-1 else .16;out.append(np.zeros(int(q*SR)));t+=q
    T.append(dict(id=k,s=round(s0,3),e=round(t,3),w=W))
sf.write('voz.wav',np.concatenate(out),SR);json.dump(T,open('tl.json','w'),ensure_ascii=False)
for x in T:print(x['id'],x['s'],round(x['e']-x['s'],2))
