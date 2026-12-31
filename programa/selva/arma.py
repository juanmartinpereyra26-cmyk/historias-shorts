import re,os
c=open('../corea/escenas.js').read().split('\n')
ok=('HATS.gorra','function bl','function el','const DI','HATS.none','function estre','const vent','const fono','const mano','const papelito','const cruz','const silu')
n=open('../napo/arma.py').read();m2=n[n.index('# --- cuerpo'):]
mej=open('../napo/mejoras.js').read().replace("const GR={","const GR={sdia:['#fff0c8','#a84a2a',.12],scar:['#fff0c8','#a84a2a',.12],smor:['#fff0c8','#a84a2a',.12],scam:['#fff0c8','#a84a2a',.12],snoc:['#c0d0ff','#0c1c60',.18],star:['#ffe0a0','#6a1c50',.16],sven:['#ffdca0','#6a3410',.18],sint:['#ffd090','#3a1038',.18],send:['#fff0d0','#2a6a9a',.12],carn:['#b8d0ff','#0c2060',.22],casc:['#f0faff','#1a60b0',.14],grie:['#f0faff','#1450a0',.16],cres:['#fff0d0','#2a5ab0',.16],cuer:['#ffe4c8','#3a5a9a',.18],torm:['#d8ecff','#2a4470',.22],tnoc:['#b8d0ff','#0c2060',.22],alba:['#ffd8b0','#6a4aa0',.1],cumb:['#ffd8b0','#6a4aa0',.1],lejo:['#fff0d8','#1c4aa8',.14],camp:['#fff0d0','#2a5ab0',.14],calb:['#ffd8b0','#6a4aa0',.1],sala:['#ffd8a0','#4a2440',.18],").replace("new Set(['napo','s1','s2','ale','lib'])","new Set([])").replace("sol:['s1','s2'],rey:['zar','brit','jose','r1','r2','r3'],ofi:['ale','lib'],","").replace("civ:['vos','vosb']","civ:['vos']")
nv=open('nuevo.js').read();i=nv.index('const NOCHE=')
open('escenas.js','w').write('\n'.join(l for l in c if l.startswith(ok))+'\n'+nv.replace('const NOCHE=','const AZN=0,NOCHE=')) # AZN: marca donde entra mejoras
open('mejoras.js','w').write(mej)
exec(m2.replace("f[j:])","f[j:]+open('extra2.js').read())"))
import subprocess;subprocess.run(['/usr/bin/python3','sets.py'],check=True)
