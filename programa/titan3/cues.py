BPM=100;ORG=.42;DRUM=.95;A=[[45,52,57],[41,48,53],[48,52,55],[43,50,55]]
e_=lambda l:S[l]+D[l]
quiet=[(S['hook'],W('hook','y')),(W('banda','dos'),e_('banda')),(W('agua','tienes'),e_('agua')),(S['bote'],W('bote','pero'))]
#FX
def fanf(t,g=.3,b=50):
    for i,(k,d) in enumerate([(0,.16),(0,.16),(7,.2),(12,.7)]):AT(t+[0,.17,.34,.52][i],horn((b+k,b+k+7),d+.1),g)
def furt(t0,n=5,s=.22,g=.38,b=(45,48,52,53,52,48)):
    for k in range(n):AT(t0+k*s,pizz(hz(b[k%6])),g)
def marcha(t,n=5,s=.27,g=.5):
    for k in range(n):AT(t+k*s,thud(70,14),g);AT(t+k*s,noise(.05,900,5000)*np.exp(-T(.05)*60),g*.5)
def clic(t,g=.5):AT(t,noise(.03,2500,9000)*np.exp(-T(.03)*90),g);AT(t+.07,noise(.04,1800,8000)*np.exp(-T(.04)*70),g*.8)
def ola(t,d=1.6,g=.25):AT(t,noise(d,150,1400)*np.sin(np.pi*T(d)/d)**2,g)
def viento(t,d=1.2,g=.25):AT(t,noise(d,200,900)*np.sin(np.pi*T(d)/d)**2,g)
def paso(t,n,dt=.24,g=.4):[AT(t+i*dt,knock(),g) for i in range(n)]
def ruge(t,d,g=.5):AT(t,noise(d,28,150)*np.sin(np.pi*T(d)/d)**.6,g)
def amor(t,g=.26):[AT(t+i*.11,bell(f),g) for i,f in enumerate((523,659,784,1047))]
fin_=e_('fin')
AT(0,noise(fin_+.6,90,420),.05)
AT(.02,boom(),1);AT(.05,whoosh(),.5);[AT(.1+i*.6,heart(),.7) for i in range(3)];x=W('hook','titanic');AT(x-.1,horn((33,40,45),1.6),.5);AT(x,boom(),.8);x=W('hook','sabe');AT(x,pop(),.5);AT(x+.08,horn((26,33,38),1.1),.3)
AT(S['terc'],whoosh(),.4);x=W('terc','unas');[AT(x+i*.05,knock(),.15) for i in range(26)];x=W('terc','dos');AT(x,boom(),.8);AT(x+.05,buzz(),.17);AT(x+.2,splash(.8),.4);[AT(x+.4+i*.13,pop(),.2) for i in range(6)]
paso(S['proa'],7,.23,.42);x=W('proa','en');AT(x-.05,whoosh(),.45);viento(x,2.6,.36);amor(W('proa','abre'),.24);x=W('proa','y');AT(x,scratch(),.3);AT(W('proa','mira'),thud(55,7),.7)
AT(S['vigia'],bell(330),.32);viento(S['vigia'],1.8,.3);x=W('vigia','binoculares');AT(x,boom(),.9);AT(x+.12,buzz(),.17);x=W('vigia','con');AT(x,whoosh(),.45);x=W('vigia','visto');ruge(x-.3,1.4,.45);AT(x,ding(),.3)
paso(S['puerta'],4,.25,.4);x=W('puerta','abres');AT(x,noise(.7,180,900)*np.sin(np.linspace(0,np.pi,int(.7*sr))),.2);x=W('puerta','un');AT(x,harp(),.32);[AT(x+.3+i*.34,noise(.2,2200,6000)*np.exp(-T(.2)*12),.14) for i in range(6)];x=W('puerta','collar');AT(x,ding(),.36);x=W('puerta','perdón');AT(x,thud(70,9),1.1);AT(x,knock(),.7)
x=S['choca'];[AT(x+i*.42,knock(),.35) for i in range(4)];AT(x,bell(330),.35);x=W('choca','demasiado');AT(x,boom(),1.5);AT(x,clang(),.6);ruge(x,2,.9);AT(x+.1,splash(1.6),.5);AT(x+.3,noise(1,1500,7000)*np.exp(-T(1)*4),.24)
paso(S['botes'],6,.2,.42);AT(S['botes'],crowd(1.2),.06);x=W('botes','mitad');AT(x,boom(),1);AT(x,horn((21,28,33),1.2),.32)
x=S['banda'];[AT(x+i*.16,pluck(f,.9),.16) for i,f in enumerate((440,554,659,880,659,554,440,659,880,1109))];x=W('banda','dos');ola(x,2.6,.3);AT(x,harp(),.26);x=W('banda','deciden');[AT(x+i*.62,heart(),.65) for i in range(3)];amor(W('banda','juntos'),.26)
x=S['agua'];viento(x,.7,.4);AT(x+.5,splash(1.5),.8);ola(x+.8,3,.35);x=W('agua','dos');AT(x,boom(),.8);AT(x,bell(1568),.2);AT(x+.12,bell(1976),.16);x=W('agua','tienes');[AT(x+i*.55,heart(),.8) for i in range(3)]
AT(S['tabla'],harp(),.36);AT(S['tabla']+.1,splash(.7),.3);x=W('tabla','ocupada');AT(x,scratch(),.34);AT(x+.1,thud(52,7),.8);x=W('tabla','años');AT(x,whoosh(),.45);AT(W('tabla','hizo'),knock(),.5);AT(W('tabla','hizo')+.1,splash(.8),.35);x=W('tabla','cabían');AT(x,ding(),.4);AT(x,boom(),.7)
ola(S['bote'],3,.4);viento(S['bote'],2.4,.34);x=W('bote','pero');AT(x,bell(440),.3);x=W('bote','uno');AT(x,harp(),.4);[AT(x+.2+i*.4,noise(.3,400,2400)*np.exp(-T(.3)*9),.25) for i in range(4)]
amor(S['fin'],.34);AT(S['fin'],boom(),.8);x=W('fin','quién');AT(x,whoosh(),.45);AT(x+.1,pop(),.4);AT(W('fin','sabías'),boom(),.9);AT(W('fin','sabías'),bell(660),.34)
