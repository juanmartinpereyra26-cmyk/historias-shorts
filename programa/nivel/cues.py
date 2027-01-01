BPM=96;ORG=.36;DRUM=1.05;A=[[33,40,45],[29,36,41],[26,33,38],[28,35,40]]
e_=lambda l:S[l]+D[l]
quiet=[(W('hook','pero'),W('hook','este')),(W('casa','y'),e_('casa')),(S['n1b'],e_('n1b')),(S['n2b'],e_('n2b')),(W('n2c','y',1),e_('n2c')),(W('n4b','y'),e_('n4b')),(W('n5b','ni'),e_('n5b')),(W('n5c','hasta'),e_('n5c')),(W('giro','elijan'),e_('giro')),(S['fin'],W('fin','una'))]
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
moto(0,1.5,.42,60,135);hit(0,1.5);AT(0,horn((21,28,33),1.5),.45);x=W('hook','dinero');AT(x,coin(),.24);AT(x+.1,coin(),.18);AT(x+.24,pop(),.3);x=W('hook','sube');AT(x-.1,whoosh(),.5);moto(x+.25,max(.9,W('hook','pero')-x-.1),.38,70,190);x=W('hook','pero');menos(x,.8);lat(x+.2,W('hook','este')-x-.2,.8,.45);x=W('hook','este');[AT(x+.1+i*.16,bell(330*1.19**i),.14) for i in range(5)];x=W('hook','y');paso(x,6,.14,.5);hit(W('hook','salida'),1.9);AT(W('hook','salida'),horn((21,27,33),1.3),.42)
x=S['casa'];aire(x,e_('casa')-x,.1,80,300);AT(x,bell(220),.16);x=W('casa','tu');lat(x,1.2,.5,.6);x=W('casa','y');AT(x,knock(),.4);AT(x+.1,whoosh(),.3);pitido(x+.35,max(.6,e_('casa')-x-.35),.02);x=W('casa','agua');AT(x,bell(196),.28);AT(x,pop(),.2)
x=S['n1'];lvl(x,1);x=W('n1','te');AT(x,pop(),.4);AT(x+.15,ding(),.22);moto(x+.7,.9,.2,70,140);x=W('n1','solo');tic(x,5,.3,.3);pitido(x+.3,.12,.05);pitido(x+.55,.12,.05)
x=S['n1b'];AT(x,harp(),.28);AT(x+.2,bell(523),.14)
x=S['n1c'];aire(x,2.6,.14);AT(x,whoosh(),.3);moto(x+.9,1.6,.22,45,70);x=W('n1c','el');hit(x,1.7);[AT(x+.08+i*.09,knock(),.5) for i in range(4)];x=W('n1c','y');lat(x,e_('n1c')-x,1,.42);AT(x+.5,whoosh(),.5);AT(x+.62,thud(60,7),.9)
x=S['n2'];lvl(x,2);x=W('n2','cuatro');AT(x,coin(),.28);AT(x+.12,coin(),.24);AT(x+.24,coin(),.2);AT(x+.1,harp(),.24);x=W('n2','ahora');AT(x,horn((33,40,45,49),1.1),.34);pub(x,2,.2)
x=S['n2b'];menos(x,.7);AT(W('n2b','es',1),horn((21,27),1.3),.3);lat(x+.3,e_('n2b')-x-.3,.9,.5)
x=S['n2c'];viento(x,2.4,.4);paso(x,6,.3,.3);x=W('n2c','te',1);[AT(x+.2+i*.16,knock(),.4) for i in range(4)];AT(x+.85,thud(55,6),1);x=W('n2c','y',1);viento(x,2.6,.5);hit(W('n2c','no'),1.6);AT(W('n2c','no'),horn((21,24,28),2),.38)
x=S['n3'];lvl(x,3);x=W('n3','tienes');marcha(x,5,.25,.4);x=W('n3','y');AT(x,pop(),.3);x=W('n3','dos');AT(x,coin(),.24);menos(x+.5,.5)
x=S['n3b'];moto(x,2.2,.3,40,62);viento(x,1.8,.3);x=W('n3b','y');[AT(x+.25+i*.12,thud(75-i*6,9),.7) for i in range(5)];x=W('n3b','pagas');hit(x,2);AT(x,horn((21,27,33),1.6),.5)
x=S['n4'];lvl(x,4);x=W('n4','una');AT(x,harp(),.4);AT(x,horn((33,40,45,49),1.4),.4);pub(x,1.8,.16);x=W('n4','casa');AT(x,pop(),.4);AT(W('n4','camionetas'),pop(),.4);AT(W('n4','oro'),coin(),.3)
x=S['n4b'];AT(x,harp(),.26);aire(x,2.5,.06,900,4000);x=W('n4b','y');AT(x,bell(196),.25);AT(W('n4b','no'),thud(50,6),.9)
x=S['n4c'];AT(x,whoosh(),.5);AT(x+.35,knock(),.7);AT(x+.5,knock(),.7);x=W('n4c','los',1);rotor(x,1.5,.35);x=W('n4c','y');lat(x,e_('n4c')-x,1,.44);AT(W('n4c','quiere'),horn((28,27,21),1.5),.42)
x=S['n5'];lvl(x,5);x=W('n5','más');[AT(x+i*.14,coin(),.2) for i in range(6)];x=W('n5','ganaste');hit(x,1.3);AT(x,horn((33,40,45,49,52),1.6),.5);AT(x,harp(),.45);pub(x,1.8,.22)
x=S['n5b'];AT(x,thud(45,5),1);pub(x,1.5,.1);x=W('n5b','ni');aire(x,e_('n5b')-x,.14,1200,6000);AT(x+.2,bell(165),.34);AT(x+1.1,bell(165),.26)
x=S['n5c'];viento(x,2.6,.4);x=W('n5c','hasta');paso(x,max(2,int((W('n5c','hasta')-x+1.6)/.5)),.5,.35);lat(x,e_('n5c')-x-.2,1,.4);x=W('n5c','hasta',1);AT(x-.2,clang(),.16);hit(x,1.8)
x=S['giro'];AT(x,harp(),.3);AT(x+.5,clang(),.2);x=W('giro','a');AT(x,clang(),.16);aire(x,3,.08);x=W('giro','cadena');hit(x,2);AT(x+.1,clang(),.2);AT(x,horn((21,27,33),1.9),.5);x=W('giro','y');AT(x,noise(.3,2000,7000)*np.exp(-T(.3)*9),.12);AT(W('giro','elijan'),bell(330),.24);AT(W('giro','diferente'),horn((33,40,45),1.6),.24)
x=S['dato'];[AT(x+i*.07,pop(),.14) for i in range(12)];hit(W('dato','diecisiete'),1.7);AT(W('dato','diecisiete'),horn((21,24,28),1.6),.42);hit(W('dato','y'),1.3);AT(W('dato','veinte'),clang(),.22)
x=S['fin'];aire(x,2.6,.08);x=W('fin','una');moto(x,max(1,W('fin','frena')-x+.3),.3,120,70);frena(W('fin','frena'));x=W('fin','al');lat(x,e_('fin')-x,.9,.42);moto(e_('fin')-.9,1,.34,50,60)
