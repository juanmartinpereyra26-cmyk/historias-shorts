BPM=126;ORG=.4;DRUM=1;A=[[45,52,57],[41,48,53],[48,52,55],[43,50,55]]
e_=lambda l:S[l]+D[l]
quiet=[(W('uno','ya')-.35,W('uno','ya')),(W('palo','de'),e_('palo')),(S['mal'],e_('mal')),(W('quin','tumba')+.3,W('quin','levantas')),(W('diez','gancho'),W('diez','y')),(W('fin','pero'),W('fin','ahora'))]
#FX
def fanf(t,g=.3,b=50):
    for i,(k,d) in enumerate([(0,.16),(0,.16),(7,.2),(12,.7)]):AT(t+[0,.17,.34,.52][i],horn((b+k,b+k+7),d+.1),g)
def furt(t0,n=5,s=.22,g=.38,b=(45,48,52,53,52,48)):
    for k in range(n):AT(t0+k*s,pizz(hz(b[k%6])),g)
def marcha(t,n=5,s=.27,g=.5):
    for k in range(n):AT(t+k*s,thud(70,14),g);AT(t+k*s,noise(.05,900,5000)*np.exp(-T(.05)*60),g*.5)
def clic(t,g=.5):AT(t,noise(.03,2500,9000)*np.exp(-T(.03)*90),g);AT(t+.07,noise(.04,1800,8000)*np.exp(-T(.04)*70),g*.8)
def pum(t,g=1):AT(t,thud(48,7),g);AT(t,noise(.16,300,3800)*np.exp(-T(.16)*32),g*.55);AT(t,boom(),g*.55);AT(t-.13,whoosh(),g*.45)
def gong(t,g=.4,n=3):[(AT(t+i*.24,bell(880),g),AT(t+i*.24,bell(1320),g*.6),AT(t+i*.24,clang(),g*.35)) for i in range(n)]
def publ(t,d,g=.4):AT(t,crowd(d),g);AT(t,noise(d,350,2200)*np.sin(np.pi*T(d)/d)**.7,g*.28)
def maza(t,g=.8):AT(t,knock(),g);AT(t,thud(80,12),g*.8)
def aleteo(t,n=8,g=.13):[AT(t+i*.075,noise(.06,400,2600)*np.sin(np.pi*T(.06)/.06),g) for i in range(n)]
def rug(t,d=1.2,g=.7):x=T(d);AT(t,(np.sign(np.sin(2*np.pi*np.cumsum(95-35*x/d)/sr))*.35+noise(d,60,900))*(.6+.4*np.sin(2*np.pi*27*x))*np.sin(np.pi*x/d)**.6,g)
def cae(t,g=1):AT(t,thud(38,5),g);AT(t,boom(),g);AT(t,noise(.5,30,300)*np.exp(-T(.5)*8),g*.6)
fin_=e_('fin')
AT(0,noise(fin_+.6,150,700),.035)
pum(.27,1.1);x=W('hook','condenan');[maza(x+i*.35) for i in range(3)];AT(W('hook','contra'),heart(),.8);x=W('hook','mike');AT(x,horn((28,35,40),1.6),.5);AT(x,boom(),.9);publ(x,1.6,.35);AT(W('hook','ganes'),clang(),.3)
x=S['uno'];publ(x,1.2,.3);gong(W('uno','campana')-.05,.45);pum(W('uno','ya')+.12,1.2);cae(W('uno','piso'),.7);[AT(W('uno','piso')+.1+i*.42,knock(),.4) for i in range(3)]
x=S['fraz'];AT(x+.3,pop(),.4);publ(x,1,.25);pum(W('fraz','lo')+.16,1.1);x=W('fraz','treinta');[AT(x+i*.11,knock(),.2) for i in range(9)];AT(x+1.05,ding(),.4)
x=S['dos'];AT(x,pop(),.4);x=W('dos','corres');[AT(x+i*.13,knock(),.38) for i in range(8)];ola_=noise(1,200,1200)*np.sin(np.pi*T(1))**2;AT(x,ola_,.3);x=W('dos','mala');AT(x,scratch(),.3);pum(e_('dos')-.12,1.2)
x=S['camp'];publ(x,2.4,.5);AT(x,horn((36,43,48,52),2),.4);x=W('camp','campeón');AT(x,harp(),.35);AT(x+.2,ding(),.3);x=W('camp','joven');publ(x,1.4,.35);x=W('camp','cincuenta');[AT(x-.2+i*.055,knock(),.18) for i in range(16)];x=W('camp','cuarenta');y=e_('camp');[pum(x+i*.36,.75) for i in range(max(3,int((y-x)/.36)))]
x=S['palo'];AT(x,pop(),.4);AT(W('palo','palomas'),bell(784),.25);aleteo(W('palo','palomas')-.3);x=W('palo','sonríe');AT(x,harp(),.4);[AT(x+i*.12,bell(f),.24) for i,f in enumerate((523,659,784,1047))];x=W('palo','niño');aleteo(x,14,.16);x=W('palo','su');[AT(x+i*.3,thud(50,8),.6) for i in range(3)];x=W('palo','fue');AT(x,heart(),.8);AT(W('palo','mataron'),horn((33,36,40),1.6),.4)
x=S['mal'];AT(x,scratch(),.35);AT(x+.2,heart(),.9);x=W('mal','mal');pum(x,1.2);AT(x+.1,whoosh(),.5);AT(x+.7,ding(),.3)
x=S['gori'];AT(x,pop(),.4);AT(W('gori','asustarlo'),buzz(),.18);x=W('gori','diez');[AT(x+i*.11,coin(),.24) for i in range(8)];x=W('gori','gorila');rug(x-.1,1,.6);[AT(x+i*.13,thud(70,10),.5) for i in range(6)]
x=S['bust'];cae(x,.4);AT(W('bust','buster'),horn((33,40,45),1.8),.45);AT(W('bust','buster'),boom(),.8);x=W('bust','tokio');AT(x,bell(196),.5);AT(x,bell(294),.3);publ(x,1.5,.3);x=W('bust','cuarenta');[AT(x-.5+i*.05,knock(),.2) for i in range(18)];AT(x+.45,ding(),.4);AT(x+.5,coin(),.35)
x=S['truco'];AT(x,heart(),.7);AT(W('truco','largos'),pop(),.45);x=W('truco','golpes');pum(x+.1,.8);pum(x+.45,.8);x=W('truco','levantarse');AT(x,harp(),.35);publ(x,1.3,.35)
x=S['quin'];AT(x,horn((33,40,45),1.4),.4);pum(W('quin','pegas')+.3,.9);pum(W('quin','otra')+.1,1);pum(W('quin','otra',1)+.1,1.15);x=W('quin','octavo');gong(x-.2,.25,1);x=W('quin','tumba');pum(x,1.2);cae(x+.42,.9);[AT(x+.55+i*.3,heart(),.8) for i in range(2)];x=W('quin','levantas');publ(x,1.8,.55);AT(x,horn((33,40,45,52),1.8),.45)
x=S['diez'];gong(x,.4,2);publ(x,1.2,.4);x=W('diez','gancho');AT(x,heart(),.9);AT(x+.1,noise(.5,100,2500)*T(.5)*2,.4);y=W('diez','y');pum(x+(y-x)*.45,1.5);cae(y+(e_('diez')-y)*.4,1.3);publ(y+.2,2.4,.7)
x=S['fin'];publ(x,2,.65);gong(x,.4,3);AT(x,horn((36,43,48,52),2),.45);AT(x+.3,harp(),.4);x=W('fin','pero');AT(x,scratch(),.35);maza(x+.3,.6);x=W('fin','ahora');AT(x,heart(),1);AT(x+.4,heart(),1);x=W('fin','gorila');rug(x-.05,1.1,.9);AT(x,boom(),1);[AT(x+i*.12,thud(70,10),.6) for i in range(5)];pum(e_('fin')-.05,1.3)
