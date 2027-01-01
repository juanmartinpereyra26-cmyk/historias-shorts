import re
t=open('../triatlon2/mk.py').read().split('\n')
h=[l for l in t]
i=next(k for k,l in enumerate(h) if l.startswith('RO='));j=next(k for k,l in enumerate(h) if l.startswith('YE='))
h[i]="RO='piso bomba atómica olvidaste avión blanco silencio tímpanos arde ciudad vendado fantasma imposible cree nube siguió hormigón corre segunda peor'.split()"
h[j]="YE='tren otra sello cielo paracaídas mujer bebé madre trabajar resfrío jefe ventana escalera familia vivos pomada túnel primera salvó tsutomu yamaguchi noventa tres años mejor mañana'.split()"
a=next(k for k,l in enumerate(h) if l.startswith('const SH=['));b=next(k for k,l in enumerate(h) if k>a and l.startswith('];'))
SH=open('shots.js').read().rstrip('\n').split('\n')
open('mk.py','w').write('\n'.join(h[:a]+open('ayuda.js').read().rstrip('\n').split('\n')+['const SH=[']+SH+h[b:]))
