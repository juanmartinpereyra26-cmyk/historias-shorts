BPM=92;ORG=.36;DRUM=1.05;A=[[33,40,45],[29,36,41],[26,33,38],[28,35,40]]
e_=lambda l:S[l]+D[l]
quiet=[(W('avion','y'),e_('avion')),(S['oido'],W('ciudad','y')),(S['madre'],W('madre','que')),(W('jefe','y'),W('jefe','una')),(S['otra'],W('otra','otra')),(S['nube'],W('nube','me')),(W('escalera','pero'),W('escalera','corre')),(W('fin','porque'),e_('fin'))]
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
AT(0,horn((21,28,33),1.6),.5);hit(0,1.7);expl(.25,.8);x=W('hook','sobrevives');AT(x,horn((28,27,21),1.6),.35);x=W('hook','y');AT(x,pop(),.35);chuf(x,W('hook','otra')-x,.3);AT(x+.2,horn((45,49),.6),.18);x=W('hook','otra');expl(x,.9);hit(x,1.5)
x=S['sello'];AT(x,harp(),.32);paso(x+.2,4,.35,.3);x=W('sello','pero');hit(x,1);AT(x,buzz(),.16);x=W('sello','y');AT(x,whoosh(),.5);paso(x,6,.19,.35)
x=S['avion'];viento(x,1.4,.3);x=W('avion','un');rotor(x,1.3,.2);x=W('avion','dos');AT(x,pop(),.35);AT(x+.35,pop(),.3);x=W('avion','y');lat(x,e_('avion')-x,1,.42)
x=S['flash'];AT(x,whoosh(),.6);hit(x,1.9);expl(x+.35,1.1)
x=S['oido'];pitido(x,e_('oido')-x,.045);x=W('oido','y');lat(x,e_('oido')-x,.7,.6);AT(x,noise(1.4,1800,6000)*np.sin(np.pi*T(1.4)/1.4),.07)
x=S['ciudad'];viento(x,2.6,.5);x=W('ciudad','y');hit(x,1.2);AT(x,horn((21,24,28),2),.4)
x=S['tren'];AT(x,horn((45,49,52),.9),.26);chuf(x,e_('tren')-x,.24);x=W('tren','y');AT(x,harp(),.3);AT(x+.1,bell(660),.14)
x=S['madre'];knock_=knock();AT(x,knock_,.5);AT(x+.25,knock_,.5);lat(x+.5,W('madre','que')-x-.5,.7,.5);x=W('madre','que');hit(x,1.5);AT(x,horn((33,39,45),1),.35)
x=S['trabajo'];AT(x,ding(),.4);x=W('trabajo','vas');hit(x,1.2);AT(x,horn((33,40,45),.9),.34);x=W('trabajo','tú');AT(x,buzz(),.2);AT(x+.5,bell(440),.12)
x=S['jefe'];tic(x,5,.25,.25);x=W('jefe','y');thud_=thud(60,.5);AT(x,thud_,.7);x=W('jefe','una');AT(x,pop(),.4);x=W('jefe','ciudad');AT(x,pop(),.4);[AT(x+i*.07,thud_,.2) for i in range(6)];x=W('jefe','imposible');hit(x,1.5);AT(x,horn((28,34),.9),.36)
x=S['otra'];tic(x,3,.4,.3);x=W('otra','ventana');AT(x,noise(1.3,300,5000)*(T(1.3)/1.3)**2,.3);x=W('otra','otra');hit(x,1.9);expl(x+.1,1)
x=S['nube'];pitido(x,1.4,.035);lat(x,W('nube','me')-x,.9,.45);x=W('nube','me');hit(x,1.5);AT(x,horn((21,27,33),1.8),.48)
x=S['escalera'];expl(x,1);grieta(x+.3,.5);x=W('escalera','pero');lat(x,W('escalera','corre')-x,1,.4);x=W('escalera','corre');hit(x,1.5);paso(x,5,.15,.4)
x=S['vivos'];AT(x,harp(),.45);AT(x,horn((33,40,45,49),1.5),.42);pub(x,1.6,.18);x=W('vivos','sabes');AT(x,pop(),.4);x=W('vivos','habían');AT(x,bell(880),.18);AT(x+.1,pop(),.35);x=W('vivos','y');viento(x,1,.3);x=W('vivos','túnel');expl(x,.75);ola(x+.2,1.4,.25)
x=S['giro'];hit(x,1.5);AT(x,horn((21,28),1.4),.4);x=W('giro','los');AT(x,harp(),.45);AT(x,horn((33,40,45,49),1.8),.45)
x=S['real'];AT(x,bell(520),.25);AT(x,harp(),.3);x=W('real','y');AT(x,horn((33,40,45),1.4),.32);AT(x,ding(),.3)
x=S['fin'];hit(x,1.1);AT(x,horn((28,27),1),.32);x=W('fin','o');AT(x,harp(),.4);AT(x,ding(),.3);x=W('fin','porque');viento(x,1.5,.3);rotor(x+.5,max(.5,e_('fin')-x-.5),.2);lat(x,e_('fin')-x,.9,.45)
