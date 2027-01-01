BPM=96;ORG=.36;DRUM=1.05;A=[[33,40,45],[29,36,41],[26,33,38],[28,35,40]]
e_=lambda l:S[l]+D[l]
quiet=[(W('hook','pero'),S['alba']),(W('regla','tú'),e_('regla')),(W('curva','y',1),S['cae']+.4),(W('cerebro','pero'),W('cerebro','pero')+1),(W('elige','o'),e_('elige')),(W('abrazo','porque'),e_('abrazo')),(W('cero','todavía'),W('cero','para')),(S['viva'],W('viva','está')),(W('poco','porque'),e_('poco'))]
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
knock_=lambda x:[AT(x+i*.22,knock(),.7) for i in range(3)]
x=S['hook'];hit(x,2);aire(x,W('hook','pero')-x,.3);moto(x,W('hook','sin')-x-.2,.25,50,80);x=W('hook','sin');AT(x,whoosh(),.5);pitido(x,W('hook','pero')-x,.22);AT(x,boom(),.6);x=W('hook','pero');AT(x,bell(880),.25)
x=S['alba'];pitido(x,.9,.2);x=W('alba','algo');lat(x+.1,1.0,.5,.34);knock_(x+.25);x=W('alba','es');AT(x,horn((45,52,57),1.6),.5);AT(x,harp(),.35);moto(x,2.2,.12,60,64);AT(W('alba','y'),whoosh(),.3)
x=S['pone'];[AT(x+.25+i*.3,clang(),.35) for i in range(5)];x=W('pone','por');AT(x,whoosh(),.4);AT(x+.42,clang(),.7);hit(x+.42,1.4);x=W('pone','y');AT(x,boom(),.5);grieta(x+.1,.4);AT(W('pone','con'),horn((45,52,57,60),1.2),.45)
x=S['vuela'];moto(x,W('vuela','y')-x,.18,40,90);x=W('vuela','y');hit(x,1.8);AT(x,whoosh(),.6);moto(x,2.4,.35,60,110);aire(x,2.4,.3)
x=S['ciudad'];AT(x,horn((45,52,57,64),1.6),.5);aire(x,W('ciudad','y')-x,.34);moto(x,W('ciudad','y')-x,.24,80,110);AT(W('ciudad','en'),whoosh(),.55);AT(W('ciudad','el'),whoosh(),.4);x=W('ciudad','y');AT(x,pop(),.3);x=W('ciudad','te');AT(x,whoosh(),.5);AT(x+.15,pop(),.5)
x=S['regla'];pitido(x,1.2,.25);x=W('regla','la');AT(x+.1,clang(),.7);x=W('regla','tú');lat(x,2.0,.9,.7)
x=S['curva'];aire(x,W('curva','la')-x,.36);moto(x,W('curva','pesas')-x,.3,90,120);AT(x,whoosh(),.5);x=W('curva','pesas');hit(x,1.6);grieta(x+.5,.4);x=W('curva','la');lat(x,W('curva','y',1)-x+1.5,.9,.6);x=W('curva','y',1);menos(x,.5)
x=S['cae'];aire(x,D['cae'],.4);x=W('cae','frena');pitido(x,W('cae','frena',1)-x,.3);AT(x,boom(),.7);x=W('cae','frena',1);moto(x,1.2,.45,60,120);AT(x,whoosh(),.6)
x=S['cerebro'];hit(x,2.2);expl(x,.45);x=W('cerebro','pero');[hit(x+i*1.15+.3,1.1) for i in range(int((e_('cerebro')-x)/1.15)+1)]
x=S['nariz'];AT(x,ding(),.35);AT(x+.5,ding(),.25);x=W('nariz','adentro');AT(x,whoosh(),.25);AT(x+.9,pop(),.35);lat(x,2.0,.6,.8)
x=S['fuego'];viento(x,2.4,.18);x=W('fuego','casi');pitido(x,1.2,.2);menos(x,.4);x=W('fuego','y');AT(x,bell(660),.3);x=W('fuego','una');AT(x,horn((33,40,44),1.8),.5);aire(x,e_('fuego')-x+.3,.3,200,1400);x=W('fuego','en');AT(x,boom(),.7);sire(x,2.2,.14)
x=S['elige'];AT(x,ding(),.35);lat(x,D['elige'],.8,.62);AT(W('elige','o'),harp(),.25);AT(W('elige','o',1),boom(),.7)
x=S['sube'];hit(x,2.2);moto(x,D['sube']+.5,.45,70,130);AT(x,whoosh(),.7);AT(x,horn((45,52,57,64),1.8),.55);expl(x,.3)
x=S['abrazo'];aire(x,W('abrazo','y')-x,.3,200,1400);x=W('abrazo','y');viento(x,e_('abrazo')-x,.16);moto(x,W('abrazo','porque')-x,.14,48,52);lat(W('abrazo','porque'),2.4,.6,.8)
x=S['cero'];pitido(x,W('cero','todavía')-x,.2);x=W('cero','todavía');menos(x-.1,.7);viento(x,e_('cero')-x,.22);lat(x,W('cero','entonces')-x,.9,.6);x=W('cero','entonces');aire(x,e_('cero')-x,.4);AT(x,whoosh(),.4);x=W('cero','para');y=x+(S['viva']-x)*.82;hit(y,2.4);expl(y,.6);grieta(y,.6)
x=S['viva'];viento(x,2.0,.1);x=W('viva','está');AT(x,harp(),.5);x=W('viva','te');AT(x,horn((45,52,57,64),2.2),.55);AT(x,crowd(2.4),.35);AT(x,bell(880),.3)
x=S['real'];AT(x,horn((45,49,52,57),1.6),.4);ola(x,W('real','con')-x,.2);AT(x,whoosh(),.4);AT(W('real','richard'),pop(),.4);x=W('real','con');moto(x,e_('real')-x,.28,90,120);x=W('real','pasó');AT(x,whoosh(),.6);aire(x,e_('real')-x,.3);hit(x,1.3)
x=S['poco'];moto(x,1.3,.2,70,40);x=W('poco','porque');lat(x,e_('poco')-x+.2,.9,.75)
x=S['fin'];AT(x,bell(220),.5);AT(x+.5,clang(),.35);x=W('fin','y');AT(x,whoosh(),.6);moto(x,1.6,.25,60,100);viento(W('fin','a'),2.2,.2);x=W('fin','y',1);AT(x,horn((45,52,57),1.4),.45);knock_(x+.35)
