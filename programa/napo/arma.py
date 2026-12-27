import re,os
c=open('../corea/escenas.js').read().split('\n');e=open('../eiffel/escenas.js').read().split('\n')
ok=('HATS.gorra','function bl','function el','const DI','HATS.none','function estre','const vent','const fono','const mano','const papelito','const cruz','const silu')
o=[l for l in c if l.startswith(ok)]
i=next(k for k,l in enumerate(c) if l.startswith('const casa_'));j=next(k for k,l in enumerate(c) if l.startswith("env('casa'"));o+=c[i:j+1]
i=next(k for k,l in enumerate(e) if l.startswith('function torre('));j=next(k for k,l in enumerate(e) if l.startswith("env('par'"));o+=e[i:j+1]
open('escenas.js','w').write('\n'.join(o)+'\n'+open('nuevo.js').read())
# --- cuerpo mejorado: parte del motor comun con cambios solo para este video
s=open('../kit/A.js').read();i=s.find('function man(n,o={}){');m=s[i:s.find('\nfunction crown(',i)]
def ch(a,b,n=1):
    global m
    assert m.count(a)>=1,a
    m=m.replace(a,b) if n==0 else m.replace(a,b,n)
ch('function man(n,o={}){const c=CH[n],t=o.t||0,','man=function(n,o={}){const c=CH[n],t=o.t||0,FA=o.ph??fase(n)+(o.x||0),IN=E0(t/.26),HB=Math.exp(-t*7)*Math.sin(t*26),VA=o.m=="talk"||o.m=="yell"?AMP(T0):0,SW=Math.sin(t*2.3+FA)*5+(o.walk?Math.sin(t*11)*7:0),')
ch('tl=(o.tilt||0)','tl=(o.tilt||0)+Math.sin(t*1.9+FA)*.028+HB*.05+(o.walk?Math.sin(t*11)*.03:0)')
ch('hy=-292+sit+br*1.3','hy=-292+sit+br*1.3-VA*7-(o.walk?Math.abs(Math.sin(t*11))*7:0)')
ch("if(o.fat)g.scale(1+o.fat,1);","if(o.fat)g.scale(1+o.fat,1);g.scale(1-HB*.045+VA*.006,1+HB*.06+Math.sin(t*3.1+FA)*.006);")
ch('(o.ph||0)','FA',0)
ch("e=h||[s*78,by-34],","h0=h||[s*78,by-34],e=[L(s*72,h0[0],IN)+Math.sin(t*2.6+FA+s)*(h?5:3),L(by-20,h0[1],IN)+Math.cos(t*2.9+FA*2+s)*(h?6:3)-VA*(h?9:2)],")
ch("limb(sh,e,m,17,c.robe);","limb(sh,e,m,17,c.robe);{const P=u=>[(1-u)*(1-u)*sh[0]+2*u*(1-u)*m[0]+u*u*e[0],(1-u)*(1-u)*sh[1]+2*u*(1-u)*m[1]+u*u*e[1]];const p1=P(.7),p2=P(.84);g.lineCap='butt';g.beginPath();g.moveTo(...p1);g.lineTo(...p2);st(29);g.strokeStyle=c.trim;g.lineWidth=20;g.stroke();g.lineCap='round'}")
ch("B.quadraticCurveTo(70,by-70,78,by+36);B.quadraticCurveTo(0,by+58,-78,by+36);","B.quadraticCurveTo(70,by-70,78+SW,by+36);B.quadraticCurveTo(SW*1.5,by+58,-78+SW,by+36);")
ch("g.fillRect(-120,-300,240,330);g.restore();st(9,B);","if(TRAJE[n])TRAJE[n](c,by,top,lean);g.fillStyle=k;g.fillRect(-120,-300,240,330);g.fillStyle='rgba(20,5,35,.3)';g.beginPath();g.ellipse(lean+6,top+4,62,26,0,0,7);g.fill();g.restore();st(9,B);")
# luz de borde, cachetes
ch("g.fillStyle=q;g.fillRect(-99,-99,198,198);g.restore();st(9,HD);","g.fillStyle=q;g.fillRect(-99,-99,198,198);if(!c.dead){for(const s of[-1,1]){const w=g.createRadialGradient(s*46,24,2,s*46,24,22);w.addColorStop(0,'rgba(235,90,80,.42)');w.addColorStop(1,'rgba(235,90,80,0)');g.fillStyle=w;g.fillRect(s*46-24,0,48,48)}}g.strokeStyle='rgba(255,250,230,.5)';g.lineWidth=7;g.beginPath();g.arc(2,2,66,2.5,3.9);g.stroke();g.restore();st(9,HD);")
ch("g.beginPath();g.ellipse(x,y,7,11,0,0,7);g.fill()}else","g.beginPath();g.ellipse(x,y,8.5,13,0,0,7);g.fill();g.fillStyle='#fff';g.beginPath();g.arc(x-3,y-5,3.4,0,7);g.fill();g.fillStyle=INK}else")
ch("e=='wide'?6:8,0,7);g.fill();","e=='wide'?7.5:9,0,7);g.fill();g.fillStyle='#fff';g.beginPath();g.arc(x+lx*.7-3,y+ly*.7-3.5,2.8,0,7);g.fill();g.fillStyle=INK;")
ch("%1<.04;","%1<.05&&t>.3;")
# boca con la voz real
ch("const op=Math.abs(Math.sin(t*15)*Math.cos(t*4.3));g.ellipse(mx,my,m=='yell'?21:13,4+(m=='yell'?21:14)*op,0,0,7);g.fill();g.lineWidth=5;g.stroke()","const op=VA,yl=m=='yell',a=(yl?23:15)-op*3,h=4+(yl?22:15)*op,MP=new Path2D();MP.ellipse(mx,my,a,h,0,0,7);g.fill(MP);g.save();g.clip(MP);g.fillStyle='#e8606a';g.beginPath();g.ellipse(mx,my+h*.85,a*.7,h*.55,0,0,7);g.fill();if(yl){g.fillStyle='#fff';g.fillRect(mx-a,my-h-2,a*2,Math.min(8,h*.5)+2)}g.restore();g.lineWidth=5;g.stroke(MP)")
ch("const p=arm(s,s<0?o.l:o.r);","const p=arm(s,s<0?o.l:o.r);charret(s,top,lean,n);")
m=m.rstrip()+';\n'
import wave,numpy as np
env='const ENVO=[];'
if os.path.exists('voz.wav'):
    w=wave.open('voz.wav');sr=w.getframerate();x=np.frombuffer(w.readframes(-1),'<i2').astype(float);h=sr//60
    r=np.sqrt(np.convolve(x*x,np.ones(h*2)/(h*2),'same'))[::h];r=np.clip(r/np.percentile(r,93),0,1)**.7
    env='const ENVO=['+','.join(f'{v:.2f}'.lstrip('0') or '0' for v in r)+'];'
f=open('escenas.js').read();j=f.index('const AZN=')
open('escenas.js','w').write(f[:j]+env+'\n'+open('mejoras.js').read()+m+f[j:])
