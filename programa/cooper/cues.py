BPM=100;ORG=.36;DRUM=1.15;A=[[28,35,40],[24,31,40],[31,38,43],[26,33,42]]
e_=lambda l:S[l]+D[l]
quiet=[(W('hook','pero'),W('hook','tengo')),(S['truco'],W('truco','para')),(W('solo','te'),W('solo','y')),(W('salto','llevas'),W('salto','saltas')),(W('giro','estaba'),W('giro','jamás')),(S['fin'],W('fin','quizás'))]
#FX
def fanf(t,g=.3,b=50):
    for i,(k,d) in enumerate([(0,.16),(0,.16),(7,.2),(12,.7)]):AT(t+[0,.17,.34,.52][i],horn((b+k,b+k+7),d+.1),g)
def furt(t0,n=5,s=.22,g=.38,b=(45,48,52,53,52,48)):
    for k in range(n):AT(t0+k*s,pizz(hz(b[k%6])),g)
def marcha(t,n=5,s=.27,g=.5):
    for k in range(n):AT(t+k*s,thud(70,14),g);AT(t+k*s,noise(.05,900,5000)*np.exp(-T(.05)*60),g*.5)
def clic(t,g=.5):AT(t,noise(.03,2500,9000)*np.exp(-T(.03)*90),g);AT(t+.07,noise(.04,1800,8000)*np.exp(-T(.04)*70),g*.8)
def viento(t,d=1.2,g=.25):AT(t,noise(d,200,900)*np.sin(np.pi*T(d)/d)**2,g)
def ola(t,d=1.8,g=.34):AT(t,noise(d,120,1500)*np.sin(np.pi*T(d)/d)**1.5,g)
def expl(t,g=1):AT(t,boom(),g);AT(t,thud(42,5),g);AT(t,noise(.9,60,900)*np.exp(-T(.9)*5),.55*g)
def sire(t,d=1.7,g=.2):
    x=T(d);f=330+190*np.sin(np.pi*x/d)**1.2;p=2*np.pi*np.cumsum(f)/len(x)*d;AT(t,(np.sin(p)+.45*np.sin(2*p)+.2*np.sin(3*p))*np.sin(np.pi*x/d)**.6*.6,g)
def pitido(t,d,g=.05):x=T(d);AT(t,np.sin(2*np.pi*3100*x)*np.sin(np.pi*x/d)**.5,g)
def chuf(t,d,g=.25):[AT(t+i*.24,noise(.14,200,1400)*np.exp(-T(.14)*14),g) for i in range(int(d/.24))]

def hit(x,g=1):AT(x-.12,whoosh(),.5*g);AT(x,boom(),1.15*g);AT(x,thud(48,8),.9*g)
def paso(t,n,dt=.42,g=.4):[AT(t+i*dt,knock(),g) for i in range(n)]
def pub(x,d,g=.2):AT(x,crowd(d),g)
def lat(x,d,g=.7,dt=.5):[AT(x+i*dt,heart(),g) for i in range(max(1,int(d/dt)))]
def grieta(x,g=.5):AT(x,noise(.09,900,5000),g);AT(x+.07,noise(.06,600,3600),g*.8);AT(x+.12,knock(),g)
def rotor(t,d,g=.5):[AT(t+i*.085,thud(70,22),g*np.sin(np.pi*min(1,max(0,i*.085/d)))) for i in range(int(d/.085))]
def tic(t,n,dt=.5,g=.3):[AT(t+i*dt,noise(.012,2500,9000)*np.exp(-T(.012)*300),g) for i in range(n)]
def moto(t,d=1.4,g=.3,a=62,z=120):
    x=T(d);f=a+(z-a)*(x/d)**.7+7*np.sin(2*np.pi*3*x);p=2*np.pi*np.cumsum(f)/sr;AT(t,(np.sign(np.sin(p))*.5+np.sin(p*.5)+.5*noise(d,90,700)[:len(x)])*np.minimum(1,x/.12)*np.minimum(1,(d-x)/.35),g)
def frena(t,g=.16):x=T(.5);AT(t,np.sin(2*np.pi*(1500*x-500*x*x))*np.exp(-x*4),g)
def aire(t,d,g=.1,lo=80,hi=420):AT(t,noise(d,lo,hi)*np.minimum(1,np.minimum(T(d),d-T(d))/.4),g)
def lvl(x,n):
    r=[660,594,495,440,330][n-1];hit(x,1.15+.18*n)
    for i,m in enumerate((1,1.25,1.5,2) if n<4 else (1,1.189,1.5,2)):AT(x+.05+i*.085,bell(r*m),.15)
    AT(x+.1,horn([(33,40,45,49),(33,40,45,48),(28,35,40,43),(26,33,38,41),(21,28,33,36)][n-1],1.3),.3+.05*n)
def menos(x,g=.5):AT(x,thud(90,7),g);AT(x+.12,thud(60,6),g)
def real(x,names,g,dt):[RS(x+i*dt,n,g) for i,n in enumerate(names)]
def pasos(x,n,dt=.42,g=.4,s='concrete'):[RS(x+i*dt,f'footstep_{s}_00{i%5}',g*(1 if i%2 else .85)) for i in range(n)]
def toc(x,n=3,g=.9):[(RS(x+i*.21,f'impactWood_heavy_00{i%5}',g),AT(x+i*.21,thud(85,14),.5*g)) for i in range(n)]
def teclas(x,n,dt=.13,g=.3):[RS(x+i*dt,f'typewriter-{1+i%5}',g,.3) for i in range(n)]
def bala(x,n,dt=.14,g=.35):[RS(x+i*dt,f'gunshot-{1+i%4}',g,.5) for i in range(n)]
def estalla(x,g=1):RS(x,'ground_slam-3',.9*g);RS(x,'thunder-1',.5*g,1.6);expl(x,.8*g)
def silba(x,d=.8,g=.14):z=T(d);AT(x,np.sin(2*np.pi*(1900*z-480*z*z/d))*np.minimum(1,z/.1)*(.35+.65*z/d),g)
def esp(x,g=.5,i=0):RS(x,f'impactMetal_light_00{i%5}',g);AT(x,bell(1400+90*(i%4)),.05*g)
def mar(x,d,g=.22,i=1):RS(x,f'ocean_wave-{i}',g,d)
def gente(x,d,g=.4):RS(x,'crowd-1',g,d);AT(x,crowd(d),.16*g)
def cab(t,d,g=.22):aire(t,d,g,60,320);RS(t,'airplane-1',g*.6,d)
def lluvia(t,d,g=.3):aire(t,d,g,1200,5200);viento(t,d,g*1.1)
x=S['hook'];cab(x,W('hook','pero')-x);AT(x,whoosh(),.55);RS(x+.08,'card-slide-1',.9);hit(x+.1,.9);x=W('hook','a');RS(x,'ding-1',.35);RS(x+.3,'paper-2',.5);x=W('hook','ella');RS(x+.25,'card-slide-4',.8);RS(x+.5,'clothBelt',.7);x=W('hook','cree');RS(x,'pop-2',.7);AT(x+.1,harp(),.3);[AT(x+.25+i*.3,bell(1040),.1) for i in range(4)];RS(x+.3,'laugh-1',.16,.9);x=W('hook','pero');AT(x,thud(40,4),.8);lat(x,W('hook','tengo')-x,1,.42);x=W('hook','tengo');RS(x,'page_turn-2',.8);hit(x+.02,1);hit(W('hook','bomba'),2);RS(W('hook','bomba'),'gasp-1',.5);AT(W('hook','bomba'),horn((16,22,28),1.3),.5);tic(W('hook','bomba')+.15,3,.25,.6)
x=S['pide'];RS(x,'cash-1',.7);RS(x+.1,'card-shuffle',.5);AT(W('pide','fortuna'),harp(),.3);x=W('pide','y');d_=e_('pide')-x;[(RS(x+i*d_*.16+.14,f'impactSoft_heavy_00{i}',1),AT(x+i*d_*.16+.14,thud(70,10),.8)) for i in range(4)]
x=S['truco'];[RS(x+i*.1,f'pop-{1+i%5}',.35) for i in range(5)];tic(x,3,.3,.35);x=W('truco','para');RS(x,'cloth2',.9);viento(x,2.6,.4);AT(x,whoosh(),.5);RS(W('truco','rehenes')-.05,'gasp-2',.5);hit(W('truco','rehenes'),1.2);x=W('truco','y');RS(x+.2,'cloth3',.7);z=x+(e_('truco')-x)*.45;hit(z,1.3);RS(z,'error_004',.35)
x=S['baja'];RS(x,'airplane-2',.6,1.5);z=x+(W('baja','y')-x)*.75;RS(z,'car_crash-1',.1,.5);frena(z,.16);AT(z,thud(50,6),.9);x=W('baja','y');RS(x+.15,'handleCoins2',.8);AT(x+.2,thud(60,8),.9);RS(x+.25,'cash-1',.35);x=W('baja','los');pasos(x,8,.18,.5,'concrete');gente(x,1.6,.25);RS(x+.2,'crickets-1',.25,1.5);x=W('baja','creen');[RS(x+.1+i*.28,f'impactMetal_light_00{i%5}',.5) for i in range(4)];RS(x,'pop-1',.5);AT(W('baja','falla'),bell(440),.14)
x=S['vuela'];cab(x,1.2);hit(W('vuela','ordenas'),1);x=W('vuela','despegar');RS(x,'airplane-2',.9,1.8);aire(x,1.6,.5,60,900);AT(x,boom(),.8);AT(x,horn((28,35,40,44),1.4),.4)
x=S['solo'];RS(x+.22,'doorClose_1',1.2);hit(x+.27,1.2);RS(x+.6,'metalLatch',.9);RS(x+.75,'impactWood_heavy_001',.5);x=W('solo','te');RS(x+.1,'handleCoins',.7);[RS(x+.35+i*.3,f'cloth{1+i%4}',.8) for i in range(4)];lat(x,W('solo','y')-x,.7,.5);x=W('solo','y');RS(x,'creak1',.9);RS(x+.15,'impactMetal_heavy_001',.9);lluvia(x,W('solo','en')-x,.45);AT(x+.1,whoosh(),.8);x=W('solo','en');RS(x,'airplane-1',.8,1.6);lluvia(x,e_('solo')-x,.35);RS(x+(e_('solo')-x)*.5,'thunder-1',.9,1.8);hit(x,1.3)
x=S['salto'];lluvia(x,D['salto'],.4);AT(x,thud(40,4),.7);x=W('salto','llueve');RS(x,'rain-1',.5,1.4);RS(x+.1,'thunder-1',.5,1.5);x=W('salto','y');[RS(x+.15+i*.5,'impactMetal_light_001',.7) for i in range(3)];lat(x,W('salto','saltas')-x,1,.45);x=W('salto','saltas');hit(x,1.9);AT(x,whoosh(),1);aire(x,e_('salto')-x+.2,.7,150,2200)
x=S['giro'];aire(x,W('giro','era')-x,.5,150,2200);RS(W('giro','era')-.3,'beltHandle1',.7);x=W('giro','era');RS(x+.3,'impactSoft_heavy_000',1);hit(W('giro','práctica'),1.5);RS(W('giro','práctica')+.1,'error_005',.4);x=W('giro','estaba');[RS(x+i*.13,f'cloth{1+i%4}',.45) for i in range(6)];hit(W('giro','cosido'),1.2);x=W('giro','jamás');aire(x,e_('giro')-x,.9,200,3200);silba(x,e_('giro')-x,.1);hit(x,1.3);AT(e_('giro')-.05,thud(36,5),1.2);RS(e_('giro')-.05,'impactWood_heavy_000',.8)
x=S['busca'];RS(x,'crickets-1',.4,2);pasos(x,6,.27,.5,'grass');RS(x+.3,'dog-1',.35);RS(x,'helicopter-1',.3,1.6);x=W('busca','cuarenta');d_=W('busca','y',1)-x;tic(x,int(d_/.1),.1,.45);hit(W('busca','años'),1);x=W('busca','y',1);RS(x+.1,'dig-1',.8);AT(W('busca','billetes'),harp(),.35);x=W('busca','que');RS(x,'water_flow-1',.3,2.4);RS(x+.2,'bird-1',.35,1.2);RS(x+.3,'gasp-2',.4);RS(x+.1,'card-shuffle',.5);AT(W('busca','niño'),bell(660),.2)
x=S['fin'];viento(x,2,.35);RS(x,'cloth4',.5);RS(x+.3,'crow-1',.3);AT(x,bell(220),.25);x=W('fin','nadie');z=x+(W('fin','quizás')-x)*.35+.1;RS(z,'impactWood_heavy_002',1);hit(z,1.3);x=W('fin','quizás');cab(x,e_('fin')-x);RS(x,'ding-1',.4);z=x+(e_('fin')-x)*.55;RS(z,'card-slide-1',.8);AT(z,whoosh(),.4);lat(x,e_('fin')-x,.8,.42)
