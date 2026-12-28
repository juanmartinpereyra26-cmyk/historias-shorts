import re,os
c=open('../corea/escenas.js').read().split('\n')
ok=('HATS.gorra','function bl','function el','const DI','HATS.none','function estre','const vent','const fono','const mano','const papelito','const cruz','const silu')
n=open('../napo/arma.py').read();m2=n[n.index('# --- cuerpo'):]
mej=open('../napo/mejoras.js').read().replace("const GR={","const GR={via:['#fff0c0','#3a5a8a',.16],oscu:['#ffa060','#2a1030',.28],alba:['#ffd0a0','#3a2a48',.24],excav:['#fff0c0','#3a5a8a',.16],dorm:['#ffe6b0','#6a2a40',.18],int:['#ffb060','#3a1030',.26],lejos:['#fff0c0','#2a5a8a',.16],lejosn:['#ff9a50','#1a1030',.28],puerta:['#ffb060','#1a1038',.26],").replace("new Set(['napo','s1','s2','ale','lib'])","new Set([])").replace("sol:['s1','s2'],rey:['zar','brit','jose','r1','r2','r3'],ofi:['ale','lib'],","").replace("civ:['vos','vosb']","civ:['vos']")
nv=open('nuevo.js').read();i=nv.index('const NOCHE=')
open('escenas.js','w').write('\n'.join(l for l in c if l.startswith(ok))+'\n'+nv.replace('const NOCHE=','const AZN=0,NOCHE=')) # AZN: marca donde entra mejoras
open('mejoras.js','w').write(mej)
exec(m2.replace("f[j:])","f[j:]+open('extra2.js').read())"))
