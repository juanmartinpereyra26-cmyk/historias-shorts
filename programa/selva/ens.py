import re
t=open('../triatlon2/mk.py').read().split('\n')
h=[l for l in t]
i=next(k for k,l in enumerate(h) if l.startswith('RO='));j=next(k for k,l in enumerate(h) if l.startswith('YE='))
h[i]="RO='selva pum hueso roto gritas nadie lógico río noche gusanos brazo comiendo arrastras cayendo pedazos'.split()"
h[j]="YE='cielo asiento ventanilla vida caramelos caminar truco agua arroyo gente once días voces personas salvaste juliane koepcke diecisiete ella director cine mismo pasillo'.split()"
a=next(k for k,l in enumerate(h) if l.startswith('const SH=['));b=next(k for k,l in enumerate(h) if k>a and l.startswith('];'))
SH=open('shots.js').read().rstrip('\n').split('\n')
open('mk.py','w').write('\n'.join(h[:a]+open('ayuda.js').read().rstrip('\n').split('\n')+['const SH=[']+SH+h[b:]))
