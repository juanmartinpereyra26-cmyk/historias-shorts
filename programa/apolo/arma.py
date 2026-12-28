import re,os
c=open('../corea/escenas.js').read().split('\n')
ok=('HATS.gorra','function bl','function el','const DI','HATS.none','function estre','const vent','const fono','const mano','const papelito','const cruz','const silu')
n=open('../napo/arma.py').read();m2=n[n.index('# --- cuerpo'):]
mej=open('../napo/mejoras.js').read().replace("const GR={","const GR={cabi:['#ffe9c8','#3a5070',.16],cabo:['#ff5a48','#18306a',.2],luni:['#ffe0b0','#2c4470',.18],frio:['#a8d8ff','#183a78',.2],espa:['#fff0d8','#2a3a80',.16],espb:['#ffb080','#2a2a70',.18],lejo:['#fff0d8','#2a3a80',.14],fueg:['#ff9a4a','#6a1c2c',.2],ctrl:['#fff0d8','#24507a',.16],mar:['#fff4d8','#3a8ac8',.14],").replace("new Set(['napo','s1','s2','ale','lib'])","new Set([])").replace("sol:['s1','s2'],rey:['zar','brit','jose','r1','r2','r3'],ofi:['ale','lib'],","").replace("civ:['vos','vosb']","civ:['vos']")
nv=open('nuevo.js').read();i=nv.index('const NOCHE=')
open('escenas.js','w').write('\n'.join(l for l in c if l.startswith(ok))+'\n'+nv.replace('const NOCHE=','const AZN=0,NOCHE=')) # AZN: marca donde entra mejoras
open('mejoras.js','w').write(mej)
exec(m2.replace("f[j:])","f[j:]+open('extra2.js').read())"))
