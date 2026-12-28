import re,os
c=open('../corea/escenas.js').read().split('\n')
ok=('HATS.gorra','function bl','function el','const DI','HATS.none','function estre','const vent','const fono','const mano','const papelito','const cruz','const silu')
n=open('../napo/arma.py').read();m2=n[n.index('# --- cuerpo'):]
mej=open('../napo/mejoras.js').read().replace("const GR={","const GR={ring:['#fff0d8','#3a2a9a',.2],tokio:['#fff0d8','#9a2a3a',.18],corte:['#ffd890','#5a1040',.2],azot:['#ffd8b0','#5a2a7a',.18],zoo:['#fff4c8','#2a6a5a',.16],").replace("new Set(['napo','s1','s2','ale','lib'])","new Set([])").replace("sol:['s1','s2'],rey:['zar','brit','jose','r1','r2','r3'],ofi:['ale','lib'],","").replace("else if(s=='trono'||","else if(s=='corte'||s=='ring'||s=='tokio'||s=='trono'||").replace("if(s!='muelle')","if(s=='corte')").replace("civ:['vos','vosb']","civ:['vos']")
nv=open('nuevo.js').read();i=nv.index('const NOCHE=')
open('escenas.js','w').write('\n'.join(l for l in c if l.startswith(ok))+'\n'+nv.replace('const NOCHE=','const AZN=0,NOCHE=')) # AZN: marca donde entra mejoras
open('mejoras.js','w').write(mej)
exec(m2.replace("f[j:])","f[j:]+open('extra2.js').read())"))

s=open('escenas.js').read();i=s.index('man=function');h,m=s[:i],s[i:]
def r(a,b):
    global m
    assert m.count(a)==1,(m.count(a),a);m=m.replace(a,b)
r("if(!o.noleg)for(const s of[-1,1]){const fx=","if(!o.noleg&&c.bx)piernas(c,by,wk,t,o);else if(!o.noleg)for(const s of[-1,1]){const fx=")
r("h0=h||[s*78,by-34]","h0=h||(c.gl?[s*46,top+14]:[s*78,by-34])")
r("limb(sh,e,m,17,c.robe);","if(c.bx)return brazo(c,s,sh,e,top,o);limb(sh,e,m,17,c.robe);")
r("const B=new Path2D();","if(c.bx)torso(c,by,top,lean,SW);else{const B=new Path2D();")
r("g.restore();st(9,B);","g.restore();st(9,B)}")
open('escenas.js','w').write(h+m)
s=open('escenas.js').read();open('escenas.js','w').write("import {RoomEnvironment} from 'three/examples/jsm/environments/RoomEnvironment.js';\n"+s)
