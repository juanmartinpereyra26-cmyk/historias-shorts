// pelo cortisimo, vincha de toalla, gorra de guardian
HATS.rapa=c=>{g.save();g.translate(0,-14);g.fillStyle=c.hair;g.beginPath();g.moveTo(-75,4);g.bezierCurveTo(-82,-40,-54,-84,0,-85);g.bezierCurveTo(54,-84,82,-40,75,4);g.quadraticCurveTo(66,-20,56,-34);g.quadraticCurveTo(30,-46,0,-45);g.quadraticCurveTo(-30,-46,-56,-34);g.quadraticCurveTo(-66,-20,-75,4);g.fill();st(9);g.fillStyle='rgba(255,255,255,.1)';g.beginPath();g.ellipse(-24,-68,22,8,-.3,0,7);g.fill();g.restore()};
HATS.guar=c=>{g.save();g.translate(0,-14);g.fillStyle='#6a7a3a';g.beginPath();g.moveTo(-70,-30);g.quadraticCurveTo(-66,-120,0,-122);g.quadraticCurveTo(66,-120,70,-30);g.closePath();g.fill();st(9);el(0,-34,112,20,'#7c8e46',9);pq([[-68,-58],[68,-58],[68,-42],[-68,-42]],'#4a5628',5);el(0,-72,15,15,'#ffd23f',6);g.restore()};
const VO_={skin:'#f3c49b',hair:'#4a2d1c',robe:'#f3c49b',trim:'#fffaf0',hat:'gorra',glo:'#2f8fe0',sho:'#2fa7b8',fr:'#ffd23f'};
const TY_={skin:'#9a6240',hair:'#1c1620',robe:'#9a6240',trim:'#fffaf0',hat:'rapa',glo:'#e02a2e',sho:'#20222e',fr:'#f4f0e8',mu:1};
Object.assign(CH,{ve:VO_,ty:TY_,tz:{...TY_,robe:'#4a78c8',trim:'#ffffff',glo:0},fz:{skin:'#7a4c34',hair:'#1c1620',robe:'#7a4c34',trim:'#fffaf0',hat:'rapa',glo:'#c83a34',sho:'#e8eaf4',fr:'#3a6ad0',mu:1},do:{skin:'#8a5638',hair:'#1c1620',robe:'#8a5638',trim:'#fffaf0',hat:'rapa',glo:'#d8302e',sho:'#fbfaf4',fr:'#3a58c0',mu:1},dv:{skin:'#8a5638',hair:'#1c1620',robe:'#f4f0e6',trim:'#3a58c0',hat:'rapa'},ref:{skin:'#eebd90',hair:'#8a8078',robe:'#f4f8ff',trim:'#20222e',hat:'none'},gu:{skin:'#eebd90',hair:'#6a4428',robe:'#8a9a4a',trim:'#ffd23f',hat:'guar',mus:1}});
const NOCHE=0;
const NF=o=>new T.MeshBasicMaterial({fog:false,...o});
const mt=(G,x,y,z,s,c,ry=0)=>{const m=new T.Mesh(new T.SphereGeometry(1,18,12),M({color:c}));m.position.set(x,y,z);m.scale.set(...s);m.rotation.y=ry;m.castShadow=m.receiveShadow=true;G.add(m);return m};
const gente=(w,h,n=9)=>tex(w,h,(c,w,h)=>{c.fillStyle='#b98f62';c.fillRect(0,0,w,h);const q=h/n;for(let r=0;r<n;r++){c.fillStyle=r%2?'#a87e54':'#c09a6c';c.fillRect(0,r*q,w,q);for(let i=0;i<w/(q*.8);i++){const x=i*q*.8+R(r*31+i)*8,y=r*q+q*.36;c.fillStyle=['#e8e0d0','#c8503c','#e0b050','#7a9ab0','#d8d0c0','#a05a80'][Math.floor(R(r*17+i*3)*6)];c.fillRect(x-q*.3,y+q*.2,q*.6,q*.5);c.fillStyle=['#e8b48a','#c98d5e','#f0c8a0'][i%3];c.beginPath();c.arc(x,y,q*.25,0,7);c.fill();c.fillStyle='#4a2d1c';c.beginPath();c.arc(x,y-q*.08,q*.25,3.2,6.2);c.fill()}}},1,1);
const soga=(G,a,b,c,r=.055)=>{const A=new T.Vector3(...a),B=new T.Vector3(...b),m=new T.Mesh(new T.CylinderGeometry(r,r,A.distanceTo(B),12),M({color:c,roughness:.5}));m.position.copy(A).lerp(B,.5);m.quaternion.setFromUnitVectors(new T.Vector3(0,1,0),B.clone().sub(A).normalize());m.castShadow=true;G.add(m)};
// ring de boxeo: lona, esquineros, sogas, publico en gradas y parrilla de luces
const ringo=o=>G=>{G.background=sky2(...o.sky);const X=3.3,Z0=-9.4,Z1=1;
 const lona=tex(512,512,(c,w,h)=>{c.fillStyle=o.l1;c.fillRect(0,0,w,h);for(let i=0;i<60;i++){c.fillStyle=i%2?o.l2:'rgba(255,255,255,.1)';c.fillRect(R(i)*w,R(i+3)*h,30+R(i)*80,3)}c.strokeStyle=o.l2;c.lineWidth=9;c.strokeRect(20,20,w-40,h-40);c.beginPath();c.arc(w/2,h*.5,92,0,7);c.stroke();c.beginPath();c.arc(w/2,h*.5,66,0,7);c.stroke()},1,1);
 box(G,X*2+1.2,.3,11.6,M({map:lona}),0,-.15,-4.2,{c:0});
 for(const s of[-1,1]){const cc=s<0?o.e1:o.e2;cyl(G,.13,.13,2.5,M({color:'#d8dce8',metalness:.6,roughness:.3}),s*X,1.2,Z0,20);mt(G,s*X,2.5,Z0,[.18,.18,.18],cc);box(G,.42,1.75,.34,M({color:cc}),s*(X-.12),1.22,Z0+.2);[.62,1.22,1.82].forEach(y=>box(G,.5,.16,.4,M({color:'#fffaf0'}),s*(X-.12),y,Z0+.21,{c:0}))}
 [[.62,o.s1],[1.22,o.s2],[1.82,o.s3]].forEach(([y,c])=>{soga(G,[-X,y,Z0],[X,y,Z0],c);for(const s of[-1,1])soga(G,[s*X,y,Z0],[s*X,y,Z1],c)});
 for(const x of[-1.1,1.1])box(G,.09,1.3,.03,M({color:'#fffaf0'}),x,1.22,Z0+.05,{c:0});
 const pu=gente(2048,420),mm=NF({map:pu,color:o.pub});for(let r=0;r<4;r++){const m=new T.Mesh(new T.PlaneGeometry(30,2.9),mm);m.position.set((r%2)*.5,.7+r*2.2,-12.5-r*2);m.rotation.x=-.16;G.add(m);box(G,30,.14,.3,M({color:'#20243c'}),0,2.1+r*2.2,-12.4-r*2,{c:0})}
 for(let i=0;i<26;i++){const s=new T.Mesh(new T.SphereGeometry(.07,6,6),NF({color:'#ffffff'}));s.position.set((R(i)-.5)*15,.6+R(i+4)*7,-11.6-R(i+4)*6);G.add(s);an(s,t=>{s.visible=Math.sin(t*(2+R(i)*2)+i*2.3)>.93})}
 box(G,9,.16,.16,M({color:'#3a4058'}),0,5.5,-8,{c:0});box(G,9,.16,.16,M({color:'#3a4058'}),0,6,-8,{c:0});
 for(let i=0;i<5;i++){const x=-3.2+i*1.6;cyl(G,.16,.28,.42,M({color:'#2a2e40'}),x,5.2,-8,16);const b=new T.Mesh(new T.CircleGeometry(.27,20),NF({color:o.luz}));b.position.set(x,4.98,-7.95);b.rotation.x=.9;G.add(b);
  const k=new T.Mesh(new T.CylinderGeometry(.2,1.25,5.4,24,1,true),NF({color:o.luz,transparent:true,opacity:o.haz,side:T.DoubleSide,depthWrite:false,blending:T.AdditiveBlending}));k.position.set(x*.9,2.4,-8);G.add(k);an(k,t=>{k.rotation.z=Math.sin(t*.7+i)*.06})}
 G.add(new T.HemisphereLight(...o.h));light(G,o.l[0],o.l[1],[-2,9,1],[0,0,-6],9)};
const RI={sky:['#0a1030','#1a2456','#2c3a78'],l1:'#d6e2f2',l2:'#8fb0dc',e1:'#e8433f',e2:'#2f7fe0',s1:'#3a78d8',s2:'#fffaf0',s3:'#e8433f',pub:'#8890c0',luz:'#fff2c8',haz:.1,h:['#e4ecff','#5a5a8c',1.35],l:['#fff0d0',2.6]};
env('ring','#1a2456',[12,34],ringo(RI));
env('rojo','#3a0c1c',[11,30],ringo({...RI,sky:['#1a0410','#4a0c1c','#8a1c20'],l1:'#e8c4b0',l2:'#c0604c',s1:'#e8433f',s2:'#ffd23f',s3:'#e8433f',pub:'#a84848',luz:'#ffb060',haz:.13,h:['#ffc8a8','#5a1830',1.2],l:['#ffc090',2.5]}));
env('toki','#20184c',[12,34],ringo({...RI,sky:['#140a34','#34206c','#6a3a98'],l1:'#dcd4ec',l2:'#a890d0',e1:'#ffd23f',e2:'#e8433f',s1:'#fffaf0',s2:'#e8433f',s3:'#fffaf0',pub:'#9a84c4',luz:'#ffe8ff',haz:.1,h:['#f0e4ff','#5a4488',1.35],l:['#fff0e0',2.6]}));
env('osc','#080a18',[7,20],ringo({...RI,sky:['#04050e','#0a0e24','#141a38'],l1:'#8a98bc',l2:'#5c6c98',pub:'#30365a',haz:.05,h:['#8c9cd0','#20223c',.8],l:['#c0d0ff',1.2]}));
// zoologico: recinto con selva
env('zoo','#a8dcc0',[16,60],G=>{G.background=sky2('#2f8fe0','#90d0f4','#fff0c8');nubes(G,6,9,-46,'#ffffff',.9);box(G,60,.2,50,M({map:suelo('#e4c890','#d8b878')}),0,-.1,-18,{c:0});box(G,60,.24,30,M({color:'#6ab04c'}),0,-.1,-26,{c:0});
 for(let i=0;i<16;i++){const x=-13+i*1.8+R(i),z=-15-R(i+3)*7,h=2.6+R(i+5)*2;cyl(G,.16,.26,h,M({color:'#8a5a34'}),x,h/2,z,10);for(let k=0;k<4;k++)mt(G,x+(R(i*3+k)-.5)*1.6,h+R(i+k)*.9,z+(R(k+i)-.5),[1.15,.9,1],['#3f9a4a','#58b04c','#2f8440','#6cc05a'][k])}
 for(let i=0;i<14;i++)mt(G,-7+i*1.1,.25,-12.4-R(i)*.8,[.8,.5+R(i+2)*.4,.6],i%2?'#4fa84e':'#3a8e48');
 const p=M({color:'#8a6a48'});for(let i=0;i<9;i++)cyl(G,.08,.09,1.1,p,-4.8+i*1.2,.55,-10.6,10);for(const y of[.45,.9])soga(G,[-5,y,-10.6],[5,y,-10.6],'#a07c54',.06);
 box(G,1.9,.85,.12,M({color:'#a0703c'}),-2.5,2.5,-10.4);for(const e of[-1,1])cyl(G,.07,.07,2.2,p,-2.5+e*.7,1.1,-10.45,10);const zt=tex(256,110,(c,w,h)=>{c.fillStyle='#f4e0b0';c.fillRect(0,0,w,h);c.fillStyle='#4a2a1e';c.font='900 84px Poppins';c.textAlign='center';c.fillText('ZOO',w/2,84)},1,1);const zz=new T.Mesh(new T.PlaneGeometry(1.7,.68),NF({map:zt}));zz.position.set(-2.5,2.5,-10.32);G.add(zz);
 G.add(new T.HemisphereLight('#ffffff','#88b070',1.5));light(G,'#fff0d0',2.6,[-4,10,5],[0,0,-8],10)});
// vestuario
env('vest','#22304c',[10,36],G=>{G.background=new T.Color('#22304c');box(G,14,7,.2,M({color:'#7f97b8'}),0,3,-10);box(G,14,.1,14,M({map:suelo('#6a7690','#5c6880')}),0,-.05,-5,{c:0});box(G,14,1.2,.1,M({color:'#52688c'}),0,.6,-9.86);
 for(let i=0;i<9;i++){const x=-4+i;box(G,.92,2.5,.5,M({color:i%2?'#c8584a':'#b84a40',metalness:.2,roughness:.6}),x,1.55,-9.6);for(let k=0;k<3;k++)box(G,.5,.04,.03,M({color:'#7a2a28'}),x,2.45-k*.12,-9.33,{c:0});mt(G,x+.32,1.5,-9.33,[.05,.05,.05],'#ffd23f')}
 box(G,5,.14,.9,M({map:wood('#b07a48',3,1)}),0,.62,-6.6);for(const e of[-1,1])box(G,.14,.6,.8,M({color:'#4a5470'}),e*2,.3,-6.6);
 const b=new T.Mesh(new T.ConeGeometry(.5,.35,20,1,true),new T.MeshStandardMaterial({color:'#2a3a34',side:T.DoubleSide}));b.position.set(0,4.1,-7);G.add(b);mt(G,0,3.95,-7,[.16,.16,.16],'#ffe8b0');soga(G,[0,4.2,-7],[0,7,-7],'#20242c',.02);
 const f=new T.Mesh(new T.CylinderGeometry(.3,2.3,3.7,28,1,true),NF({color:'#ffe2a0',transparent:true,opacity:.13,side:T.DoubleSide,depthWrite:false,blending:T.AdditiveBlending}));f.position.set(0,2,-7);G.add(f);pt(G,'#ffd890',22,0,3.6,-6.4,8);
 G.add(new T.HemisphereLight('#a8bce8','#38405c',.95));light(G,'#ffe0b0',1.3,[0,7,1],[0,0,-7],7)});
