BPM=100;ORG=.36;DRUM=1.15;A=[[28,35,40],[24,31,40],[31,38,43],[26,33,42]]
e_=lambda l:S[l]+D[l]
quiet=[(W('hook','y',1),W('hook','menos')),(W('casa','y'),e_('casa')),(W('n1c','vuelves'),e_('n1c')),(W('n2b','y'),e_('n2b')),(W('n3b','y'),e_('n3b')),(W('n4b','y'),e_('n4b')),(W('n5b','el'),e_('n5b')),(W('giro','tenía'),e_('giro')),(W('dato','quizás'),e_('dato')),(W('fin','y'),e_('fin'))]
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
x=W('hook','un');silba(0,x+.02,.16);bala(.1,4,.17,.25);aire(0,2,.1);estalla(x,1.1);AT(x,horn((16,23,28),1.6),.42);RS(x+.3,'impactSoft_heavy_001',.7);[RS(x+.5+i*.11,f'impactMining_00{i}',.25) for i in range(4)]
x=W('hook','bienvenido');[RS(x+.1+i*.14,f'impactMetal_medium_00{i}',.4) for i in range(5)];AT(x+.1,bell(330),.14);x=W('hook','y',1);RS(x,'crickets-1',.25,2.6);RS(x,'clock_tick-1',.3,2.4);hit(W('hook','menos'),1.2);lat(W('hook','menos'),1,.9,.45)
x=S['casa'];RS(x,'traffic-1',.1,2);AT(x,harp(),.26);x=W('casa','en');[RS(x+.1+i*.13,f'paper-{1+i%5}',.45) for i in range(4)];AT(x+.3,bell(196),.18);x=W('casa','y');RS(x,'car_start-1',.18,2);AT(x+.1,bell(262),.2);x=W('casa','no');RS(x,'cloth2',.5);lat(x,e_('casa')-x,.8,.55)
x=S['n1'];lvl(x,1);x=W('n1','botas');RS(x,'dropLeather',.8);RS(x+(W('n1','y')-x)*.5,'impactMetal_light_000',.7);x=W('n1','y');RS(x,'impactWood_medium_002',.5);hit(W('n1','obedecer'),1.7)
x=S['n1b'];pasos(x+.1,8,.16,.55,'grass');RS(x,'breath-1',.35,1);RS(W('n1b','caes'),'impactSoft_heavy_002',1);RS(W('n1b','caes')+.05,'squish-1',.5);x=W('n1b','pero');RS(x,'bird-1',.2,1.5);AT(x,harp(),.22);x=W('n1b','y');RS(x,'laugh-1',.3,1.6);AT(x,harp(),.25)
x=S['n1c'];RS(x,'wind-1',.3,2.6);RS(x,'crickets-2',.2,2.2);pasos(x+.2,6,.34,.4,'grass');RS(x+.9,'twig_snap-1',.4);x=W('n1c','avancen');RS(x-.05,'whip-1',.3);bala(x+.15,7,.15,.4);estalla(x+.45,.7);pasos(x,6,.14,.4,'grass');x=W('n1c','vuelves');RS(x,'wind-2',.4,2);pasos(x+.2,3,.5,.4,'grass');x=W('n1c','y');RS(W('n1c','lucas'),'impactMetal_heavy_003',.45);AT(W('n1c','lucas'),bell(165),.34);AT(W('n1c','no'),thud(45,5),1)
x=S['n2'];lvl(x,2);x=W('n2','ahora');hit(x,.9);RS(x,'whip-1',.35);x=W('n2','nueve');[pasos(x+.03*k,8,.27,.28,'concrete') for k in range(3)];RS(x,'drumroll-1',.28,2)
x=S['n2b'];d_=(W('n2b','y')-x)*.085;[RS(x+i*(W('n2b','y')-x)*.085,f'pop-{1+i%5}',.35) for i in range(9)];AT(x,harp(),.2);x=W('n2b','y');RS(x,'campfire-1',.45,3.2);RS(x,'crickets-3',.16,3);lat(W('n2b','prometes'),1,.6,.6)
x=S['n3'];lvl(x,3);x=W('n3','más');[RS(x+.12+i*.5,'footstep_concrete_000',.7) for i in range(4)];[RS(x+.14+i*.5,'impactSoft_heavy_000',.5) for i in range(4)];hit(x,.9);RS(x,'drum-1',.5)
x=S['n3b'];RS(x,'paper-2',.5);RS(x+.2,'pencil-1',.5,1);x=W('n3b','equivocado');hit(x,1.5);estalla(x+.15,.35);x=W('n3b','y');RS(x,'rain-1',.3,4);AT(x,bell(196),.24);x=W('n3b','escribes');RS(x,'pencil-1',.5,1.2);[RS(x+.15+i*.13,f'card-slide-{1+i%8}',.4) for i in range(11)];AT(W('n3b','once'),thud(45,5),1);AT(W('n3b','once'),horn((16,23,27),1.7),.36)
x=S['n4'];lvl(x,4);x=W('n4','miles');hit(x,1.2);[[RS(x+.25*i+.02*k,f'footstep_concrete_00{k}',.32) for k in range(4)] for i in range(7)];AT(x,horn((28,35,40,44),1.4),.38);x=W('n4','ya');RS(x,'phone_ring-1',.12,1);RS(x+.5,'porcelain-1',.35);x=W('n4','hay',1);RS(x,'paper-3',.55);RS(W('n4','café'),'porcelain-2',.5);RS(W('n4','fichas'),'chip-lay-1',.7)
x=S['n4b'];RS(x+.1,'impactWood_light_001',.3);RS(W('n4b','ficha'),'chips-collide-1',.7);x=W('n4b','se');RS(W('n4b','apaga'),'switch12',.9);AT(W('n4b','apaga'),thud(45,5),1);x=W('n4b','y');RS(x,'wind-3',.35,2.5);[AT(x+.2+i*.16,bell(520*.92**i),.07) for i in range(9)];AT(W('n4b','llamaban'),horn((16,23,27),1.4),.32)
x=S['n5'];lvl(x,5);x=W('n5','medallas');real(x,['handleCoins','metalClick','handleCoins2'],.45,.2);RS(x,'airplane-1',.4,2);x=W('n5','un');RS(x,'crowd-1',.4,2.6);RS(x,'applause-1',.4,2.5);RS(x,'trumpet-1',.25,1.5);AT(x,horn((28,35,40,44,47),1.7),.45);hit(x,.9)
x=S['n5b'];RS(x+.05,'pencil-1',.6,1.1);RS(x+.9,'phone_ring-3',.1,.8);x=W('n5b','pero');RS(x,'page_turn-2',.5);lat(x,W('n5b','el')-x,1,.42);hit(W('n5b','apellido'),1.4);x=W('n5b','el');AT(x,thud(42,4),1.1);AT(x,horn((16,22,28),1.6),.44);pitido(x+.3,1.1,.03);x=W('n5b','es');AT(x,bell(262),.3);hit(W('n5b','hijo'),1.3)
x=S['giro'];real(x,['chain-1','chain-2'],.45,.35);x=W('giro','rompió');RS(x+.05,'impactMetal_heavy_000',.9);hit(x+.05,1.5);x=W('giro','un');RS(x,'generator-1',.15,2.2);AT(x,horn((16,23,28),1.5),.3);x=W('giro','vio');[RS(x+.1+i*.55,'alarm-1',.28,.5) for i in range(5)];[AT(x+.15+i*.2,thud(70,8),.8) for i in range(5)];hit(W('giro','misiles'),1.4);x=W('giro','tenía');lat(x,W('giro','y')-x,1.1,.36);RS(x,'clock_tick-2',.3,1.5);x=W('giro','y');RS(x,'switch3',.7);RS(x+.1,'breath-2',.3,.8);AT(W('giro','error'),bell(330),.28)
x=S['dato'];AT(x,harp(),.34);RS(x,'bird-2',.3,2);RS(x+.3,'wind-4',.18,2);x=W('dato','si');aire(x,2,.15,60,300);[AT(x+.25+i*.16,thud(50,6),.6) for i in range(8)];lat(x,1.6,.8,.42);x=W('dato','quizás');RS(x,'wind-2',.35,2.6);AT(x,bell(220),.24);hit(W('dato','aquí'),1.1)
x=S['fin'];RS(x,'crickets-1',.18,2.5);RS(W('fin','ata'),'handleSmallLeather',.7);RS(W('fin','botas'),'beltHandle1',.5);x=W('fin','y');aire(x,1.6,.12);bala(x+.1,4,.2,.25);silba(x+.15,max(.6,e_('fin')-x-.15),.15);lat(x,e_('fin')-x,.9,.36)
