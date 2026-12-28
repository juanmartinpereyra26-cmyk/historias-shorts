import re,os
c=open('../corea/escenas.js').read().split('\n')
ok=('HATS.gorra','function bl','function el','const DI','HATS.none','function estre','const vent','const fono','const mano','const papelito','const cruz','const silu')
n=open('../napo/arma.py').read();m2=n[n.index('# --- cuerpo'):]
mej=open('../napo/mejoras.js').read().replace("const GR={","const GR={bahia:['#d4e4ff','#0a1a4a',.2],puerto:['#ffe6bc','#0a1a4a',.22],celda:['#fff2c8','#10303a',.2],galeria:['#fff0c4','#0e2440',.22],hoyo:['#8fb0ff','#04060e',.3],pasillo:['#ffd49a','#0e1a3a',.24],techo:['#e4eeff','#0a1a4a',.2],ofi:['#ffe2ac','#3a1a2a',.2],").replace("new Set(['napo','s1','s2','ale','lib'])","new Set([])").replace("sol:['s1','s2'],rey:['zar','brit','jose','r1','r2','r3'],ofi:['ale','lib'],","").replace("civ:['vos','vosb']","civ:['vos']")
nv=open('nuevo.js').read();i=nv.index('const NOCHE=')
open('escenas.js','w').write('\n'.join(l for l in c if l.startswith(ok))+'\n'+nv.replace('const NOCHE=','const AZN=0,NOCHE=')) # AZN: marca donde entra mejoras
open('mejoras.js','w').write(mej)
exec(m2.replace("f[j:])","f[j:]+open('extra2.js').read())"))
