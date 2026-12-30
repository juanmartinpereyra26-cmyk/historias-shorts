import re
t=open('../triatlon2/mk.py').read().split('\n')
h=[l for l in t]
i=next(k for k,l in enumerate(h) if l.startswith('RO='));j=next(k for k,l in enumerate(h) if l.startswith('YE='))
h[i]="RO='sin nunca arrancándote bajo cero vuelta baja abajo oscurecer nada quemó caes calor muchísimo arrancas trampa congelando quemas borrosa'.split()"
h[j]="YE='everest abrigo regla dos ocho paso once cien tú sigues cuatro cima foto sol ojos descansar cerebro mano guía cuerda noche vivo'.split()"
a=next(k for k,l in enumerate(h) if l.startswith('const SH=['));b=next(k for k,l in enumerate(h) if k>a and l.startswith('];'))
SH=open('shots.js').read().rstrip('\n').split('\n')
open('mk.py','w').write('\n'.join(h[:a]+open('ayuda.js').read().rstrip('\n').split('\n')+['const SH=[']+SH+h[b:]))
