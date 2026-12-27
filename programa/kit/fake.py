# tl.json de mentira, para revisar imagen antes de tener la voz
import sys,json;sys.path.insert(0,'.')
from guion import G
t=0;T=[]
for id,b,c,s,p in G:
    s0=t;w=[]
    for x in c.split():
        d=.1+.055*len(x)*(2 if x.strip('.,¡!¿?:').isdigit() and len(x)>4 else 1);w.append([x,round(t,3),round(t+d,3)]);t+=d+(.25 if x[-1] in'.!?:' else .1 if x[-1]==',' else .02)
    t+=p;T.append(dict(id=id,s=round(s0,3),e=round(t,3),w=w))
json.dump(T,open('tl.json','w'),ensure_ascii=False);print(round(t,1))
