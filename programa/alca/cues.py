BPM=92;ORG=.34;DRUM=1.05;A=[[36,43,48],[32,39,44],[34,41,46],[31,38,43]]
e_=lambda l:S[l]+D[l]
quiet=[(W('regla','oscuridad')+.1,e_('regla')),(W('ruido','luz')+.1,e_('ruido')),(S['guardia'],W('cabeza','son',1)),(W('mar','nadie'),e_('mar'))]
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
def reja(t,g=.8):AT(t,clang(),g);AT(t,thud(55,8),g);AT(t+.05,bell(310),g*.3)
def paso(t,n,dt=.42,g=.4):[AT(t+i*dt,knock(),g) for i in range(n)]
def ras_(t,g=.6):AT(t,noise(.24,900,4200)*np.sin(np.pi*T(.24)/.24)*(.6+.4*np.sin(T(.24)*230)),g);AT(t,thud(70,14),g*.5)
fin_=e_('fin')
AT(0,noise(fin_+.6,150,900),.03)
AT(.02,whoosh(),.4);reja(.29,1);AT(.29,boom(),.8);x=W('hook','tuvieras');paso(x,4,.3,.45);x=W('hook','alcatraz');AT(x,boom(),1);AT(x,horn((26,33,39),1.2),.36)
ola(S['llegada'],2,.34);AT(S['llegada'],horn((22,29,34),1.1),.22);AT(W('llegada','encadenado'),clang(),.5);AT(W('llegada','encadenado')+.18,clang(),.3);viento(W('llegada','isla'),1.5,.32);x=W('llegada','helada');AT(x-.1,splash(),.6);AT(x,boom(),.6)
AT(S['celda'],whoosh(),.35);AT(W('celda','metro'),ding(),.32);AT(W('celda','brazos'),pop(),.35);x=W('celda','tocas');AT(x,thud(60,9),.9);AT(x+.03,boom(),.7);AT(x,knock(),.6)
[AT(S['regla']+i*(W('regla','y',1)-S['regla'])/3,ding(),.28) for i in range(3)];x=W('regla','mal');AT(x,buzz(),.3);x=W('regla','hoyo');reja(x,.8);x=W('regla','oscuridad');AT(x,boom(),.9);[AT(x+.35+i*.55,heart(),.55) for i in range(3)]
AT(S['ruido'],pop(),.4);AT(W('ruido','once'),bell(520),.28);AT(W('ruido','mil'),pop(),.35);x=W('ruido','luz');AT(x,knock(),.8);AT(x,thud(48,7),.7);[ras_(W('ruido','ras',i),.6+.15*i) for i in range(3)]
AT(S['cuchara'],harp(),.28);x=W('cuchara','llevan');q=(W('cuchara','con')-x)/6;[ras_(x+i*q,.38) for i in range(6)];x=W('cuchara','cucharas');AT(x,bell(1250),.4);AT(x,boom(),.8);AT(x,horn((26,33,38),.9),.28)
paso(S['guardia'],4,.4,.5);x=W('guardia','alumbra');AT(x,pop(),.45);[AT(x+.1+i*.7,heart(),.55) for i in range(3)];x=W('guardia','los');[AT(x+i*.24,ding(),.24) for i in range(3)]
[AT(S['cabeza']+i*.5,heart(),.6) for i in range(2)];x=W('cabeza','son',1);AT(x,scratch(),.4);AT(x,boom(),1);AT(x,horn((26,32,38),1.1),.38);AT(W('cabeza','pelo'),pop(),.45)
viento(S['techo'],1.6,.34);paso(S['techo'],6,.17,.34);AT(W('techo','balsa'),harp(),.3);x=W('techo','hecha');q=(W('techo','cincuenta')-x)/8;[AT(x+i*q,pop(),.26) for i in range(8)];x=W('techo','cincuenta');AT(x,boom(),.9);AT(x,noise(.7,400,3000)*np.exp(-T(.7)*4),.4);AT(W('techo','impermeables'),ding(),.32)
ola(S['mar'],2.2,.42);AT(S['mar']+.15,splash(),.5);x=W('mar','nadie');viento(x,1.7,.4);AT(x,horn((22,29,34),1.4),.26);AT(W('mar','ver'),boom(),.7)
AT(S['hoy'],splash(),.4);AT(S['hoy'],boom(),.6);ola(W('hoy','nunca'),1.8,.3);AT(W('hoy','cuerpos'),buzz(),.24);x=W('hoy','y');[AT(x+i*.13,pop(),.38) for i in range(3)];x=W('hoy','buscando');AT(x,thud(55,8),1);AT(x,boom(),.7)
AT(S['fin'],whoosh(),.35);ola(W('fin','te'),1.5,.34);AT(W('fin','balsa'),ding(),.32)
