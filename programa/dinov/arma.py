import re,os
c=open('../corea/escenas.js').read().split('\n')
ok=('HATS.gorra','const DI','HATS.none','const papelito','const fono')
n=open('../napo/arma.py').read();m2=n[n.index('# --- cuerpo'):]
mej=open('../napo/mejoras.js').read().replace("const GR={","const GR={sel:['#fff0c0','#2a5a7a',.16],atar:['#ffb870','#5a1040',.3],noc:['#b8c8ff','#0a1040',.24],hielo:['#f0f6ff','#2a4a9a',.2],hoyd:['#fff0c8','#2a4a8a',.16],hoyn:['#c0c8ff','#1a1050',.24],ciud:['#fff0c0','#7a2a6a',.2],lab:['#ffdc98','#3a1a4a',.24],aula:['#fff0c8','#2a5a5a',.18],casad:['#ffe0a0','#5a2050',.24],mus:['#ffe6b0','#0a1650',.26],").replace("new Set(['napo','s1','s2','ale','lib'])","new Set([])")
d=open('../dino/dib.js').read()
# volumen: cada pieza dibujada lleva luz arriba y sombra abajo
d=d.replace("if(fill){g.fillStyle=fill;g.fill()}if(w)st(w)}","if(fill){g.fillStyle=fill;g.fill();vol(p,w)}if(w)st(w)}",1)
vol='''const vol=(p,w)=>{let a=1e9,b=-1e9,c=1e9,d=-1e9;for(const[x,y]of p){a=Math.min(a,x);b=Math.max(b,x);c=Math.min(c,y);d=Math.max(d,y)}if((b-a)*(d-c)<2600)return;const q=g.createLinearGradient(a+(b-a)*.2,c,a+(b-a)*.75,d);q.addColorStop(0,'rgba(255,252,215,.3)');q.addColorStop(.38,'rgba(255,250,220,0)');q.addColorStop(.6,'rgba(40,8,70,0)');q.addColorStop(1,'rgba(40,8,70,.36)');g.fillStyle=q;g.fill()};
const manch=(x0,y0,w,h,n,c,k=0)=>{g.fillStyle=c;for(let i=0;i<n;i++){g.beginPath();g.ellipse(x0+R(i+k)*w,y0+R(i+k+20)*h,7+R(i+k+5)*11,5+R(i+k+9)*8,R(i)*3,0,7);g.fill()}};
'''
def fn(s,name):
    i=s.index('function '+name+'(');j=s.find('\nfunction ',i+5);k=s.find('\n//',i+5);e=[x for x in(j,k) if x>0];return s[i:min(e) if e else len(s)]
rc=fn(d,'rexCara');rf=fn(d,'rexF');ra=fn(d,'rapt')
# tiranosaurio con manchas y panza
d=d.replace(rf,rf.replace("bl([[-74,-540]","manch(-140,-540,60,300,9,D);manch(84,-540,60,300,9,D,40);bl([[-74,-540]",1))
rf=fn(d,'rexF')
col=lambda s:s.replace('#7c9a45','#eef3fa').replace('#5d7a35','#b4c4dc').replace('#d9c98a','#fdf6e6').replace('#3a4a1e','#5a6a88')
gc=col(rc).replace('function rexCara','function rexCaraN')
gf=col(rf).replace('function rexF','function rexN').replace('rexCara(o)','rexCaraN(o);cresta(t)').replace("for(const q of[-1,1]){g.save();g.translate(q*132,-430)","plumon(t);for(const q of[-1,1]){g.save();g.translate(q*132,-430)")
tr=ra.replace('function rapt','function troo').replace("f?'#3f5f8f'","f?'#a8683a'").replace("f?'#2c4468'","f?'#7c4826'").replace("'#e07a3c'","'#2f9a9a'").replace("g.translate(128,-366);","g.translate(128,-366);g.scale(1.28,1.28);").replace("ojo(34,-24,27,.4,0,1,","ojo(30,-32,42,.4,0,0,")
open('escenas.js','w').write('\n'.join(l for l in c if l.startswith(ok))+'\n'+vol+d+'\n'+gc+'\n'+gf+'\n'+tr+'\n'+open('nuevo.js').read())
open('mejoras.js','w').write(mej)
exec(m2.replace("f[j:])","f[j:]+open('extra2.js').read())"))
