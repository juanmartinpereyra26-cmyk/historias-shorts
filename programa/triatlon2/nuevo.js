// gorras de natacion, casco, pelo corto, pelo largo
HATS.nata=c=>{g.save();g.translate(0,-14);g.fillStyle=c.cap;g.beginPath();g.moveTo(-77,0);g.bezierCurveTo(-84,-46,-54,-90,0,-90);g.bezierCurveTo(54,-90,84,-46,77,0);g.quadraticCurveTo(0,-34,-77,0);g.fill();st(9);g.beginPath();g.moveTo(-6,-88);g.quadraticCurveTo(0,-50,0,-20);g.strokeStyle='rgba(0,0,0,.18)';g.lineWidth=6;g.stroke();for(const s of[-1,1])el(s*27,-38,25,17,'#2a3a6c',8);for(const s of[-1,1])el(s*27-7,-43,8,5,'rgba(255,255,255,.75)');g.beginPath();g.moveTo(-6,-38);g.lineTo(6,-38);st(8);g.restore()};
HATS.casc=c=>{g.save();g.translate(0,-14);g.fillStyle=c.cap;g.beginPath();g.moveTo(-86,-18);g.bezierCurveTo(-92,-80,-52,-116,0,-116);g.bezierCurveTo(52,-116,92,-80,86,-18);g.quadraticCurveTo(0,-46,-86,-18);g.fill();st(9);for(const x of[-44,0,44]){g.beginPath();g.ellipse(x,-72,11,28,x*.006,0,7);g.fillStyle='#20243c';g.fill();st(5)}for(const s of[-1,1]){g.beginPath();g.moveTo(s*80,-14);g.quadraticCurveTo(s*74,52,s*26,80);g.strokeStyle='#20243c';g.lineWidth=8;g.stroke()}g.restore()};
HATS.crew=c=>{g.save();g.translate(0,-14);g.fillStyle=c.hair;g.beginPath();g.moveTo(-76,6);g.bezierCurveTo(-90,-50,-56,-98,4,-96);g.bezierCurveTo(60,-96,90,-48,76,6);g.quadraticCurveTo(70,-20,56,-38);g.quadraticCurveTo(20,-30,-10,-46);g.quadraticCurveTo(-40,-34,-58,-30);g.quadraticCurveTo(-70,-14,-76,6);g.fill();st(9);g.restore()};
HATS.lar=c=>{g.save();g.translate(0,-14);g.fillStyle=c.hair;for(const s of[-1,1]){g.beginPath();g.moveTo(s*60,-50);g.bezierCurveTo(s*108,-10,s*104,60,s*88,100);g.quadraticCurveTo(s*66,84,s*66,40);g.quadraticCurveTo(s*74,0,s*60,-50);g.fill();st(8)}g.restore();HATS.gorr2(c)};
HATS.gorr2=c=>{g.save();g.translate(0,-14);g.fillStyle='#fffaf0';g.beginPath();g.moveTo(-72,-22);g.quadraticCurveTo(-74,-104,0,-106);g.quadraticCurveTo(74,-104,72,-22);g.closePath();g.fill();st(9);g.fillStyle=c.cap;g.beginPath();g.moveTo(-70,-34);g.quadraticCurveTo(0,-60,70,-34);g.quadraticCurveTo(74,-14,60,-8);g.quadraticCurveTo(0,-30,-60,-8);g.quadraticCurveTo(-74,-14,-70,-34);g.fill();st(8);g.restore()};
const VO_={skin:'#f3c49b',hair:'#4a2d1c',robe:'#f3c49b',trim:'#ffd23f',hat:'gorra',cap:'#ffd23f',tri:'#2f7fe0',fr:'#ffd23f',num:'31'};
const CR_={skin:'#f3c8a4',hair:'#8a5a34',robe:'#f3c8a4',trim:'#ffffff',hat:'crew',cap:'#ffffff',tri:'#e8433f',fr:'#ffffff',num:'21'};
const NA=(skin,cap,tri,num)=>({skin,hair:'#3a2418',robe:skin,trim:cap,hat:'nata',cap,tri,fr:cap,num});
Object.assign(CH,{ve:VO_,vn:{...VO_,hat:'nata'},vc:{...VO_,hat:'casc'},cr:CR_,cc:{...CR_,hat:'casc'},n1:NA('#c98d5e','#e8433f','#20243c','7'),n2:NA('#f0bd94','#5fd07a','#5a3a9a','12'),n3:NA('#8a5638','#ff9a3c','#1f6a6a','40'),n4:NA('#eebd90','#ff7ab0','#2a2e48','55'),
 o1:{skin:'#eebd90',hair:'#5a3a20',robe:'#eebd90',trim:'#fffaf0',hat:'crew',cap:'#fff',tri:'#e0a03c',fr:'#fffaf0'},o2:{skin:'#c98d5e',hair:'#2a1a14',robe:'#c98d5e',trim:'#fffaf0',hat:'crew',cap:'#fff',tri:'#c8503c',fr:'#fffaf0'},o3:{skin:'#f3c49b',hair:'#c89a4c',robe:'#f3c49b',trim:'#fffaf0',hat:'crew',cap:'#fff',tri:'#3a8a5c',fr:'#fffaf0'},
 ju:{skin:'#f3c49b',hair:'#a8542c',robe:'#f3c49b',trim:'#fffaf0',hat:'lar',cap:'#e8433f',tri:'#f4f0e8',fr:'#e8433f',num:'39'},gi:{skin:'#eebd90',hair:'#5a3a20',robe:'#eebd90',trim:'#fffaf0',hat:'crew',cap:'#fff',tri:'#20243c',fr:'#5fd07a',num:'22'},ar:{skin:'#c98d5e',hair:'#2a1a14',robe:'#ff9a3c',trim:'#fffaf0',hat:'gorr2',cap:'#2f7fe0'}});
const NOCHE=0;
const NF=o=>new T.MeshBasicMaterial({fog:false,...o});
const mt=(G,x,y,z,s,c)=>{const m=new T.Mesh(new T.SphereGeometry(1,18,12),M({color:c}));m.position.set(x,y,z);m.scale.set(...s);m.castShadow=m.receiveShadow=true;G.add(m);return m};
const gente=(w,h,n=9)=>tex(w,h,(c,w,h)=>{c.fillStyle='#3a3060';c.fillRect(0,0,w,h);const q=h/n;for(let r=0;r<n;r++)for(let i=0;i<w/(q*.8);i++){const x=i*q*.8+R(r*31+i)*8,y=r*q+q*.36;c.fillStyle=['#e8e0d0','#e8503c','#ffd23f','#58b8f0','#5fd07a','#ff7ab0'][Math.floor(R(r*17+i*3)*6)];c.fillRect(x-q*.3,y+q*.2,q*.6,q*.6);c.fillStyle=['#e8b48a','#c98d5e','#f0c8a0'][i%3];c.beginPath();c.arc(x,y,q*.25,0,7);c.fill();c.fillStyle='#4a2d1c';c.beginPath();c.arc(x,y-q*.08,q*.25,3.2,6.2);c.fill()}},1,1);
const palma=(G,x,z,h=4,s=1)=>{const P=new T.Group();P.position.set(x,0,z);G.add(P);for(let i=0;i<6;i++)cyl(P,.12*s,.16*s,h/6+.03,M({color:i%2?'#9a6a40':'#845632'}),Math.sin(i*.35)*.35*s,h/12+i*h/6,0,10);for(let i=0;i<8;i++){const a=i*.785+x,m=mt(P,.33*s+Math.cos(a)*.85*s,h+.05-.16*(i%2),Math.sin(a)*.85*s,[1.05*s,.09,.27*s],i%2?'#3f9a4a':'#5cc05a');m.rotation.set(0,-a,-.38)}for(const e of[-1,1])mt(P,.33*s+e*.16,h-.16,.12,[.13,.13,.13],'#6a4028');return P};
const marea=(G,z0,n)=>{for(let i=0;i<n;i++){const m=new T.Mesh(new T.PlaneGeometry(46,.5,60,1),new T.MeshBasicMaterial({color:'#ffffff',transparent:true,opacity:.6,side:2}));m.rotation.x=-Math.PI/2;const b=m.geometry.attributes.position.array.slice();G.add(an(m,t=>{const u=(t*.16+i/n)%1,p=m.geometry.attributes.position;m.position.set(0,.04+.01*i,z0-(1-u)*13);m.material.opacity=.8*Math.sin(u*Math.PI);for(let k=0;k<p.count;k++)p.setY(k,b[k*3+1]*(1+.6*Math.sin(k*.9+i))+Math.sin(k*.35+i*2+t)*.32);p.needsUpdate=true}))}};
const boya3=(G,x,z,c,s=1,f=0)=>{const P=new T.Group();P.position.set(x,0,z);G.add(P);cyl(P,.12*s,.75*s,1.7*s,M({color:c,roughness:.4}),0,.75*s,0,4);cyl(P,.42*s,.56*s,.32*s,M({color:'#fffaf0'}),0,.8*s,0,4);an(P,t=>{P.position.y=Math.sin(t*2+f)*.1-.1;P.rotation.z=Math.sin(t*1.7+f)*.1});return P};
const sol=(G,x,y,z,r,c='#fff2b0')=>{const m=new T.Mesh(new T.CircleGeometry(r,40),NF({color:c}));m.position.set(x,y,z);G.add(m);const h=new T.Mesh(new T.CircleGeometry(r*1.7,40),NF({color:c,transparent:true,opacity:.28}));h.position.set(x,y,z-.1);G.add(h)};
// playa de largada, de dia
env('cost','#a8e0f0',[22,80],G=>{G.background=sky2('#2a8fe0','#7cd0f4','#fff0c8');sol(G,3.6,10,-44,2);nubes(G,6,9,-40,'#ffffff',.95);
 box(G,90,.2,14,M({map:suelo('#f0d49a','#e4c284')}),0,-.1,-3,{c:0});box(G,90,.1,60,M({color:'#1f9fc4',roughness:.3}),0,-.06,-40,{c:0});marea(G,-9.2,4);
 mt(G,-13,0,-46,[12,4.4,5],'#4a9a6c');mt(G,-3,0,-48,[9,2.8,5],'#5cae7a');mt(G,16,0,-46,[9,3.4,5],'#4a9a6c');
 boya3(G,-2.6,-17,'#ff7a2c',1,0);boya3(G,2.4,-24,'#ffd23f',1.1,2);palma(G,-3.7,-7.6,4.2);palma(G,4,-8.4,3.8);
 for(const s of[-1,1]){box(G,.08,2.6,.08,M({color:'#fffaf0'}),s*2.5,1.3,-8.6);const f=box(G,.06,1.7,.5,M({color:s<0?'#e8433f':'#ffd23f'}),s*2.5+.05,1.9,-8.4,{c:0});an(f,t=>f.rotation.y=Math.sin(t*3+s)*.35)}
 G.add(new T.HemisphereLight('#ffffff','#e8c890',1.55));light(G,'#fff0c8',2.7,[4,10,3],[0,0,-6],9)});
// mar abierto
env('mar','#8fd8ec',[14,60],G=>{G.background=sky2('#2a8fe0','#7cd0f4','#e8f8ff');sol(G,-3.4,9.6,-44,1.8);nubes(G,6,8,-40,'#ffffff',.95);
 box(G,90,.1,80,M({color:'#1a94bc',roughness:.25}),0,-.06,-30,{c:0});
 for(let i=0;i<46;i++){const m=new T.Mesh(new T.PlaneGeometry(1.1+R(i)*1.6,.09),new T.MeshBasicMaterial({color:i%3?'#8fe0f0':'#ffffff',transparent:true,opacity:.75}));m.rotation.x=-1.35;G.add(m);const x=(R(i+3)-.5)*17,z0=R(i+9)*24;an(m,t=>{const z=-26+((z0+t*2.2)%24);m.position.set(x+Math.sin(t+i)*.2,.03+Math.sin(t*2+i)*.02,z)})}
 mt(G,-12,0,-46,[12,3.6,5],'#4a9a6c');mt(G,14,0,-46,[10,3,5],'#5cae7a');boya3(G,1.9,-9.5,'#ff7a2c',1.15,0);boya3(G,-3.4,-15,'#ffd23f',1.1,1);boya3(G,3.6,-22,'#ff7a2c',1.1,3);
 G.add(new T.HemisphereLight('#ffffff','#3aa0c0',1.5));light(G,'#fff0c8',2.5,[-4,10,3],[0,0,-6],9)});
// ruta que avanza: o = colores
const ruta_=o=>G=>{G.background=sky2(...o.sky);sol(G,...o.sol);if(o.nub)nubes(G,6,9,-42,o.nub,.92);box(G,90,.2,70,M({map:suelo(...o.su)}),0,-.14,-28,{c:0});box(G,5.4,.1,70,M({map:suelo(...o.as)}),0,-.05,-28,{c:0});for(const s of[-1,1])box(G,.14,.04,70,M({color:'#fffaf0'}),s*2.5,.02,-28,{c:0});
 for(const[x,h,w,c]of o.mon)mt(G,x,0,-48,[w,h,4],c);
 const V=(m,z0,L_=48)=>an(m,t=>{m.position.z=-46+((z0+t*o.v)%L_)});
 for(let i=0;i<12;i++)V(box(G,.18,.03,1.9,M({color:'#ffd23f'}),0,.03,0,{c:0}),i*4);
 for(let i=0;i<14;i++){const s=i%2?1:-1,x=s*(3.7+R(i)*2.6);if(o.lava||i%3==1){const m=mt(G,x+s*.6,.12,0,[.9+R(i)*.7,.45+R(i+2)*.6,.8],o.roc[i%2]);V(m,i*3.43)}else V(palma(G,x,0,3.3+R(i+5)*1.4),i*3.43)}
 for(let i=0;i<8;i++)for(const s of[-1,1])V(box(G,.12,.8,.12,M({color:i%2?'#e8433f':'#fffaf0'}),s*2.9,.4,0),i*6+(s>0?3:0));
 G.add(new T.HemisphereLight(...o.h));light(G,o.l,2.6,[4,10,3],[0,0,-6],9)};
env('ruta','#b0e4f0',[22,64],ruta_({sky:['#2a8fe0','#86d4f4','#fff0c8'],sol:[-3.4,10,-44,1.9],nub:'#ffffff',su:['#7cc05a','#6cb04c'],as:['#5a6078','#525870'],mon:[[-13,6,11,'#5a9a8c'],[3,4,9,'#74b09a'],[17,7,11,'#5a9a8c']],roc:['#8a8a98','#747484'],v:16,h:['#ffffff','#90c078',1.5],l:'#fff0c8'}));
env('lava','#ffb070',[16,58],ruta_({sky:['#f0603c','#ffa04c','#ffe8a0'],sol:[0,8.4,-44,3.4,'#fff4b0'],su:['#4a3844','#3c2c38'],as:['#6a5a68','#62525f'],mon:[[-12,7,12,'#8a4048'],[14,5,11,'#a0504c']],roc:['#33262f','#48343c'],lava:1,v:5,h:['#ffe8c8','#a05040',1.4],l:'#ffd080'}));
// llegada: arco, vallas, publico. o = dia/noche
const meta_=o=>G=>{G.background=sky2(...o.sky);if(o.sol)sol(G,...o.sol);box(G,60,.2,50,M({map:suelo(...o.su)}),0,-.14,-20,{c:0});box(G,4.4,.12,50,M({color:o.alf}),0,-.05,-20,{c:0});for(const s of[-1,1])box(G,.16,.03,50,M({color:'#fffaf0'}),s*2,.03,-20,{c:0});
 for(let i=0;i<8;i++)for(let k=0;k<2;k++)box(G,.55,.02,.5,M({color:(i+k)%2?'#20243c':'#fffaf0'}),-1.925+i*.55,.03,-8.6-k*.5,{c:0});
 for(const s of[-1,1]){box(G,.62,4.7,.6,M({color:'#e8433f'}),s*2.35,2.35,-9.4);for(let k=0;k<4;k++)box(G,.64,.3,.62,M({color:'#fffaf0'}),s*2.35,.7+k*1.1,-9.39,{c:0})}
 const mx=tex(1024,220,(c,w,h)=>{c.fillStyle='#e8433f';c.fillRect(0,0,w,h);for(let i=0;i<32;i++){c.fillStyle=i%2?'#20243c':'#fffaf0';c.fillRect(i*32,0,32,22);c.fillStyle=i%2?'#fffaf0':'#20243c';c.fillRect(i*32,h-22,32,22)}c.fillStyle='#fffaf0';c.font='900 160px Poppins';c.textAlign='center';c.fillText('META',w/2,168)},1,1);
 box(G,5.4,1.2,.6,M({color:'#c83230'}),0,4.9,-9.4);const p=new T.Mesh(new T.PlaneGeometry(5.4,1.2),NF({map:mx}));p.position.set(0,4.9,-9.08);G.add(p);
 const mm=NF({map:gente(1024,400),color:o.pub,side:T.DoubleSide});for(const s of[-1,1])for(let r=0;r<2;r++){const m=new T.Mesh(new T.PlaneGeometry(16,2.6),mm);m.position.set(s*(3.4+r*1.3),1.15+r*1.5,-9);m.rotation.y=-s*1.3;G.add(m);an(m,t=>m.position.y=1.15+r*1.5+Math.abs(Math.sin(t*7+r+s))*.08)}
 for(const s of[-1,1])for(let i=0;i<7;i++)box(G,.08,.9,1.7,M({color:i%2?'#2f7fe0':'#ffd23f'}),s*2.72,.45,-1.5-i*1.8);
 if(o.noc)for(let i=0;i<22;i++){const b=new T.Mesh(new T.SphereGeometry(.09,8,8),NF({color:['#ffe8a0','#ff8a6a','#9adcff'][i%3]}));b.position.set(-4+i*.38,6.3-Math.sin(i/21*3.14)*.5,-9);G.add(b);an(b,t=>b.visible=Math.sin(t*5+i*1.7)>-.5)}
 G.add(new T.HemisphereLight(...o.h));light(G,...o.l,[-3,9,4],[0,0,-6],9);if(o.noc)for(const s of[-1,1])pt(G,'#ffd890',16,s*2,4,-7,10)};
env('meta','#b0e4f0',[22,60],meta_({sky:['#2a8fe0','#86d4f4','#fff0c8'],sol:[3.4,11,-44,1.8],su:['#e4c890','#d8b878'],alf:'#3a68b0',pub:'#ffffff',h:['#ffffff','#c0b090',1.5],l:['#fff0c8',2.5]}));
env('mnoc','#1a1c4c',[16,50],meta_({sky:['#0a0c30','#22246a','#6a3a98'],noc:1,su:['#3a3a5c','#32324e'],alf:'#2a4aa0',pub:'#a898d8',h:['#c8d0ff','#4a3a78',1.3],l:['#ffe8c0',2.3]}));
// cuarto de casa
env('casa','#5a4a78',[12,40],G=>{G.background=new T.Color('#e8b890');box(G,14,7,.2,M({color:'#f0c498'}),0,3,-10);box(G,14,.1,14,M({map:wood('#b07a48',5,2)}),0,-.05,-5,{c:0});box(G,14,.4,.12,M({color:'#fffaf0'}),0,.2,-9.86);
 box(G,2.6,2.3,.1,NF({color:'#8fd8f8'}),-1.9,3.1,-9.86,{c:0});for(const[x,y,w,h]of[[-1.9,4.3,2.9,.16],[-1.9,1.9,2.9,.16],[-3.25,3.1,.16,2.5],[-.55,3.1,.16,2.5],[-1.9,3.1,.1,2.4]])box(G,w,h,.16,M({color:'#fffaf0'}),x,y,-9.78);
 const pt_=tex(256,340,(c,w,h)=>{c.fillStyle='#e8433f';c.fillRect(0,0,w,h);c.fillStyle='#ffd23f';c.beginPath();c.arc(w/2,130,78,0,7);c.fill();c.fillStyle='#fffaf0';c.font='900 120px Poppins';c.textAlign='center';c.fillText('+1%',w/2,290)},1,1);const q=new T.Mesh(new T.PlaneGeometry(1.3,1.7),NF({map:pt_}));q.position.set(1.7,3.2,-9.85);G.add(q);
 box(G,3.8,.05,3.4,M({color:'#3a8ad0'}),0,.02,-5.2,{c:0});box(G,1.9,1,.8,M({color:'#c8584a'}),2.9,.5,-8.9);mt(G,2.5,1.15,-8.9,[.5,.3,.3],'#ffd23f');
 for(const e of[-1,1]){mt(G,-2.9+e*.34,.24,-7.4,[.24,.24,.24],'#3a4058')}cyl(G,.05,.05,.7,M({color:'#c8d0dc'}),-2.9,.24,-7.4,10).rotation.z=1.571;
 G.add(new T.HemisphereLight('#fff4e4','#a07858',1.4));light(G,'#ffe8c0',2.2,[-4,8,2],[0,0,-6],8)});
