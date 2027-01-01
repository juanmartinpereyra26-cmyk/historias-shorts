import re,json
src=open('guion.py').read();g={}
exec(src,g);T=g['T'];t=.1;o=[]
for id,x in [(a[0],a[1]) for a in T]:
    ws=x.split();s=t;w=[]
    for k in ws: w.append([k,round(t,2),round(t+.34,2)]);t+=.37
    o.append(dict(id=id,s=round(s,2),e=round(t,2),w=w));t+=.2
json.dump(o,open('tl.json','w'),ensure_ascii=False);print(len(o),t)
# voz de mentira (ruido bajito) para probar sonido y dibujo; no pisa una voz real. NUNCA renderizar el final con esto.
import os,wave,json as _j,numpy as np
if not os.path.exists('voz.wav'):
    n=int((_j.load(open('tl.json'))[-1]['e']+.6)*48000);w=wave.open('voz.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(48000)
    w.writeframes((np.random.randn(n)*300).astype('<i2').tobytes());w.close()
