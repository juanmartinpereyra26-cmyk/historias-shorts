p='escenas.js';s=open(p).read()
if "env('cuar'" in s: s=s[:s.index('// === SUENO')]
sets=r'''// === SUENO
const cuarF=o=>G=>{G.background=new T.Color(o.w);const W=M({color:o.w}),Z=M({color:o.z});
 box(G,9,5.4,.2,W,0,2.6,-11);box(G,.2,5.4,14,W,-4.1,2.6,-6);box(G,.2,5.4,14,W,4.1,2.6,-6);box(G,9,.2,14,M({color:o.t}),0,5.2,-6);
 for(let i=0;i<11;i++)box(G,.34,5.2,.04,M({color:o.w2}),-3.7+i*.74,2.6,-10.88,{c:0});
 box(G,9,.3,.1,Z,0,.15,-10.84);for(let i=0;i<12;i++)box(G,.72,.1,14,M({color:i%2?o.p1:o.p2}),-4+i*.74,-.05,-6,{c:0});
 const al=cyl(G,1.7,1.7,.05,M({color:o.al}),0,.04,-6.8,32);const a2=cyl(G,1.1,1.1,.06,M({color:o.al2}),0,.05,-6.8,32);
 box(G,1.9,2,.1,M({color:'#fff4e0'}),-1.9,3,-10.82);box(G,1.62,1.72,.12,NF({color:o.v}),-1.9,3,-10.8,{c:0});
 const lu=cyl(G,.3,.3,.05,NF({color:o.lu}),-1.6,3.35,-10.7,28);lu.rotation.x=1.571;
 box(G,.08,1.7,.14,M({color:'#fff4e0'}),-1.9,3,-10.74);box(G,1.6,.08,.14,M({color:'#fff4e0'}),-1.9,3,-10.74);
 for(const x of[-3.05,-.75])box(G,.5,2.4,.16,M({color:o.co}),x,2.95,-10.7);
 box(G,2.1,.5,2.7,M({color:'#8a5632'}),2.7,.35,-9.3);box(G,2,.35,2.6,M({color:'#fff6ea'}),2.7,.75,-9.3);box(G,2.06,.38,1.6,M({color:o.b}),2.7,.8,-8.75);box(G,2.06,.4,.3,M({color:'#ffffff'}),2.7,.81,-9.6);
 box(G,2.2,1.5,.18,M({color:'#744626'}),2.7,.9,-10.7);const al1=mt(G,2.7,1.05,-10.2,[.75,.24,.36],'#ffffff');
 for(const[x,y,c,d]of[[.55,3.4,'#e8443c','#ffd23f'],[1.55,3.1,'#2a6ad8','#ffffff'],[2.6,3.5,'#2f9a5a','#ffe680'],[3.5,2.9,'#8a4ad0','#ffb0d0']]){box(G,.76,1.02,.05,M({color:c}),x,y,-10.8,{c:0});const q=cyl(G,.22,.22,.04,M({color:d}),x,y+.1,-10.75,20);q.rotation.x=1.571;box(G,.5,.1,.04,M({color:d}),x,y-.34,-10.75,{c:0})}
 box(G,1.5,.12,.8,M({color:'#9a6238'}),-2.9,1.15,-9.4);for(const x of[-3.5,-2.3])box(G,.12,1.1,.7,M({color:'#7a4a28'}),x,.55,-9.4);
 box(G,.7,.42,.3,M({color:'#d8583c'}),-3.1,1.42,-9.5);const di=cyl(G,.13,.13,.05,NF({color:'#ffe9a8'}),-3.2,1.44,-9.32,20);di.rotation.x=1.571;
 cyl(G,.05,.05,.4,M({color:'#c8b088'}),-2.4,1.4,-9.4,10);cyl(G,.16,.3,.32,NF({color:o.la}),-2.4,1.72,-9.4,18);
 G.add(new T.HemisphereLight(o.h1,o.h2,o.hi));light(G,o.lc,o.li,[-3,6,0],[0,.6,-8],8);pt(G,o.pc,o.pi,-2.3,2,-8.6,7);if(o.fx)o.fx(G)};
env('cuar','#1c2250',[12,30],cuarF({w:'#46509a',w2:'#4e5aa8',z:'#2c3470',t:'#3a4488',p1:'#6a4a5a',p2:'#745264',al:'#7a3a72',al2:'#a85a90',v:'#14205c',lu:'#fff8d0',co:'#7a3a8a',b:'#3a78d8',la:'#ffe08a',h1:'#a8b4ff',h2:'#3a2c5c',hi:1.05,lc:'#b8c8ff',li:1.1,pc:'#ffb860',pi:9}));
env('cuad','#ffe0b0',[16,40],cuarF({w:'#ffd48a',w2:'#ffdc9e',z:'#fff',t:'#fff0d8',p1:'#c88a54',p2:'#d49660',al:'#e85a4a',al2:'#ffb84a',v:'#8adcff',lu:'#ffffff',co:'#3aa890',b:'#3a88e8',la:'#fff0c0',h1:'#fff6e4',h2:'#a87a6a',hi:1.25,lc:'#fff0c8',li:1.8,pc:'#ffe0a0',pi:4}));
env('labo','#c8ece4',[16,40],G=>{G.background=new T.Color('#c4ece4');const W=M({color:'#c4ece4'});box(G,10,5.4,.2,W,0,2.6,-11);box(G,.2,5.4,14,W,-4.2,2.6,-6);box(G,.2,5.4,14,W,4.2,2.6,-6);box(G,10,.2,14,M({color:'#f4fffc'}),0,5.2,-6);
 box(G,10,1.5,.06,M({color:'#5ab8a8'}),0,.75,-10.86,{c:0});for(let i=0;i<9;i++)for(let j=0;j<8;j++)box(G,.98,.08,.98,M({color:(i+j)%2?'#e8f4f0':'#a8d4cc'}),-4+i,-.04,-10.5+j,{c:0});
 box(G,3,1.9,.12,M({color:'#7a5232'}),-1.7,3.05,-10.84);box(G,2.76,1.66,.14,M({color:'#24584a'}),-1.7,3.05,-10.8,{c:0});for(let i=0;i<4;i++)box(G,1+R(i)*1.2,.07,.03,NF({color:'#e8fff4'}),-1.9+R(i+4)*.4,3.6-i*.36,-10.7,{c:0});
 box(G,1.5,2.5,.7,M({color:'#ffffff'}),2.9,1.25,-10.4);box(G,1.2,.9,.5,M({color:'#4a5a78'}),2.9,3,-10.4);box(G,1.02,.7,.06,NF({color:'#0e3a34'}),2.9,3,-10.12,{c:0});
 const on=[];for(let i=0;i<11;i++)on.push(box(G,.07,.1,.04,NF({color:'#5affa0'}),2.46+i*.088,3,-10.06,{c:0}));an(on[0],t=>on.forEach((b,i)=>{b.position.y=3+Math.sin(t*7+i*1.1)*.2*(i%4==1?1.3:.5)}));
 for(let i=0;i<4;i++)cyl(G,.11,.14,.36,M({color:['#ff6a8a','#ffd23f','#4ab0ff','#8ae05a'][i]}),2.4+i*.33,2.7-.02,-10,14);
 G.add(new T.HemisphereLight('#ffffff','#6a9a94',1.3));light(G,'#fff8e8',1.8,[3,7,1],[0,.6,-8],8)});
const ojer=k=>c=>{HATS.none&&HATS.none(c);for(const e of[-1,1]){const x=e*36;g.beginPath();g.arc(x,4,31,.5,2.64);g.quadraticCurveTo(x,44+k*5,x+27,19);g.fillStyle='rgba(96,44,104,'+(.46+k*.09)+')';g.fill()}};
HATS.oj1=ojer(1);HATS.oj2=ojer(3);
HATS.lentes=c=>{HATS.none&&HATS.none(c);for(const e of[-1,1]){g.beginPath();g.arc(e*36,4,29,0,7);g.lineWidth=9;g.strokeStyle=INK;g.stroke()}g.beginPath();g.moveTo(-8,2);g.lineTo(8,2);g.stroke()};
const RDY={skin:'#f4c49a',hair:'#8a4f26',robe:'#ff5a3c',trim:'#fff',hat:'none'};
Object.assign(CH,{ra:RDY,rat:{...RDY,skin:'#ecc4a4',hat:'oj1'},raz:{...RDY,skin:'#dcc4b4',hat:'oj2'},rav:{...RDY,skin:'#e8bfa0',hair:'#d8d8e0',robe:'#4a6a9c',hat:'oj2'},b1:{skin:'#eab487',hair:'#2c2430',robe:'#2f9ae0',trim:'#ffe680',hat:'none'},b2:{skin:'#f8d0a8',hair:'#e8a83a',robe:'#3cb464',trim:'#fff',hat:'gorra'},doc:{skin:'#f0bd94',hair:'#5a4436',robe:'#ffffff',trim:'#5ab8e8',hat:'lentes'},do2:{skin:'#c88a5c',hair:'#241c24',robe:'#ffffff',trim:'#ff6a6a',hat:'none'}});
'''
s=s.rstrip('\n')+'\n'+sets
if "cuar:['#" not in s:
    s=s.replace("const GR={","const GR={cuar:['#a8b8ff','#120c3c',.22],cuad:['#fff0c0','#6a3a4a',.12],labo:['#f0fff8','#1c4a5a',.12],",1)
    s=s.replace("const MOOD={","const MOOD={cuar:['#c4ccff','#b0b8f4','#5a5cb0'],cuad:['#ffffff','#fff4e0','#b08a80'],labo:['#ffffff','#f0fffa','#7aa8a4'],",1)
open(p,'w').write(s)
