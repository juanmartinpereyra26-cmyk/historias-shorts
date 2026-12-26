t=open('../papa/src.js').read().split('\n')
i=next(k for k,l in enumerate(t) if l.startswith('// planos:'));j=next(k for k,l in enumerate(t) if l.startswith('function deskFront'))
A='\n'.join(t[:i]);B='\n'.join(t[j:])
def R(s,a,b):
    assert s.count(a)==1,(s.count(a),a[:60]);return s.replace(a,b)
# personajes
A=R(A,"const CH={","""const CH={
 fran:{skin:'#f3cba9',hair:'#8a5a34',robe:'#f0ead8',trim:'#c9a24a',hat:'salacot',mus:1},
 vi1:{skin:'#eab88c',hair:'#231a1e',robe:'#8a5a3c',trim:'#5d3a26',hat:'non'},
 vi2:{skin:'#efc093',hair:'#231a1e',robe:'#3f7f74',trim:'#e0c070',hat:'non'},
 vi3:{skin:'#e6b083',hair:'#2a1d20',robe:'#4b5a8c',trim:'#d9a441',hat:'non'},
 vivo:{skin:'#f0bf97',hair:'#4a2a1c',robe:'#efe6d6',trim:'#c9b89a'},
 dif:{skin:'#a5ba94',hair:'#4b453f',robe:'#e6dfd0',trim:'#b8ab90',dead:1},
 doc:{skin:'#eebb92',hair:'#6a6168',robe:'#3a4a63',trim:'#c9a24a',beard:1,hat:'top'},
 wash:{skin:'#f3cba9',hair:'#ece7dd',robe:'#2c4a86',trim:'#e8c25a',hat:'wig'},
 vig:{skin:'#e5ae84',hair:'#33221f',robe:'#6a4b34',trim:'#caa04a',beard:1,hat:'cap'},
 dama:{skin:'#f4cda8',hair:'#8e3f24',robe:'#7b3f73',trim:'#e0b85a',hat:'bun'},
 sr:{skin:'#e3ab80',hair:'#2a1d1c',robe:'#444a58',trim:'#b34a3a',hat:'top'},""")
A=R(A," if(c.hat=='crown'",""" if(c.hat=='top'){g.beginPath();g.moveTo(-58,-52);g.lineTo(-62,-178);g.quadraticCurveTo(0,-198,62,-178);g.lineTo(58,-52);g.closePath();g.fillStyle='#2b2530';g.fill();st(8);g.fillStyle=c.trim;g.fillRect(-57,-86,114,24);g.lineWidth=5;g.strokeRect(-57,-86,114,24);g.beginPath();g.ellipse(0,-52,98,17,0,0,7);g.fillStyle='#2b2530';g.fill();st(8)}
 if(c.hat=='wig'){for(const s of[-1,1])for(let i=0;i<3;i++){g.beginPath();g.ellipse(s*(78-i*2),-8+i*30,25,18,0,0,7);g.fillStyle=c.hair;g.fill();st(7)}g.beginPath();g.moveTo(-80,-18);g.quadraticCurveTo(-82,-108,0,-108);g.quadraticCurveTo(82,-108,80,-18);g.quadraticCurveTo(46,-62,0,-52);g.quadraticCurveTo(-46,-62,-80,-18);g.fillStyle=c.hair;g.fill();st(8)}
 if(c.hat=='cap'){g.beginPath();g.moveTo(-76,-34);g.quadraticCurveTo(-86,-112,6,-108);g.quadraticCurveTo(90,-104,78,-34);g.closePath();g.fillStyle='#4c5a4a';g.fill();st(8);g.beginPath();g.ellipse(18,-34,82,14,.03,0,7);g.fillStyle='#39453a';g.fill();st(8)}
 if(c.hat=='bun'){g.beginPath();g.arc(0,-98,32,0,7);g.fillStyle=c.hair;g.fill();st(8);g.beginPath();g.ellipse(0,-70,46,12,0,0,7);g.fillStyle=c.trim;g.fill();st(6)}
 if(c.mus){g.fillStyle=c.hair;for(const s of[-1,1]){g.beginPath();g.moveTo(0+(o.lx||0)*6,16);g.quadraticCurveTo(s*26,8,s*44,30);g.quadraticCurveTo(s*22,34,0+(o.lx||0)*6,26);g.fill();st(5)}}
 if(c.hat=='non'){g.beginPath();g.moveTo(-112,-34);g.quadraticCurveTo(-50,-92,0,-158);g.quadraticCurveTo(50,-92,112,-34);g.quadraticCurveTo(0,-62,-112,-34);g.closePath();g.fillStyle='#ecd08c';g.fill();st(8);g.strokeStyle='rgba(120,80,30,.55)';g.lineWidth=4;for(const y of[.3,.52,.74]){g.beginPath();g.moveTo(-108*y,-158+118*y);g.quadraticCurveTo(0,-158+96*y,108*y,-158+118*y);g.stroke()}}
 if(c.hat=='salacot'){g.beginPath();g.moveTo(-74,-46);g.quadraticCurveTo(-76,-134,0,-138);g.quadraticCurveTo(76,-134,74,-46);g.closePath();g.fillStyle='#f7f0dd';g.fill();st(8);g.fillStyle=c.trim;g.beginPath();g.moveTo(-75,-64);g.quadraticCurveTo(0,-84,75,-64);g.lineTo(74,-46);g.quadraticCurveTo(0,-66,-74,-46);g.fill();st(5);g.beginPath();g.moveTo(-112,-24);g.quadraticCurveTo(-90,-52,0,-60);g.quadraticCurveTo(90,-52,112,-24);g.quadraticCurveTo(0,-44,-112,-24);g.closePath();g.fillStyle='#f7f0dd';g.fill();st(8);g.beginPath();g.arc(0,-142,10,0,7);g.fill();st(6)}
 if(c.hat=='crown'""")
# hinchado
A=R(A,"g.save();if(o.flip)g.scale(-1,1);","g.save();if(o.flip)g.scale(-1,1);if(o.fat)g.scale(1+o.fat,1);")
A=R(A,'window.QS||.667','window.QS||.85')
N=open('escenas.js').read();S=open('planos.js').read()
B=R(B,"function render(t0){let li","let T0=0,LN=null,SS=0;const wi=(l,w,n=0)=>{const q=w.toLowerCase();const k=l.w.filter(x=>x[0].toLowerCase().replace(/[^a-záéíóúñü0-9]/g,'')==q)[n];if(!k)throw Error('palabra '+l.id+' '+w);return k[1]},aw=(w,n=0)=>T0-wi(LN,w,n);\nfunction render(t0){T0=t0;let li")
B=R(B,"s[3](t,d,cl(t/d));","LN=l;s[3](t,d,cl(t/d));")
B=R(B,"window.init=async tl=>{TL=tl;","window.init=async tl=>{TL=tl;for(const s of SH){const l=tl.find(l=>l.id==s[0]);for(const k of[1,2])if(typeof s[k]=='string'){const[a,n]=s[k].split('#');s[k]=(wi(l,a,+n||0)-.04-l.s)/(l.e-l.s)}}")
B=R(B,"g.fillStyle='#fff';g.fillText(w[0],0,0);","g.fillStyle=KEY[w[0].toLowerCase().replace(/[^a-záéíóúñü0-9]/g,'')]||'#fff';g.fillText(w[0],0,0);")
B=R(B,"g.translate(540,1535);g.scale(.93+.07*a,.93+.07*a);font(800,104)","const pk=.8+.2*bk((t0-w[1])/.13);g.translate(540,1535);g.scale(pk,pk);font(800,118)")
KEYS="const Y='#ffd23f',RR='#ff5a55',KEY={papa:Y,tumba:Y,gritarle:RR,muerto:Y,formoso:Y,esteban:Y,juicio:RR,nada:Y,cadáver:Y,crimen:RR,peor:RR,mismo:Y,culpable:RR,tres:Y,dedos:RR,río:'#7fdcff',devolvió:'#7fdcff',milagros:Y,rabia:RR,cárcel:Y,estrangularon:RR,honores:Y,prohibió:RR,muertos:Y};"
open('src.js','w').write('\n'.join([A,KEYS,N,S,B]))
