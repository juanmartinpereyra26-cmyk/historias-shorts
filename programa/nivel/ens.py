import re
h=open('../triatlon2/mk.py').read().split('\n')
i=next(k for k,l in enumerate(h) if l.startswith('RO='));j=next(k for k,l in enumerate(h) if l.startswith('YE='))
h[i]="RO='cuidado ninguno salida enferma agua culpable rivales sicario miedo vuelven falla pagas militares jefe entierro escondido cercano cadena perpetua muertos presos'.split()"
h[j]="YE='dinero fácil moto cinco niveles diecisiete uno dos tres cuatro halcón teléfono come mil pesos saludan comandante hombres plaza ciudad casa camionetas oro madre mejor amigo capo ganaste premio elijan camino diferente cien veinte chico'.split()"
a=next(k for k,l in enumerate(h) if l.startswith('const SH=['));b=next(k for k,l in enumerate(h) if k>a and l.startswith('];'))
SH=open('shots.js').read().rstrip('\n').split('\n')
W="SH.forEach(s=>{const f=s[3];s[3]=(t,d,p)=>{f(t,d,p);hudN(s[0],t)}});"
open('mk.py','w').write('\n'.join(h[:a]+open('ayuda.js').read().rstrip('\n').split('\n')+['const SH=[']+SH+[h[b],W]+h[b+1:]))
