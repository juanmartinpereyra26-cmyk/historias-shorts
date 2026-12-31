import re
t=open('../triatlon2/mk.py').read().split('\n')
h=[l for l in t]
i=next(k for k,l in enumerate(h) if l.startswith('RO='));j=next(k for k,l in enumerate(h) if l.startswith('YE='))
h[i]="RO='cierres duermes pierdes náuseas olvidan pared respira alucinando gritos callas paraste olvidaste cobró quince karma cuidado'.split()"
h[j]="YE='ojos moneda amigos dormir feria ciencias fiesta cama llama médicos contar pinball once días récord mundial almohada catorce horas randy gardner diecisiete guinness aguantas'.split()"
a=next(k for k,l in enumerate(h) if l.startswith('const SH=['));b=next(k for k,l in enumerate(h) if k>a and l.startswith('];'))
SH=open('shots.js').read().rstrip('\n').split('\n')
open('mk.py','w').write('\n'.join(h[:a]+open('ayuda.js').read().rstrip('\n').split('\n')+['const SH=[']+SH+h[b:]))
