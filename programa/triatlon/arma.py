import re,os
c=open('../corea/escenas.js').read().split('\n')
ok=('HATS.gorra','function bl','function el','const DI','HATS.none','function estre','const vent','const fono','const mano','const papelito','const cruz','const silu')
n=open('../napo/arma.py').read();m2=n[n.index('# --- cuerpo'):]
mej=open('../napo/mejoras.js').read().replace("const GR={","const GR={cost:['#fff4d0','#2a7ab0',.1],mar:['#f0fcff','#1a6a9a',.12],ruta:['#fff4d0','#2a7a8a',.1],lava:['#ffd890','#a02a30',.18],meta:['#fff4d0','#3a5ab0',.1],mnoc:['#ffe8c0','#3a1a8a',.16],casa:['#fff0d0','#8a4a5a',.12],zoo:['#fff4d0','#2a8a8a',.12],vest:['#ffd8a0','#2a4a8a',.18],").replace("new Set(['napo','s1','s2','ale','lib'])","new Set([])").replace("sol:['s1','s2'],rey:['zar','brit','jose','r1','r2','r3'],ofi:['ale','lib'],","").replace("civ:['vos','vosb']","civ:['vos']")
nv=open('nuevo.js').read();i=nv.index('const NOCHE=')
open('escenas.js','w').write('\n'.join(l for l in c if l.startswith(ok))+'\n'+nv.replace('const NOCHE=','const AZN=0,NOCHE=')) # AZN: marca donde entra mejoras
open('mejoras.js','w').write(mej)
G_="g.fillStyle=c.skin;g.beginPath();g.arc(e[0],e[1],14,0,7);g.fill();st(6);return e"
exec(m2.replace("f[j:])","f[j:]+open('extra2.js').read())").replace("ch('function man(",'ch(%r,%r)\n'%(G_,'if(c.glo)guan(e[0],e[1],s,c.glo);else{'+G_.replace(';return e','')+'}return e')+"ch('function man(",1))
