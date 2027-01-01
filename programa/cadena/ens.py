import re
h=open('../triatlon2/mk.py').read().split('\n')
i=next(k for k,l in enumerate(h) if l.startswith('RO='));j=next(k for k,l in enumerate(h) if l.startswith('YE='))
h[i]="RO='suelo duermes falta obedecer gritan avancen lucas equivocado madres barro luz general apellido hijo misiles alarma error grita orden once'.split()"
h[j]="YE='ejército cinco niveles dieciocho madre mano uno dos tres cuatro soldado botas casco ríe sargento nueve nombre volver capitán cien voz cartas coronel miles mapas café fichas medallas aviones país cadena razón quizás aquí chico'.split()"
a=next(k for k,l in enumerate(h) if l.startswith('const SH=['));b=next(k for k,l in enumerate(h) if k>a and l.startswith('];'))
SH=open('shots.js').read().rstrip('\n').split('\n')
W="SH.forEach(s=>{const f=s[3];s[3]=(t,d,p)=>{f(t,d,p);hudN(s[0],t)}});"
open('mk.py','w').write('\n'.join(h[:a]+open('ayuda.js').read().rstrip('\n').split('\n')+['const SH=[']+SH+[h[b],W]+h[b+1:]))
