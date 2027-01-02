import re
h=open('../triatlon2/mk.py').read().split('\n')
i=next(k for k,l in enumerate(h) if l.startswith('RO='));j=next(k for k,l in enumerate(h) if l.startswith('YE='))
h[i]="RO='mueres condenado peleas muerto morir catapultas apuntan imposible fuego matarlos gritos no silencio malísimo soldado trompeta'.split()"
h[j]="YE='barco espada emperador chiste regla estadio partido agua saludan perdonó abrazan sonríe trono poderoso máquina plata valor vivos perdona gladiadores vez amigo chistes'.split()"
a=next(k for k,l in enumerate(h) if l.startswith('const SH=['));b=next(k for k,l in enumerate(h) if k>a and l.startswith('];'))
SH=open('shots.js').read().rstrip('\n').split('\n')
W="SH.forEach(s=>{const f=s[3];s[3]=(t,d,p)=>{f(t,d,p);hudN(s[0],t)}});"
open('mk.py','w').write('\n'.join(h[:a]+open('ayuda.js').read().rstrip('\n').split('\n')+['const SH=[']+SH+[h[b],W]+h[b+1:]))
