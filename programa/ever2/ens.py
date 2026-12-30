import re
t=open('../triatlon2/mk.py').read().split('\n')
h=[l for l in t]
i=next(k for k,l in enumerate(h) if l.startswith('RO='));j=next(k for k,l in enumerate(h) if l.startswith('YE='))
h[i]="RO='sin nunca estalla vomitas mal cascada mueven fondo costilla tosiendo tercio congelando peor mueren muriendo caes arrastrándote dedos'.split()"
h[j]="YE='everest semana cabeza tres cuatro edificios metro escalera aluminio ocho mil metros paso descansas pies oxígeno guía suerte cima bajar mitad piernas sentado rodillas vivo nueve kilos tú hasta'.split()"
a=next(k for k,l in enumerate(h) if l.startswith('const SH=['));b=next(k for k,l in enumerate(h) if k>a and l.startswith('];'))
SH=open('shots.js').read().rstrip('\n').split('\n')
open('mk.py','w').write('\n'.join(h[:a]+open('ayuda.js').read().rstrip('\n').split('\n')+['const SH=[']+SH+h[b:]))
