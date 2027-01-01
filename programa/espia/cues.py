BPM=92;ORG=.36;DRUM=1;A=[[31,38,46],[27,34,43],[24,31,39],[26,33,42]]
e_=lambda l:S[l]+D[l]
quiet=[(W('hook','y'),W('hook','traicionas')),(W('casa','y'),e_('casa')),(W('n1c','y'),e_('n1c')),(W('n2b','sin'),e_('n2b')),(W('n3c','y'),e_('n3c')),(W('n4b','y'),e_('n4b')),(W('n5','la'),W('n5','está')),(W('n5b','y'),e_('n5b')),(W('cae','y'),e_('cae')),(W('giro','era'),e_('giro')),(S['fin'],e_('fin'))]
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
toc(0,3,1);hit(0,1.2);toc(1.0,3,.8);AT(0,horn((19,26,31),1.6),.4);RS(.55,'chain-1',.35);RS(1.5,'chain-2',.25)
x=W('hook','ese');RS(x-.1,'creak1',.5);hit(x,.8);RS(x+.25,'page_turn-1',.5);RS(x+.7,'pencil-1',.35,.8);x=W('hook','son');[RS(x+.1+i*.14,f'switch{i+1}',.4) for i in range(5)];AT(x+.1,bell(311),.16);x=W('hook','y');lat(x,W('hook','traicionas')-x,1,.45);hit(W('hook','traicionas'),1.9);AT(W('hook','traicionas'),horn((19,25,31),1.5),.45);RS(W('hook','traicionas'),'camera-2',.5)
x=S['casa'];RS(x,'clock_tick-1',.14,2.2);AT(x,harp(),.25);x=W('casa','en');RS(x,'wind-1',.3,2);hit(x+.4,.9);RS(x+.5,'impactMetal_heavy_002',.35);x=W('casa','tu',1);RS(x-.1,'siren-1',.3,1.5);pasos(x,7,.17,.5);RS(x+.3,'dog-1',.35);x=W('casa','y');RS(x+.1,'gate-1',.6,1.4);RS(x+.75,'impactMetal_heavy_000',.6);AT(x+.75,thud(45,5),.9)
x=S['n1'];lvl(x,1);x=W('n1','firmas');RS(x-.05,'page_turn-2',.45);RS(x+.15,'pencil-1',.5,1.1);x=W('n1','eliges');teclas(x+.2,6,.15,.35);x=W('n1','solo');RS(x,'glass_001',.3);aire(x,2,.07);RS(x+.3,'laugh-1',.1,1.2)
x=S['n1b'];RS(x-.1,'doorOpen_1',.6);pasos(x+.3,5,.27,.35,'wood');AT(x+.4,harp(),.25);x=W('n1b','y');AT(x,harp(),.34);AT(x,bell(587),.14);RS(x,'cloth2',.4)
x=S['n1c'];RS(x,'rain-1',.18,2.4);RS(x+.15,'car_start-1',.25,1.8);pasos(x+.3,7,.28,.45);RS(W('n1c','llevan'),'doorClose_1',.6);x=W('n1c','y');RS(x,'creak2',.3);AT(x+.2,bell(196),.25);x=W('n1c','te');lat(x,e_('n1c')-x,1,.5)
x=S['n2'];lvl(x,2);x=W('n2','abres');RS(x,'hiss-1',.3,1.8);RS(x+.3,'paper-1',.5);RS(x+.9,'page_turn-3',.5);RS(W('n2','cierras'),'bookPlace1',.55);x=W('n2','nadie');real(x,['card-slide-1','card-slide-2','card-slide-3','card-slide-4','card-slide-5'],.45,.16);AT(x+.2,bell(622),.1)
x=S['n2b'];RS(x,'page_turn-4',.4);AT(x+.1,harp(),.22);x=W('n2b','sin');lat(x,e_('n2b')-x,.9,.48);[RS(x+.25+i*.28,'pencil-2',.4,.25) for i in range(3)];hit(W('n2b','culpable'),1.5)
x=S['n3'];lvl(x,3);x=W('n3','entras');RS(x-.1,'creak3',.5);pasos(x+.2,4,.45,.3,'wood');RS(x+.1,'clock_tick-2',.16,2);x=W('n3','un');RS(x+.25,'metalClick',.6);pitido(x+.5,.12,.05);x=W('n3','otro');RS(x,'paper-2',.6);RS(x+.45,'impactMetal_light_001',.5);pitido(x+.7,.12,.05)
x=S['n3b'];RS(x,'switch12',.5);aire(x,2.4,.1,600,3500);RS(W('n3b','besos'),'pop-1',.4);RS(W('n3b','peleas'),'dishes-1',.35,.7);RS(W('n3b','secretos'),'breath-1',.35,.8);x=W('n3b','y');RS(x,'paper-3',.4);lat(x,e_('n3b')-x,.8,.5);hit(W('n3b','escapar'),1.2)
x=S['n3c'];pasos(x,4,.24,.5);lat(x,1.4,1,.42);x=W('n3c','entonces');RS(x-.05,'phone_ring-1',.16,.5);RS(x+.3,'switch3',.6);x=W('n3c','y');RS(x+.1,'wind-2',.3,1.6);hit(W('n3c','desaparece'),1.5);RS(W('n3c','desaparece'),'doorClose_3',.6)
x=S['n4'];lvl(x,4);x=W('n4','ahora');hit(x,1);RS(x,'impactWood_medium_001',.6);AT(x,horn((31,38,43,47),1.3),.36);x=W('n4','auto');RS(x,'car_start-1',.4,1);RS(W('n4','oficina'),'bookPlace2',.6);x=W('n4','y');[RS(x+.1+i*.1,f'switch{i+1}',.35) for i in range(8)];RS(x+.2,'phone_ring-2',.14,1)
x=S['n4b'];RS(x+.1,'dishes-2',.35,1);RS(x+.5,'porcelain-1',.4);AT(x,harp(),.2);x=W('n4b','y');RS(x,'clock_tick-1',.25,2.4);RS(x+.6,'porcelain-2',.35);RS(W('n4b','plato'),'porcelain-3',.45);lat(x+.4,e_('n4b')-x-.4,.7,.55)
x=S['n5'];lvl(x,5);x=W('n5','te');RS(x+.2,'bookPlace3',.8);AT(x+.25,thud(60,8),.8);x=W('n5','la');RS(x,'creak1',.2,.8);RS(x+.1,'bookOpen',.6);x=W('n5','y');lat(x,W('n5','está')-x,1,.34);hit(W('n5','está'),2);AT(W('n5','está'),horn((19,25,31),1.8),.5);RS(W('n5','está'),'camera-3',.4)
x=S['n5b'];lat(x,W('n5b','y')-x,1,.44);RS(W('n5b','precio'),'impactMetal_heavy_001',.45);x=W('n5b','y');RS(x+.05,'pencil-1',.6,.9);hit(x+(e_('n5b')-x)*.7,1.8);RS(x+(e_('n5b')-x)*.7,'impactWood_heavy_002',.9)
x=S['cae'];RS(x,'hammer-1',.5);RS(x+.5,'hammer-2',.5);x=W('cae','el');RS(x,'impactMining_001',.6);expl(W('cae','cae'),.7);RS(W('cae','cae'),'crowd-1',.4,2.4);RS(x+.4,'applause-1',.3,2);x=W('cae','la');pasos(x,8,.14,.4,'concrete');[RS(x+.2+i*.3,f'page_turn-{1+i%5}',.4) for i in range(5)];x=W('cae','y');AT(x,bell(196),.28);pasos(x+.1,3,.4,.3);RS(W('cae','suyo'),'bookPlace1',.6)
x=S['giro'];AT(x,horn((19,26,31),1.8),.36);hit(x+.1,1);pasos(x+.3,5,.45,.28);x=W('giro','una');RS(x,'bookOpen',.6);RS(x+.4,'page_turn-5',.45);teclas(W('giro','quién'),6,.13,.35);x=W('giro','era');lat(x-.9,.9,1,.4);hit(W('giro','marido')-.1,2.1);AT(W('giro','marido')-.1,horn((19,25,28,31),2),.5)
x=S['dato'];[RS(x+i*.08,f'click{1+i%5}',.22) for i in range(12)];hit(W('dato','noventa'),1.5);RS(W('dato','noventa'),'switch7',.5);x=W('dato','ahora');RS(x,'crowd-1',.1,1.3);lat(W('dato','en'),e_('dato')-W('dato','en'),1,.46);AT(W('dato','toda'),horn((19,25,31),1.7),.34)
x=S['fin'];RS(x,'clock_tick-1',.18,2);RS(x+.2,'laugh-2',.1,1);x=W('fin','alguien');pasos(x-.3,3,.28,.4);toc(W('fin','golpea'),3,1);RS(W('fin','la'),'creak1',.5);toc(W('fin','puerta')+.1,3,.9)
