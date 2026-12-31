import re
t=open('../triatlon2/mk.py').read().split('\n')
h=[l for l in t]
i=next(k for k,l in enumerate(h) if l.startswith('RO='));j=next(k for k,l in enumerate(h) if l.startswith('YE='))
h[i]="RO='sangre murciélago murciélagos orina tormenta arena nadie huella largo serpientes lagartijas otro país dudó sigues corriendo sol cocina sombra lengua hinchada sudas lloras tragas huellas tuyas círculos espejismo hay'.split()"
h[j]="YE='más carrera sahara quieto helicóptero templo nueve días carpas salvaste frontera mauro prosperi cuatro años volvió imagínate tú agua cabeza mamá abrazarla noche'.split()"
a=next(k for k,l in enumerate(h) if l.startswith('const SH=['));b=next(k for k,l in enumerate(h) if k>a and l.startswith('];'))
SH=open('shots.js').read().rstrip('\n').split('\n')
open('mk.py','w').write('\n'.join(h[:a]+open('ayuda.js').read().rstrip('\n').split('\n')+['const SH=[']+SH+h[b:]))
