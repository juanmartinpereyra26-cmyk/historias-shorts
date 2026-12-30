const CB='#e8433f',CB2='#a82a2a';
const PLB='#e9dcc4';
const capm=(c,o={})=>{g.save();g.translate(0,-14);const k=c.cap||c.robe;
 const arc_=(R0,w,c_)=>{g.beginPath();g.ellipse(0,-4,R0*.97,R0,0,Math.PI*.7,Math.PI*2.3);g.lineCap='round';g.lineWidth=w+20;g.strokeStyle=INK;g.stroke();g.lineWidth=w;g.strokeStyle=c_;g.stroke()};arc_(108,30,k);
 for(let q=0;q<2;q++)for(let i=0;i<=19;i++){const a=Math.PI*(.7+i/19*1.6),X=Math.cos(a)*89,Y=Math.sin(a)*91-4;q?(g.fillStyle=o.hielo?'#eef8ff':PLB,g.beginPath(),g.arc(X,Y,16,0,7),g.fill()):(g.fillStyle=INK,g.beginPath(),g.arc(X,Y,23,0,7),g.fill())}
 if(o.gaf!==0){g.beginPath();g.moveTo(-78,-54);g.quadraticCurveTo(0,-98,78,-54);g.lineWidth=20;g.strokeStyle=INK;g.stroke();g.lineWidth=9;g.strokeStyle='#30384c';g.stroke();for(const e of[-1,1]){el(e*30,-72,31,22,'#2a3040',9);el(e*30,-72,23,15,'#ff9a3a',5);el(e*30-8,-77,8,4,'rgba(255,255,255,.8)')}}
 if(o.masc){g.beginPath();g.moveTo(-70,20);g.lineTo(-34,40);g.moveTo(70,20);g.lineTo(34,40);st(12);bl([[-38,32],[0,18],[38,32],[34,74],[0,86],[-34,74]],'#3a4458',9);el(0,56,15,15,'#8fa0b8',7);g.beginPath();g.moveTo(24,76);g.quadraticCurveTo(66,120,60,180);g.lineWidth=20;g.strokeStyle=INK;g.stroke();g.lineWidth=11;g.strokeStyle='#8fa0b8';g.stroke()}
 if(o.hielo){for(const e of[-1,1]){for(let i=0;i<4;i++)el(e*(18+i*10),-34-(i%2)*4,8,6,'#eaf6ff');for(let i=0;i<4;i++){g.fillStyle='rgba(240,250,255,.85)';g.beginPath();g.arc(e*(42+(i%2)*13),22+i*7,5+i%2*2,0,7);g.fill()}}}
 g.restore()};
HATS.mont=c=>capm(c);HATS.monm=c=>capm(c,{masc:1});HATS.monh=c=>capm(c,{gaf:0,hielo:1});HATS.mons=c=>capm(c,{gaf:0});
HATS.venda=c=>{HATS.gorra(c);g.save();g.translate(0,-14);g.rotate(-.05);pq([[-22,23],[22,23],[22,40],[-22,40]],'#fffaf0',6);g.fillStyle='#e0d8c8';for(const x of[-10,0,10])g.fillRect(x-2,26,4,10);g.restore()};
HATS.larg=c=>{g.save();g.translate(0,-14);g.fillStyle=c.hair;g.beginPath();g.moveTo(-74,64);g.bezierCurveTo(-118,0,-98,-112,0,-112);g.bezierCurveTo(98,-112,118,0,74,64);g.quadraticCurveTo(98,-10,56,-58);g.quadraticCurveTo(10,-34,-50,-56);g.quadraticCurveTo(-96,-10,-74,64);g.fill();st(10);g.restore()};
const VO_={skin:'#f3c49b',hair:'#4a2d1c',robe:'#e8433f',trim:'#ffd23f',hat:'mont'};
Object.assign(CH,{vos:{...VO_,robe:'#2fa7b8',hat:'gorra'},ve:VO_,vm:{...VO_,hat:'monm'},vh:{...VO_,skin:'#c9c8d8',hat:'monh'},am:{skin:'#eebd90',hair:'#b8683a',robe:'#3f9a5a',trim:'#ffd23f',hat:'mont'},e1:{skin:'#c98f66',hair:'#2a2024',robe:'#f0a030',trim:'#3a4458',hat:'mons'},e2:{skin:'#eebd90',hair:'#6a4428',robe:'#3a78c8',trim:'#ffd23f',hat:'mont'},be:{skin:'#f0c0a0',hair:'#8a6a50',robe:'#7a4ab0',trim:'#ffd23f',hat:'mont'},bh:{skin:'#bcc6de',hair:'#8a6a50',robe:'#7a4ab0',trim:'#ffd23f',hat:'monh'},bc:{skin:'#f0c0a0',hair:'#8a6a50',robe:'#4a80b8',trim:'#fff',hat:'venda'},mu:{skin:'#f3c8a4',hair:'#c88a3a',robe:'#d86a8a',trim:'#fff',hat:'larg'},hi:{skin:'#f3c8a4',hair:'#8a5a2a',robe:'#5fae5a',trim:'#fff',hat:'gorra'}});
const NOCHE=0;
const NF=o=>new T.MeshBasicMaterial({fog:false,...o});
const mt=(G,x,y,z,s,c,ry=0)=>{const m=new T.Mesh(new T.SphereGeometry(1,18,12),M({color:c}));m.position.set(x,y,z);m.scale.set(...s);m.rotation.y=ry;m.castShadow=m.receiveShadow=true;G.add(m);return m};
const estr=(G,n=90)=>{const m=NF({color:'#e4ecff'});for(let i=0;i<n;i++){const s=new T.Mesh(new T.SphereGeometry(.05+R(i)*.08,6,6),m);s.position.set(-24+R(i+3)*48,5+R(i+9)*24,-58);G.add(s)}};
// montana facetada: roca con nieve
const pico=(G,x,y,z,r,h,k,c1,c2,fog=true,nv=.5)=>{const q=new T.ConeGeometry(r,h,r>7.5?24:14,r>7.5?17:9,true).toNonIndexed(),P=q.attributes.position,V=new Map();
 for(let i=0;i<P.count;i++){const X=P.getX(i),Y=P.getY(i),Z=P.getZ(i),id=[X,Y,Z].map(v=>(Math.round(v*50)+0)||0).join();if(!V.has(id)){const n=V.size+k*37,u=(h/2-Y)/h;V.set(id,[X+(R(n)-.5)*r*.3*u,Y+(R(n+5)-.5)*h*.07*(u>.02&&u<.98?1:0),Z+(R(n+9)-.5)*r*.3*u])}const v=V.get(id);P.setXYZ(i,...v)}
 q.computeVertexNormals();const C=new Float32Array(P.count*3),a=new T.Color(c1),b=new T.Color(c2);for(let i=0;i<P.count;i+=3){const Y=(P.getY(i)+P.getY(i+1)+P.getY(i+2))/3,u=(Y+h/2)/h,ny=q.attributes.normal.getY(i),s=u+R(i+k)*.42+ny*.35>nv+.45?a:b,j=.9+R(i+3)*.2;for(let e=0;e<3;e++){C[(i+e)*3]=s.r*j;C[(i+e)*3+1]=s.g*j;C[(i+e)*3+2]=s.b*j}}
 q.setAttribute('color',new T.BufferAttribute(C,3));const m=new T.Mesh(q,new T.MeshStandardMaterial({vertexColors:true,flatShading:true,roughness:.9,fog}));m.position.set(x,y+h/2,z);m.castShadow=m.receiveShadow=true;G.add(m);return m};
const roca=(G,x,y,z,s,k,c='#5c5f70')=>{const q=new T.DodecahedronGeometry(s,0),m=new T.Mesh(q,new T.MeshStandardMaterial({color:c,flatShading:true,roughness:.9}));m.position.set(x,y,z);m.rotation.set(R(k)*3,R(k+1)*3,R(k+2)*3);m.scale.y=.75;m.castShadow=m.receiveShadow=true;G.add(m);mt(G,x,y+s*.5,z,[s*.72,s*.24,s*.66],'#f4f9ff')};
const COL=['#3a78d8','#ffffff','#e8433f','#4fae5c','#ffd23f'];
const bander=(G,a,b,n,cae=.5)=>{const p=u=>[L(a[0],b[0],u),L(a[1],b[1],u)-Math.sin(u*Math.PI)*cae,L(a[2],b[2],u)],pt_=[];for(let i=0;i<=16;i++)pt_.push(new T.Vector3(...p(i/16)));G.add(new T.Mesh(new T.TubeGeometry(new T.CatmullRomCurve3(pt_),24,.012,5),M({color:'#e8e0d0'})));for(let i=0;i<n;i++){const u=(i+.5)/n,m=new T.Mesh(new T.PlaneGeometry(.24,.28),new T.MeshStandardMaterial({color:COL[i%5],side:T.DoubleSide,emissive:COL[i%5],emissiveIntensity:.18})),q=p(u);m.position.set(q[0],q[1]-.15,q[2]);G.add(an(m,t=>{m.rotation.x=.25*Math.sin(t*7+i);m.rotation.y=.35*Math.sin(t*5+i*1.7)}))}};
const piolet=(G,x,y,z,s,rz=0)=>{const q=new T.Group();cyl(q,.03,.03,1.1,M({color:'#e8a030'}),0,.55,0,10);box(q,.5,.07,.05,M({color:'#c4ccd8',metalness:.6,roughness:.3}),.05,1.12,0,{rz:-.12});q.position.set(x,y,z);q.scale.setScalar(s);q.rotation.z=rz;G.add(q)};
// cresta: sendero de nieve angosto con precipicio a los lados y la cumbre al fondo
const cresta=o=>G=>{G.background=sky2(...o.sky);if(o.noche)estr(G);nubes(G,7,o.noche?13:10,-50,o.nub,o.nop);
 if(!o.cerr)for(let i=0;i<9;i++)pico(G,-24+i*6+R(i)*2,o.cum?-14:-9,-40-R(i+2)*8,6+R(i+4)*3,9+R(i)*5,i,o.n1,o.r1,true,.4);
 const s1=M({map:suelo(o.s1,o.s2,4,14)});box(G,5.4,.4,o.cum?11:30,s1,0,-.2,o.cum?-3.5:-12,{c:0});if(o.cum)nubes(G,9,-5,-26,'#ffe0d4',1);
 for(const s of[-1,1])for(let i=0;i<(o.cum?5:15);i++){mt(G,s*(2.5+R(i)*.7),-.25+R(i+2)*.2,-2.2-i*1.35,[1.1+R(i+5)*.5,.5+R(i+7)*.35,1.15],o.s1);if(i%3==1)roca(G,s*(2.45+R(i+4)*.5),.35,-3.6-i*1.3,.42+R(i)*.36,i+s,o.r1)}
 for(let i=0;i<(o.cum?3:8);i++){mt(G,(R(i+3)-.5)*3,-.05,-5-i*1.5,[.9,.12,.5],o.s1)}
 if(o.cum){for(const[x,y,z,r,h,k]of[[-5,-7.4,-20,5,7.6,3],[1.5,-7.8,-24,6,7.4,8],[6.5,-7,-21,5,6.6,12]])pico(G,x,y,z,r,h,k,o.n1,o.r1,true,.45)}else{pico(G,.6,-1.2,-21,8.5,9.4,3,o.n1,o.r1,true,o.nv||.42);pico(G,-5.8,-2,-19,5.2,6.4,8,o.n1,o.r1,true,.45);pico(G,6.6,-2,-20,5,5.6,12,o.n1,o.r1,true,.45)}
 if(!o.cum)for(let i=0;i<7;i++){const z=-5-i*1.7;cyl(G,.025,.025,.8,M({color:'#e8a030'}),-1.7,.35,z,8)}{const p=[];for(let i=0;i<=24;i++)p.push(new T.Vector3(-1.7,.68-Math.abs(Math.sin(i/24*6*Math.PI))*.12,-5-i/24*10.2));G.add(new T.Mesh(new T.TubeGeometry(new T.CatmullRomCurve3(p),80,.02,5),M({color:'#e8433f'})))}
 if(o.ban)bander(G,[-3.1,3.1,-9.5],[3.1,3.3,-9.5],17,.8);
 if(o.cue)for(let i=0;i<11;i++){const x=(i%2?1:-1)*(.65+R(i)*1.25),z=-5.6-i*1.05,c=['#e8433f','#f0a030','#3a78c8','#3f9a5a','#d86a8a'][i%5];mt(G,x,.05,z,[.52,.2,.3],c,R(i)*1.2-.6);mt(G,x-.08,.14,z+.03,[.56,.17,.32],o.s1,R(i)*1.2-.6);piolet(G,x+.42,0,z-.05,.72,(R(i+2)-.5)*.4)}
 G.add(new T.HemisphereLight(...o.h));light(G,o.l[0],o.l[1],[-4,10,5],[0,0,-9],10)};
const DIA={sky:['#0f3f9a','#3f86d8','#cfe8fa'],nub:'#ffffff',nop:.9,n1:'#f6faff',r1:'#626a80',s1:'#f2f7fd',s2:'#cfdeee',h:['#ffffff','#9cb4d8',1.55],l:['#fff0d4',2.5]};
env('cres','#a8ccec',[16,64],cresta({...DIA,ban:1}));
env('cuer','#a4b8d4',[11,46],cresta({...DIA,cue:1,sky:['#4a6ea8','#90b0d4','#e8dcd8'],nub:'#e8eef6',h:['#e8f0ff','#8094b8',1.45],l:['#ffe4c4',2]}));
env('torm','#8fa4be',[5,17],cresta({...DIA,cerr:1,sky:['#4c607e','#7c92ae','#a8bacc'],nub:'#8094ac',nop:.95,s1:'#d8e4f0',s2:'#a8bace',n1:'#c4d2e2',r1:'#58647a',h:['#d4e2f4','#6a7c98',1.35],l:['#dce8ff',1.3]}));
env('tnoc','#1c2c50',[6,24],cresta({...DIA,noche:1,sky:['#060c22','#142650','#34508c'],nub:'#24386a',nop:.6,s1:'#a8c0e8',s2:'#7088b8',n1:'#9ab4e4',r1:'#36405e',h:['#8cacf0','#2c3a60',1.1],l:['#b8d0ff',1.7]}));
env('cumb','#f0c4ac',[15,60],cresta({...DIA,cum:1,ban:1,sky:['#2a52a8','#f0a890','#ffe0b0'],nub:'#ffd8c4',nop:.95,s1:'#fbf0ee',s2:'#dcc8d4',n1:'#ffffff',r1:'#8a7a98',h:['#ffffff','#b4a4d0',1.6],l:['#ffdcb0',2.4]}));
env('alba','#f0c4ac',[15,60],cresta({...DIA,sky:['#3a62b4','#f0a890','#ffe0b0'],nub:'#ffd8c4',nop:.95,s1:'#fbf0ee',s2:'#dcc8d4',n1:'#ffffff',r1:'#8a7a98',h:['#ffffff','#b4a4d0',1.6],l:['#ffdcb0',2.4]}));
// el Everest entero, sobre un mar de nubes
const LE=G=>{G.background=sky2('#0c3486','#3c84d8','#d8eefc');for(let i=0;i<8;i++)pico(G,-22+i*6.2,-7,-34-R(i)*6,6+R(i+4)*2,7+R(i+1)*4,i+20,'#f6faff','#6a7490',false,.4);pico(G,.2,-6,-22,10,17.4,4,'#fbfdff','#59617a',false,.44);pico(G,-6.6,-6,-20,6.6,10.4,6,'#f6faff','#626c86',false,.44);pico(G,6.8,-6,-21,6.4,11.2,9,'#f6faff','#626c86',false,.44);
 for(let i=0;i<34;i++){const x=(R(i)-.5)*26,z=-9-R(i+3)*9,b=mt(G,x,-.1+R(i+6)*.8,z,[2.1+R(i)*1.4,.6+R(i+2)*.45,1.2],'#ffffff');b.castShadow=false;an(b,t=>{b.position.x=x+Math.sin(t*.4+i)*.35})}
 G.add(new T.HemisphereLight('#ffffff','#7c98c8',1.35));light(G,'#fff0d8',2.6,[-9,14,4],[0,2,-20],18)};
env('lejo','#8ab8e8',null,LE);
// campamento
const carpa=(G,x,z,s,c,ry,luz)=>{const q=new T.Group(),m=new T.MeshStandardMaterial({color:c,roughness:.7,side:T.DoubleSide,emissive:c,emissiveIntensity:luz?.55:.08}),d=new T.Mesh(new T.SphereGeometry(1,26,14,0,6.283,0,1.571),m);d.scale.set(1.25,1.05,1.1);d.castShadow=true;q.add(d);for(const a of[.5,-.5,1.571]){const t=new T.Mesh(new T.TorusGeometry(1.03,.035,8,30,Math.PI),M({color:'#f4f0e4'}));t.rotation.y=a;t.scale.set(1.2,1.04,1.2);q.add(t)}const p=new T.Shape();p.absarc(0,0,.56,0,Math.PI);const h=new T.Mesh(new T.ShapeGeometry(p,20),luz?NF({color:'#ffd890'}):M({color:'#3a2a30'}));h.scale.y=1.25;h.position.set(0,.02,1.12);q.add(h);for(const e of[-1,1])mt(q,e*1.1,0,.4,[.5,.18,.5],'#eef4fc');q.position.set(x,0,z);q.scale.setScalar(s);q.rotation.y=ry;G.add(q)};
const campa=o=>G=>{G.background=sky2(...o.sky);if(o.noche)estr(G);nubes(G,6,10,-50,o.nub,o.nop);box(G,90,.2,70,M({map:suelo(o.s1,o.s2)}),0,-.1,-26,{c:0});pico(G,1,-2,-34,13,18,4,o.n1,o.r1,true,.42);pico(G,-10,-2,-32,9,11,7,o.n1,o.r1,true,.42);pico(G,11,-2,-33,9,12,9,o.n1,o.r1,true,.42);
 for(let i=0;i<20;i++){const s=i%2?1:-1;(i%3?mt(G,s*(2.6+R(i)*6),-.1,-6-i*.8,[1+R(i),.35+R(i+2)*.3,.8],o.s1):roca(G,s*(3+R(i)*5),.15,-6-i*.8,.4+R(i+1)*.3,i,o.r1))}
 [['#ffb02e',-2.5,-9.4,1.15,.35],['#e8433f',2.6,-9.8,1.15,-.35],['#ff8a2e',-3.6,-13.5,1.2,.3],['#3a9ad0',.4,-14,1.25,0],['#ffb02e',3.9,-14.2,1.2,-.3]].forEach(([c,x,z,s,r])=>carpa(G,x,z,s,c,r,o.noche));
 bander(G,[-4.4,3.5,-10.8],[0,4.3,-11.4],13,.7);bander(G,[0,4.3,-11.4],[4.4,3.5,-10.8],13,.7);cyl(G,.05,.06,4.4,M({color:'#8a6a48'}),0,2.15,-11.4,10);
 for(let i=0;i<4;i++)cyl(G,.13,.13,.62,M({color:i%2?'#f0a030':'#58b8f0',metalness:.3}),1.25+i*.3,.32,-8.4-(i%2)*.2,16);G.add(new T.HemisphereLight(...o.h));light(G,o.l[0],o.l[1],[-4,10,5],[0,0,-9],10)};
env('camp','#b8d4ee',[16,60],campa({...DIA}));
env('calb','#f0c8b4',[16,60],campa({...DIA,sky:['#3a62b4','#f0a890','#ffe0b0'],nub:'#ffd8c4',s1:'#fdf6f6',s2:'#dcd0e4',n1:'#ffffff',r1:'#8a7a98',h:['#ffffff','#b4a4d0',1.6],l:['#ffdcb0',2.3]}));
// casa en Dallas
env('sala','#5a3e34',[10,40],G=>{G.background=new T.Color('#5a3e34');box(G,14,7,.2,M({color:'#e4b884'}),0,3,-10);box(G,14,.1,14,M({map:wood('#9a6238',2,3)}),0,-.05,-5,{c:0});box(G,14,.26,.1,M({color:'#fff4e0'}),0,.13,-9.86);for(let i=0;i<15;i++)box(G,.05,6,.03,M({color:'#d8a870'}),-6.6+i*.95,3,-9.88,{c:0});
 box(G,2,2.1,.1,M({color:'#fff8ea'}),-1.75,2.65,-9.86);box(G,1.78,1.88,.1,NF({color:'#2a4a8c'}),-1.75,2.65,-9.83);box(G,.08,1.9,.1,M({color:'#fff8ea'}),-1.75,2.65,-9.78);box(G,2,.08,.1,M({color:'#fff8ea'}),-1.75,2.65,-9.78);for(const e of[-1,1])box(G,.5,2.5,.14,M({color:'#c04a4a'}),-1.75+e*1.12,2.6,-9.75);
 [[1.1,3,.9,1.1,'#7ab4e8'],[2.3,2.75,.8,.7,'#f0d890']].forEach(([x,y,w,h,c])=>{box(G,w,h,.08,M({color:'#6a3e22'}),x,y,-9.85);box(G,w-.16,h-.16,.1,M({color:c}),x,y,-9.82)});const mo=new T.Mesh(new T.ConeGeometry(.3,.5,4),M({color:'#f6faff'}));mo.position.set(1.1,2.85,-9.82);mo.scale.z=.1;G.add(mo);
 const s=M({color:'#4a7ab0'});box(G,3,.5,1,s,-.7,.45,-8.7);box(G,3,.9,.3,s,-.7,.95,-9.1);for(const e of[-1,1])box(G,.34,.8,1.1,s,-.7+e*1.55,.55,-8.7);for(const e of[-.7,.7])box(G,.55,.5,.18,M({color:'#ffd23f'}),-.7+e,.95,-8.8,{rz:e*.2});
 box(G,.9,.08,.7,M({color:'#7a4a28'}),2.1,.95,-8.5);for(const e of[-1,1])box(G,.08,.9,.6,M({color:'#6a3e22'}),2.1+e*.36,.47,-8.5);cyl(G,.06,.16,.4,M({color:'#c8863a'}),2.35,1.2,-8.6,16);cyl(G,.2,.36,.42,NF({color:'#ffe2a0'}),2.35,1.6,-8.6,20);box(G,.4,.12,.3,M({color:'#e8433f'}),1.9,1.05,-8.4);cyl(G,.06,.06,.42,M({color:'#e8433f'}),1.9,1.16,-8.4,10).rotation.z=1.571;
 box(G,5,.03,2.6,M({color:'#b8484a'}),0,.02,-6.4,{c:0});box(G,4.6,.035,2.2,M({color:'#f0d4a0'}),0,.022,-6.4,{c:0});pt(G,'#ffcf80',16,2,2.3,-7.4,8);G.add(new T.HemisphereLight('#fff0dc','#7a5444',1.3));light(G,'#ffe4c0',1.5,[3,7,4],[0,0,-8],8)});
// Everest sin entrenar: sendero, campamento de noche, cascada de hielo y grieta
env('send','#bcd8ee',[18,62],campa({...DIA,s1:'#a08a5c',s2:'#7c6a48',r1:'#6a6874'}));
env('carn','#1c2c50',[10,40],campa({...DIA,noche:1,sky:['#060c22','#142650','#34508c'],nub:'#24386a',nop:.6,s1:'#a8c0e8',s2:'#7088b8',n1:'#9ab4e4',r1:'#36405e',h:['#8cacf0','#2c3a60',1.1],l:['#b8d0ff',1.7]}));
const serac=(G,x,z,w,h,k,c,mv=.05)=>{const q=new T.BoxGeometry(w,h,w*.9,3,6,3).toNonIndexed(),P=q.attributes.position;for(let i=0;i<P.count;i++){const a=P.getX(i),b=P.getY(i),d=P.getZ(i),r=R(Math.round((a*3.1+b*7.7+d*5.3+k)*40));P.setXYZ(i,a*(1-.16*(b/h+.5))+(r-.5)*w*.2,b+(r-.5)*.24,d+(r-.5)*w*.2)}q.computeVertexNormals();
 const u=new T.Group(),m=new T.Mesh(q,new T.MeshStandardMaterial({color:c,flatShading:true,roughness:.35,emissive:'#1a6ab0',emissiveIntensity:.16}));m.castShadow=m.receiveShadow=true;m.position.y=h/2-.2;u.add(m);mt(u,0,h-.16,0,[w*.56,.26,w*.5],'#fbfdff');u.position.set(x,0,z);G.add(an(u,t=>{u.rotation.z=Math.sin(t*.9+k)*mv*.5;u.position.x=x+Math.sin(t*.7+k*2)*mv}));return u};
const HZ=['#a8dcf6','#7cc0ec','#c4e8fa'];
env('casc','#a8cdea',[14,48],G=>{G.background=sky2(...DIA.sky);nubes(G,6,14,-50,'#ffffff',.9);box(G,60,.2,60,M({map:suelo('#eef6fd','#bcd8ec')}),0,-.1,-24,{c:0});pico(G,-7,-2,-36,11,20,4,DIA.n1,DIA.r1,true,.45);pico(G,8,-2,-36,11,17,9,DIA.n1,DIA.r1,true,.45);
 for(let i=0;i<22;i++){const s=i%2?1:-1,f=Math.floor(i/2);serac(G,s*(2.5+R(i)*1.2+f*.22),-6.4-f*2,1.5+R(i+2)*1,2.6+R(i+5)*2.6+f*.28,i,HZ[i%3])}for(let i=0;i<5;i++)serac(G,-5+i*2.5,-28,2.6,6+R(i)*3,i+40,HZ[i%3]);
 for(let i=0;i<12;i++)serac(G,(i%2?1:-1)*(1.7+R(i+7)*1.4),-4.4-i*.8,.4,.45+R(i)*.4,i+60,HZ[i%3],.01);G.add(new T.HemisphereLight(...DIA.h));light(G,...DIA.l,[-4,10,5],[0,0,-9],12)});
env('grie','#5a9ccc',[9,34],G=>{G.background=sky2(...DIA.sky);nubes(G,6,14,-50,'#ffffff',.9);pico(G,0,-2,-36,12,18,4,DIA.n1,DIA.r1,true,.45);
 for(const e of[-1,1]){for(let i=0;i<9;i++){const b=serac(G,e*(3.35+R(i+e)*.35),-3.4-i*2.3,3.1,7,i+(e>0?20:0),HZ[i%3],0);b.position.y=-6.9}box(G,14,.3,40,M({map:suelo('#f2f8fd','#cfe2f0')}),e*8.8,-.18,-18,{c:0})}
 for(let i=0;i<7;i++)serac(G,-7+i*2.4,-22,2.2,3+R(i)*3,i+50,HZ[i%3],0);const al=M({color:'#dfe6ee',metalness:.5,roughness:.3});
 for(const z of[-4.75,-5.35])box(G,5,.09,.09,al,0,-.06,z);for(let i=0;i<13;i++)box(G,.08,.06,.6,al,-2.3+i*.383,-.05,-5.05);
 for(const z of[-4.5,-5.7]){const p=[];for(let i=0;i<=10;i++)p.push(new T.Vector3(-3+i*.6,1.05-Math.sin(i/10*Math.PI)*.3,z));G.add(new T.Mesh(new T.TubeGeometry(new T.CatmullRomCurve3(p),24,.025,6),M({color:'#ff8a2e'})))}
 box(G,3.6,.05,30,NF({color:'#04122e'}),0,-6.9,-16,{c:0});G.add(new T.HemisphereLight('#ffffff','#2a6ab0',1.5));light(G,...DIA.l,[-4,10,5],[0,0,-9],12)});
