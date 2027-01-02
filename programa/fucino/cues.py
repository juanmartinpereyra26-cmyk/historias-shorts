BPM=100;ORG=.36;DRUM=1.15;A=[[28,35,40],[24,31,40],[31,38,43],[26,33,42]]
e_=lambda l:S[l]+D[l]
quiet=[(W('hook','pero'),W('hook','lo')),(S['chiste'],W('chiste','o')),(W('chiste','o')+.1,W('duda','los')),(W('furia','piensa'),e_('furia')),(W('triton','toca')-.4,W('triton','toca')),(W('pelea','que'),W('pelea','los',1)),(W('fin','porque'),e_('fin'))]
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
x=S['hook'];mar(x,3,.2);hit(x+.02,1);RS(x,'creak1',.5);RS(x+.1,'chain-1',.5);pasos(x+.1,5,.2,.5,'wood');RS(x+.05,'gasp-1',.5);x=W('hook','te',1);RS(x,'whip-1',.4);AT(x,whoosh(),.5);RS(x+(W('hook','y')-x)*.55,'impactMetal_heavy_001',.7);x=W('hook','y');RS(x,'drum-1',.7);hit(W('hook','mueres'),1.7);lat(W('hook','mueres'),.9,.9,.4);x=W('hook','para');RS(x,'clap-1',.45,1.6);RS(x,'trumpet-2',.3,1.5);gente(x,1.7,.4);x=W('hook','pero');AT(x,harp(),.25);RS(W('hook','chiste'),'laugh-1',.5,1.8);AT(W('hook','malísimo'),bell(330),.16);x=W('hook','lo');hit(x,1.5);[esp(x+.15+i*.13,.5,i) for i in range(7)];AT(x,horn((16,23,28),1.5),.4)
x=S['regla'];RS(x,'impactMetal_medium_000',.5);AT(x+.1,bell(440),.14);RS(x+(W('regla','eres')-x)*.6+.05,'impactWood_heavy_001',.7);x=W('regla','eres');RS(x,'chain-2',.6);RS(x,'creak2',.5);hit(W('regla','condenado'),1.3);x=W('regla','y');RS(x,'impactMining_000',.7);hit(x+.05,.9);x=W('regla','si');AT(x,whoosh(),.4);hit(W('regla','mueres'),1.5);x=W('regla','y',1);esp(x,.6);hit(W('regla','también'),1.9);AT(W('regla','también'),bell(165),.3)
x=S['gente'];gente(x,3,.55);RS(x,'seagull-1',.25,1.2);x=W('gente','como');RS(x,'applause-1',.45,2);RS(x,'trumpet-1',.3,1.5);[AT(x+.1+i*.25,thud(70,10),.6) for i in range(5)];x=W('gente','y');mar(x,2.4,.25,2);RS(x,'creak3',.45);RS(W('gente','eres'),'bell-1',.3);hit(W('gente','partido'),1.4)
x=S['agua'];mar(x,2.4,.35,3);RS(x+.1,'water_flow-1',.25,2);AT(W('agua','saltas'),harp(),.22);hit(W('agua','imposible'),1.3);x=W('agua','hay');RS(x,'drum-3',.4);pasos(x+.1,6,.25,.35,'wood');[esp(x+.3+i*.5,.35,i) for i in range(4)];x=W('agua','y',1);RS(x,'creak1',.8);RS(x+.25,'creak3',.7);RS(x+.1,'cloth2',.3);x=W('agua','te');RS(x,'metalLatch',.9);lat(x,e_('agua')-x,1,.36);pitido(x+.1,.9,.025)
x=S['saludo'];mar(x,2.6,.25,4);RS(x,'trumpet-3',.35,1.8);RS(x+.3,'drumroll-1',.3,2);x=W('saludo','y');gente(x,2,.5);[RS(x+i*.11,f'impactMetal_light_00{i%5}',.35) for i in range(6)];x=W('saludo','los');[(hit(x+i*.16,.8),AT(x+i*.16,whoosh(),.3)) for i in range(3)];x=W('saludo','te');gente(x,1.6,.8);hit(W('saludo','saludan'),1.8);AT(W('saludo','saludan'),horn((28,35,40,44),1.5),.4)
x=S['chiste'];RS(x,'wind-2',.3,1.8);RS(x+.35,'seagull-3',.4,.9);AT(W('chiste','el')-.15,noise(.05,600,2400),.2);x=W('chiste','el');tic(x,6,.36,.35);AT(W('chiste','sonríe'),bell(392),.14);x=W('chiste','y');lat(x,W('chiste','o')-x,.9,.42);x=W('chiste','o');RS(x,'pop-2',.9);AT(x+.34,knock(),.6);AT(x+.48,knock(),.6);AT(x+.66,bell(1040),.12);RS(x+.5,'laugh-2',.35,1)
x=S['duda'];RS(x+.05,'gasp-2',.5);RS(x+.1,'pop-1',.4);x=W('duda','cómo');[RS(x+i*.1,f'pop-{1+i%5}',.3) for i in range(5)];tic(x,5,.3,.35);AT(x+(W('duda','los')-x)*.62,bell(880),.25);x=W('duda','los');hit(x,1.1);gente(x,2,.7);RS(x,'applause-1',.4,2);AT(x,harp(),.4);RS(x+.05,'trumpet-1',.3,1.3);x=W('duda','bajan');d_=W('duda','se')-x;[RS(x+i*d_*.11+.55,f'splash-{1+i%5}',.45) for i in range(6)];x=W('duda','se');RS(x,'cloth2',.5);AT(x,harp(),.28);x=W('duda','y');[AT(x+i*.19,pluck(m),.3) for i,m in enumerate((64,67,71,67,72,71,67,64)) if x+i*.19<e_('duda')+.1];RS(x,'clap-2',.35,1.4);RS(x,'laugh-1',.3,1.4)
x=S['furia'];AT(x+.1,harp(),.14);menos(x+(W('furia','piensa')-x)*.45,.8);hit(W('furia','sonrisa'),1);x=W('furia','piensa');RS(x,'pop-3',.5);lat(x,1.6,1,.42);hit(W('furia','todos'),1);x=W('furia','con');RS(x,'campfire-1',.9,1.6);RS(x,'thrusterFire_000',.35,1.2);AT(x,boom(),1.1);AT(x,horn((16,22,28),1.6),.45)
x=S['corre'];AT(x,whoosh(),.7);RS(x+.1,'cloth2',.6);hit(W('corre','trono')+.25,1.2);x=W('corre','y');pasos(x,9,.17,.6,'grass');RS(x+.2,'chain-1',.3);x=W('corre','cojeando');[RS(x+i*.3,'footstep_grass_001',.8) for i in range(5)];[RS(x+.11+i*.3,'impactSoft_heavy_001',.4) for i in range(5)];RS(x+.2,'breath-1',.5,1);esp(x+.8,.5,2);x=W('corre','el');AT(x,horn((28,35,40,44,47),1.7),.5);RS(x,'handleCoins',.5);hit(x,.9);x=W('corre','persiguiendo');pasos(x,7,.17,.6,'grass');[AT(x+i*.17,pluck(m),.28) for i,m in enumerate((60,64,60,64,62,65,62,65))];RS(x+.2,'laugh-2',.45,1.3);mar(x,1.6,.3)
x=S['triton'];RS(x,'water_flow-2',.6,2.4);aire(x,2.2,.3,40,160);[AT(x+.2+i*.3,thud(40,5),.9) for i in range(6)];x=W('triton','una');RS(x,'creak2',.7);[RS(x+i*.24,f'impactWood_light_00{i%5}',.5) for i in range(9)];[RS(x+.12+i*.48,f'impactMetal_light_00{i%5}',.35) for i in range(5)];RS(W('triton','estatua'),'splash-2',.8);x=W('triton','y',1);AT(x,harp(),.4);AT(x,bell(660),.2);x=W('triton','toca');RS(x,'trumpet-2',.7,1.7);AT(x,horn((28,35,40),1.6),.7);AT(x,boom(),.9)
x=S['pelea'];lat(x,W('pelea','peleas')-x,1,.4);RS(W('pelea','peleas')-.35,'whip-1',.35);x=W('pelea','peleas');z=x+(W('pelea','y')-x)*.4;RS(z,'impactWood_heavy_000',1.2);RS(z+.05,'impactWood_heavy_003',1.1);RS(z,'splash-4',.9);expl(z,1);x=W('pelea','y');[RS(x+.05+i*.22,f'impactMetal_heavy_00{i%5}',.5) for i in range(9)];[esp(x+.16+i*.22,.45,i) for i in range(8)];gente(x,2.4,.6);[AT(x+i*.3,thud(60,8),.8) for i in range(8)];x=W('pelea','que');mar(x,2.4,.4,1);RS(x+.2,'breath-2',.5,1.4);RS(x,'campfire-2',.25,2);x=W('pelea','los',1);RS(x,'chain-2',.7);RS(x+.15,'impactMetal_medium_003',.6);hit(x,1);gente(x,1.9,.7);AT(x,harp(),.4);AT(x,horn((28,35,40,44),1.5),.35)
x=S['dato'];mar(x,2,.3,2);RS(x+.1,'impactWood_medium_002',.5);AT(x,harp(),.25);x=W('dato','y');RS(x,'switch3',.6);[AT(x+i*.09,noise(.02,2000,7000),.1) for i in range(26)];RS(x+.3,'trumpet-3',.16,1.5);x=W('dato','solo');RS(x,'page_turn-2',.7);RS(x+.15,'paper-2',.5);z=x+(e_('dato')-x)*.55;RS(z,'impactSoft_heavy_000',1);hit(z,1.1)
x=S['fin'];RS(x+.1,'pop-1',.6);x1=x+(W('fin','porque')-x);RS(x+(x1-x)*.45,'pop-3',.6);RS(x+(x1-x)*.5,'laugh-1',.35,1.2);RS(x+(x1-x)*.7,'pop-2',.6);x=W('fin','porque');mar(x,1.6,.2);RS(x,'creak1',.45);pasos(x,4,.2,.5,'wood');RS(x+.4,'gasp-1',.5);lat(x,e_('fin')-x,.9,.36)
