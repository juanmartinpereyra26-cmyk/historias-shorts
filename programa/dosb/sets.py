p='escenas.js';s=open(p).read()
if "// === DOSB" in s: s=s[:s.index('// === DOSB')]
h=open('../hiro/nuevo.js').read().split('\n')
e=open('../hiro/extra2.js').read().split('\n')
sets='// === DOSB\n'+'\n'.join(h[0:3]+h[7:39])+'\n'+'\n'.join(l for l in e if l.startswith(('const ceniza','const viento_','const tabla')) and l.split('=')[0] not in s)+r'''
const vuela=(t,n,f,dir=1,s0=1)=>{for(let i=0;i<n;i++){const u=(t*(.75+R(i)*.7)+R(i+5))%1.15,x=dir>0?-250+u*(W+500):W+250-u*(W+500),y=250+R(i+8)*1250-Math.sin(u*3)*180;at(x,y,()=>f(i),u*(5+R(i+2)*8)*dir,(.35+R(i+4)*.75)*s0)}};
env('vagon','#7a5236',[12,36],G=>{const w=M({map:wood('#8a5a38')}),w2=M({map:wood('#5f3c26')}),sk=new T.MeshBasicMaterial({color:'#f0a468'}),hi=new T.MeshBasicMaterial({color:'#7a5a78'});
 box(G,8,.2,18,w2,0,-.1,-6);box(G,8,.2,18,M({color:'#d8c09a'}),0,4.5,-6);box(G,8,4.6,.2,w,0,2.2,-12);box(G,1.3,3,.1,w2,0,1.5,-11.85);box(G,.7,.9,.06,sk,0,2.2,-11.78,{c:0});
 for(const s of[-1,1]){box(G,.2,1.5,18,w,s*3,.7,-6);box(G,.2,1.1,18,w,s*3,4,-6);for(let i=0;i<6;i++){const z=-11.4+i*2.1;box(G,.24,2,.45,w2,s*3,2.4,z);box(G,.05,2,1.7,sk,s*3.15,2.4,z+1.05,{c:0});const m=box(G,.06,.8,1.6,hi,s*3.1,1.75,z+1.05,{c:0});an(m,t=>{m.position.y=1.7+Math.sin(t*3+i*2)*.14});
  box(G,1.3,.16,1.1,M({color:'#3f6a58'}),s*2.25,.75,z+1);box(G,1.3,1.5,.16,M({color:'#3f6a58'}),s*2.25,1.5,z+.5);box(G,1.3,.7,.9,w2,s*2.25,.35,z+1)}}
 for(let i=0;i<5;i++)for(const s of[-1,1]){const a=new T.Mesh(new T.TorusGeometry(.13,.03,6,14),M({color:'#f0e2c0'}));a.position.set(s*1.25,3.45,-10.5+i*2);G.add(a);box(G,.03,.9,.03,w2,s*1.25,4,-10.5+i*2,{c:0});an(a,t=>{a.rotation.z=Math.sin(t*4+i)*.35})}
 for(let i=0;i<3;i++)pt(G,'#ffd890',1.5,0,4,-10+i*3,6);G.add(new T.HemisphereLight('#ffe8c8','#6a4a50',1.25));light(G,'#ffc890',1.8,[4,5,1],[0,1,-7],8)});
let VB=0;
env('ofic','#e6d4ac',[14,44],G=>{const w=M({color:'#e6d4ac'}),o=M({map:wood('#6a4630')}),v=new T.MeshBasicMaterial({color:'#8cd0f4'}),mo=new T.MeshBasicMaterial({color:'#6aa27a'});
 box(G,10,.2,16,M({map:wood('#9a6a44')}),0,-.1,-5);box(G,10,.2,16,M({color:'#f4ead0'}),0,5.2,-5);for(const s of[-1,1])box(G,.2,5.4,16,w,s*4,2.6,-5);box(G,9,1.5,.2,w,0,.7,-11);box(G,9,1,.2,w,0,4.8,-11);for(const s of[-1,1])box(G,1.5,5,.2,w,s*3.6,2.6,-11);
 const V=box(G,6,3,.05,v,0,2.9,-11.3,{c:0});const a=new T.Color('#8cd0f4'),b=new T.Color('#ffffff'),c1=new T.Color('#6aa27a');for(const[x,r]of[[-2,1.5],[.4,1.2],[2.4,1.7]]){const q=new T.Mesh(new T.CircleGeometry(r,24),mo);q.position.set(x,1.3,-11.2);G.add(q)}an(V,()=>{v.color.copy(a).lerp(b,VB);mo.color.copy(c1).lerp(b,VB)});
 for(const x of[-2.9,-1,1,2.9])box(G,.14,3,.16,o,x,2.9,-10.95,{c:0});for(const y of[1.45,2.9,4.35])box(G,5.9,.14,.16,o,0,y,-10.95,{c:0});
 for(const x of[-2.6,2.6]){box(G,1.9,.14,1.1,o,x,1.1,-8.6);for(const e of[-.8,.8])box(G,.14,1.1,.9,o,x+e,.55,-8.6);box(G,.7,.06,.5,M({color:'#fffaf0'}),x,1.2,-8.6);box(G,.3,.34,.3,M({color:'#3a6aa8'}),x+.6,1.34,-8.7)}
 for(let i=0;i<3;i++){box(G,.5,1.1,.06,M({color:'#3f78b8'}),-3.85,2.6,-8+i*1.6,{c:0})}box(G,.9,2.7,1.2,M({color:'#6a7a6a'}),3.5,1.35,-10.2);
 const L=pt(G,'#ffffff',0,0,3,-9,30);an(V,()=>{L&&(L.intensity=VB*26)});G.add(new T.HemisphereLight('#fff6e0','#8a6a58',1.35));light(G,'#fff0d0',1.7,[3,7,1],[0,.6,-8],8)});
const horm=(G,c)=>M({map:tex(256,256,(x,w,h)=>{x.fillStyle=c;x.fillRect(0,0,w,h);for(let i=0;i<260;i++){x.fillStyle=`rgba(${R(i)>.5?'20,20,40':'255,255,255'},${.04+R(i+1)*.06})`;x.fillRect(R(i+2)*w,R(i+3)*h,4+R(i+4)*18,3+R(i+5)*8)}x.fillStyle='rgba(20,20,40,.25)';x.fillRect(0,0,w,4)},2,2)});
env('esca','#4a5068',[12,34],G=>{const c=horm(G,'#8c92a6'),d=horm(G,'#6c7288');box(G,9,.2,16,d,0,-.1,-5);box(G,9,8,.2,c,0,4,-11);for(const s of[-1,1])box(G,.3,8,16,c,s*3.3,4,-5);
 for(let i=0;i<11;i++)box(G,2.9,.34,.62,d,1.7,.17+i*.34,-6.4-i*.42);for(let i=0;i<6;i++){const r=cyl(G,.04,.04,1.1,M({color:'#c04a3a'}),.28,.9+i*.6,-6.6-i*.75,8)}const b=box(G,.1,.1,5.6,M({color:'#c04a3a'}),.28,3,-8.4);b.rotation.x=.68;
 box(G,3.3,.5,7,c,-1.7,4.6,-8);box(G,1.4,2.1,.1,new T.MeshBasicMaterial({color:'#ffd9a0'}),-1.8,1.2,-10.85,{c:0});for(let i=0;i<40;i++){const s=.1+R(i)*.28,q=box(G,s*1.5,s,s,d,-3+R(i+1)*5.4,s/2,-5.4-R(i+2)*4.6);q.rotation.y=R(i)*6}
 pt(G,'#ffb870',12,-1.6,2,-9.6,9);G.add(new T.HemisphereLight('#c8d4ff','#4a4860',1.2));light(G,'#dfe6ff',1.5,[-3,7,1],[0,.6,-8],8)});
let TB=0;
env('tune','#1a1c30',[9,30],G=>{const c=horm(G,'#6a5c58');box(G,8,.2,20,M({map:suelo('#6a5548','#54443c',4,8)}),0,-.1,-7);for(let k=0;k<7;k++)for(let i=0;i<11;i++){const a=i*Math.PI/10,q=box(G,1.05,.7+R(i+k)*.3,2.1,c,Math.cos(a)*3.3,.1+Math.sin(a)*4.1,-1-k*2);q.rotation.z=a+Math.PI/2}
 const m=new T.MeshBasicMaterial({color:'#ffd8a0'}),q=new T.Mesh(new T.CircleGeometry(3.2,32),m);q.position.set(0,.6,-14.6);G.add(q);const a=new T.Color('#ffc890'),b=new T.Color('#ffffff');an(q,()=>m.color.copy(a).lerp(b,TB));
 for(let k=0;k<3;k++){const o=M({map:wood('#7a5436')});for(const s of[-1,1])box(G,.25,3.6,.25,o,s*2.5,1.8,-5.4-k*2.8);box(G,5.4,.28,.28,o,0,3.6,-5.4-k*2.8)}
 pt(G,'#ffb860',16,1.9,2.7,-5.6,10);pt(G,'#ffb860',9,-1.9,2.7,-9,9);G.add(new T.HemisphereLight('#ffe0c0','#4a3a50',1.15));light(G,'#ffe0b0',1.3,[2,6,1],[0,.6,-7],8)});
HATS.corto=c=>{g.fillStyle=c.hair;g.beginPath();g.moveTo(-64,-8);g.quadraticCurveTo(-78,-98,-4,-102);g.quadraticCurveTo(78,-100,64,-8);g.quadraticCurveTo(58,-50,30,-60);g.quadraticCurveTo(-8,-44,-44,-58);g.quadraticCurveTo(-58,-44,-64,-8);g.fill();st(8);g.beginPath();g.moveTo(-30,-80);g.quadraticCurveTo(-6,-92,18,-88);g.strokeStyle='rgba(255,255,255,.3)';g.lineWidth=6;g.stroke()};
HATS.tizne=c=>{HATS.corto(c);for(const[x,y,a,b]of[[-40,30,16,9],[44,22,12,8],[30,44,10,6],[-22,-30,12,6]])el(x,y,a,b,'rgba(60,34,34,.42)',0);g.strokeStyle=INK;g.lineWidth=7;for(const[x,r]of[[-26,-.4],[2,0],[28,.4]]){g.beginPath();g.moveTo(x,-98);g.lineTo(x+r*40,-126);g.stroke()}};
HATS.vendas=c=>{g.fillStyle='#fffaf0';g.beginPath();g.moveTo(-66,-16);g.quadraticCurveTo(-78,-100,0,-104);g.quadraticCurveTo(78,-100,66,-16);g.quadraticCurveTo(0,-34,-66,-16);g.fill();st(8);for(const q of[.75,-.75]){g.save();g.translate(44,34);g.rotate(q);g.beginPath();g.rect(-17,-6,34,12);g.fillStyle='#fffaf0';g.fill();st(4);g.restore()}g.strokeStyle='#b9ab98';g.lineWidth=4;for(const[a,b,c2,d]of[[-64,-44,58,-78],[-50,-82,64,-46],[-66,-26,20,-98]]){g.beginPath();g.moveTo(a,b);g.quadraticCurveTo(0,(b+d)/2-12,c2,d);g.stroke()}g.fillStyle=c.hair;g.beginPath();g.moveTo(-18,-100);g.lineTo(-8,-128);g.lineTo(4,-104);g.lineTo(18,-124);g.lineTo(22,-98);g.fill();st(6)};
HATS.jefe=c=>{HATS.corto(c);for(const e of[-1,1]){g.beginPath();g.arc(e*34,4,27,0,7);g.lineWidth=8;g.strokeStyle='#3a2420';g.stroke()}g.beginPath();g.moveTo(-8,2);g.lineTo(8,2);g.stroke()};
HATS.viejo=c=>{g.fillStyle=c.hair;for(const e of[-1,1]){g.beginPath();g.ellipse(e*62,-22,17,32,e*.15,0,7);g.fill();st(7)}g.strokeStyle='rgba(120,70,50,.6)';g.lineWidth=5;for(const y of[-58,-44]){g.beginPath();g.moveTo(-26,y);g.quadraticCurveTo(0,y-8,26,y);g.stroke()}};
HATS.bebe=c=>{g.strokeStyle=INK;g.lineWidth=8;g.beginPath();g.arc(4,-98,12,1,6);g.stroke()};
const YA={skin:'#f3c49b',hair:'#241a1c',robe:'#1fa3b8',trim:'#ffd23f',hat:'corto'};
Object.assign(CH,{ya:YA,yq:{...YA,skin:'#e39a78',robe:'#3f7a86',trim:'#a88a4a',hat:'tizne'},yv:{...YA,skin:'#eaa888',hat:'vendas'},yo:{...YA,skin:'#eebd98',hair:'#f2f2f6',robe:'#4a6a9c',trim:'#fff',hat:'viejo'},hi:{skin:'#f8d2ac',hair:'#1c1618',robe:'#e0507a',trim:'#fff0d8',hat:'mono'},be:{skin:'#fad8b6',hair:'#241a1c',robe:'#ffd23f',trim:'#fff',hat:'bebe'},ma:{skin:'#eebf94',hair:'#b8b8c4',robe:'#7a5a9a',trim:'#f3e6d0',hat:'mono'},je:{skin:'#f0bd90',hair:'#3a3034',robe:'#3a3a4a',trim:'#e8433f',hat:'jefe'},of:{skin:'#eab487',hair:'#2c2430',robe:'#8a7a58',trim:'#fff',hat:'corto'}});
'''
s=s.rstrip('\n')+'\n'+sets
G=dict(calle="'#fff0c0','#3a5a8a',.16",colina="'#fff0c0','#3a5a8a',.16",colinb="'#ffb060','#5a1030',.3",colinc="'#e0c0b0','#1a1430',.22",cuarto="'#ffe6b0','#6a3a50',.18",ruina="'#ffc890','#2a1a40',.22",ruinad="'#ffe0a0','#5a3a6a',.2",vagon="'#ffd090','#5a2a40',.2",ofic="'#fff0c0','#6a4a3a',.14",esca="'#d0dcff','#1a1c48',.2",tune="'#ffd090','#1a1038',.24")
if "vagon:['#" not in s:
    s=s.replace("const GR={","const GR={"+''.join(f"{k}:[{v}]," for k,v in G.items()),1)
    s=s.replace("const MOOD={","const MOOD={"+''.join(f"{k}:[{v}]," for k,v in dict(calle="'#ffffff','#fff4d8','#a8a0a0'",cuarto="'#ffffff','#ffeccc','#b08a80'",ruina="'#f0d8d0','#e8c0a8','#6a5060'",ruinad="'#ffffff','#ffe8c8','#a88a80'",vagon="'#ffffff','#ffe4c0','#9a7068'",ofic="'#ffffff','#fff4e0','#b09080'",esca="'#e4eaff','#ccd4f4','#6a6c94'",tune="'#ffeed8','#f4d4b0','#6a5468'",colinb="'#ffe8d0','#ffc890','#8a4a50'").items()),1)
open(p,'w').write(s)
