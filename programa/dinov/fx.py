s=open('planos.js').read();n=open('nuevo.js').read();gu=open('guion.py').read()
def r(a,b,c=None):
    global s
    assert a in s,a
    s=s.replace(a,b) if c is None else s.replace(a,b,c)
gu=gu.replace('rápido y con el cerebro más grande de todos: el troodon.','rápido... y muy, muy listo: el troodon.')
r("el#1']" if 0 else "['listo','y#1','el#1'","['listo','y#1','el'");r("['listo','el#1',1","['listo','el',1");r("'cerebro':Y,","'listo':Y,")
s=s.replace('jirafa(t,','largo(t,')
n=n.replace("// mamifero","""// cuello largo (saurópodo)
const largo=(t,s=1)=>{g.save();g.scale(s,s);const C='#6f9ab8',D='#54799a',P='#d6e2dc',w=Math.sin(t*1.6)*10;el(0,4,250,22,'rgba(15,5,20,.28)');bl([[-170,-420],[-330,-380],[-470,-230+w],[-560,-120+w*2],[-450,-170+w],[-300,-240],[-150,-220]],C);
 for(const x of[-120,70])bl([[x-46,-270],[x+46,-270],[x+40,-30],[x+48,0],[x-48,0],[x-42,-30]],D);bl([[-230,-330],[-190,-480],[0,-540],[170,-480],[210,-330],[130,-200],[-150,-200]],C);bl([[-160,-250],[0,-290],[150,-250],[90,-206],[-110,-206]],P,0);for(const x of[-60,136]){bl([[x-50,-290],[x+50,-290],[x+44,-30],[x+54,2],[x-54,2],[x-46,-30]],C);for(const k of[-26,2,30])el(x+k,-6,12,10,'#fff3cf',5)}
 bl([[70,-470],[130,-660],[170,-860+w*.4],[196,-1010+w],[290,-990+w],[270,-840+w*.4],[250,-640],[206,-420],[140,-360]],C);bl([[176,-960+w],[186,-1070+w],[290,-1090+w],[410,-1010+w],[410,-956+w],[320,-930+w],[210,-920+w]],C);manch(-150,-500,260,130,9,D);manch(170,-880,50,360,7,D,12);ojo(262,-1012+w,30,.3,.1);el(388,-994+w,7,8,INK);g.lineCap='round';g.beginPath();g.moveTo(400,-962+w);g.quadraticCurveTo(350,-940+w,306,-964+w);st(9);g.restore()};
// mamifero""",1)
n=n.replace("limb(sh,[(sh[0]+m[0])/2,(sh[1]+m[1])/2],sh,22,rp)}","if(!o.nu)limb(sh,[(sh[0]+m[0])/2,(sh[1]+m[1])/2],sh,22,rp)}")
i=n.index("HATS.canas=");j=n.index("\n",i)
n=n[:i]+"HATS.canas=c=>{g.fillStyle=c.hair;for(const q of[-1,1])bl([[q*56,-44],[q*92,-54],[q*100,-22],[q*92,10],[q*66,24],[q*58,-6]],c.hair,8);for(const k of[-1,0,1]){g.lineCap='round';g.beginPath();g.moveTo(k*12,-66);g.quadraticCurveTo(k*20+6,-92,k*30+16,-88);st(9);g.strokeStyle=c.hair;g.lineWidth=4;g.stroke()}bl([[-26,22],[10,14],[46,22],[36,34],[10,28],[-16,34]],c.hair,6)};"+n[j:]
# encuadres
r("l:[0,2.35,-8.6],r:","l:[0,2.55,-8.6],r:");r("L(-11.2,-9,u),()=>rexF({t,s:1.5","L(-12,-10,u),()=>rexF({t,s:1.4");r("V({x:L(-.75,-.55,p)","V({x:L(-.6,-.42,p)")
r("rexF({t,s:1.38,a:.2+.8","rexF({t,s:1.22,a:.2+.8");r("crown(0,-1140+","crown(0,-1022+");r("l:[0,2.9,-9]},t,[DI(0,-9,()=>{","l:[0,3.05,-9]},t,[DI(0,-9.4,()=>{");r("t-.35,330,ROJ","t-.35,1190,ROJ")
r("{t,s:1.25,run:p<.75","{t,s:.8,run:p<.75");r("MM(-.5,-5.8,{t,s:1.2","MM(-.42,-5.8,{t,s:.78");r("MM(.62,-5.6,{t,s:1,","MM(.5,-5.6,{t,s:.66,")
r("MM(-.55,-6,{t,s:1.05","MM(-.45,-6,{t,s:.8");r("MM(.6,-5.6,{t,s:.9","MM(.5,-5.6,{t,s:.66");r("MM(.1,-7,{t,s:.8","MM(.1,-7,{t,s:.7")
r("L(1,2.1,cl(p*1.3))","L(.5,1.15,cl(p*1.3))");r("MM(0,-6,{t,s:k","MM(-.05,-6,{t,s:k");r("{x:540,y:330,z:150" if 0 else "tag('¡ÑAM!',t-.55,{y:330","tag('¡ÑAM!',t-.55,{y:215")
r("k-.15,{y:330,z:78","k-.15,{y:1200,z:78")
r("-6.8,()=>troo({t,f:1,s:1.15","-6.8,()=>troo({t,f:1,s:.92");r("DI(L(-3,.1,","DI(L(-3,-.1,")
r("DI(-.35,-6.4,()=>troo({t,f:1,s:1.3","DI(-.25,-6.4,()=>troo({t,f:1,s:.9");r("at(540,540,()=>cerebro(2.5*b","at(540,430,()=>cerebro(2*b");r("rayos(t,540,560,'255,170,200'","rayos(t,540,430,'255,170,200'");r("chispa(t,540,540,10)","chispa(t,540,430,10)");r("l:[0,1.7,-8]},t,[DI(-.25","l:[0,1.95,-8]},t,[DI(-.25")
r("DI(-.3,-6.4,()=>troo({t,f:1,s:1.45","DI(-.18,-6.4,()=>troo({t,f:1,s:.84");r("t-.05,340,VE","t-.05,330,VE");r("l:[.1,1.6,-8]","l:[.05,1.55,-8]")
r("y:350,z:90,c:AM","y:225,z:90,c:AM");r("[D2(0,-5.6,{t,s:1.35","[D2(0,-5.7,{t,s:1.22")
r("at(540,L(1180,1230,p)","at(540,L(1760,1960,p)")
r("D2(-.9,-7.2,","D2(-.78,-7.7,");r("D2(.95,-7.2,","D2(.8,-7.7,")
r("p:[0,1.7,-2.5],l:[0,1.7,-8]},t,[DI(0,-7.4","p:[0,1.7,-1.9],l:[0,1.75,-8]},t,[DI(0,-7.4");r("D2(-.95,-6,{t,s:1.1","D2(-.8,-6,{t,s:.98")
# pizarron y dibujos de la evolucion mas grandes
r("x=215+i*322;if(k>.02){at(x,1010,","x=200+i*330;if(k>.02){at(x,1130,");r("s:.62,a:0","s:.7,a:0");r("{t,s:.98,nu:1","{t,s:1.15,nu:1");r("{t,s:1.32,nu:1","{t,s:1.6,nu:1");r("at(x+165,860,","at(x+165,960,");r("{x:790,y:420,z:92","{x:760,y:330,z:92")
r("const V=o=>","const pizar=()=>{const q=pj(-1.9,3.9,-9.7),z=pj(1.2,3.9,-9.7),k=(z[0]-q[0])/900;g.save();g.translate(q[0],q[1]);g.scale(k,k);g.strokeStyle='rgba(255,255,255,.8)';g.lineWidth=9;g.lineCap='round';g.beginPath();g.moveTo(110,160);g.quadraticCurveTo(40,60,150,40);g.quadraticCurveTo(290,20,290,110);g.quadraticCurveTo(280,190,110,160);g.moveTo(180,70);g.quadraticCurveTo(210,100,180,140);g.moveTo(230,60);g.quadraticCurveTo(210,110,250,140);g.moveTo(560,190);g.lineTo(600,60);g.lineTo(650,130);g.lineTo(700,20);g.lineTo(760,60);g.moveTo(540,200);g.lineTo(800,200);g.stroke();g.fillStyle='rgba(255,255,255,.82)';font(700,62);g.textAlign='left';g.fillText('66 M años',60,330);g.fillText('+ cerebro',60,410);g.fillText('= ???',600,350);g.restore()};\nconst V=o=>")
r("r:[96,-190+Math.sin(t*9)*12]}]);","r:[96,-190+Math.sin(t*9)*12]}]);pizar();")
open('planos.js','w').write(s);open('nuevo.js','w').write(n);open('guion.py','w').write(gu)
