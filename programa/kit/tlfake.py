# tiempos falsos para probar dibujos antes de tener la voz
import sys,json;sys.path.insert(0,'.')
from guion import G
t=0;o=[]
for l in G:
    s=t;w=[];t+=.05
    for x in l[2].split():
        d=.09+.055*len(x);w.append([x,round(t,3),round(t+d,3)]);t+=d+(.3 if x[-1] in '.!?,' else .03)
    t+=.1;o.append(dict(id=l[0],s=round(s,3),e=round(t,3),w=w))
json.dump(o,open('tl.json','w'),ensure_ascii=False);print(round(t,1))
