BPM=92;ORG=.3;DRUM=.85;A=[[38,45,50],[34,41,46],[36,43,48],[33,40,45]]
e_=lambda l:S[l]+D[l]
quiet=[(W('noche','si')-.1,W('noche','se')),(W('museo','nunca'),S['tu'])]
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
def pajaro(t,g=.1):
    for i in range(3):x=T(.09);AT(t+i*.13,np.sin(2*np.pi*(2600*x+5200*x*x*(1 if i%2 else -1)))*np.sin(np.pi*x/.09),g)
def rug(t,d=1.1,g=.6,f=70):
    x=T(d);m=f*(1+.5*np.exp(-x*3)+.06*np.sin(2*np.pi*23*x));q=2*np.pi*np.cumsum(m)/len(x)*d
    y=sum(np.sin(k*q)/k**.7 for k in range(1,12));n=noise(d,90,1800)
    AT(t,(np.tanh(y*.8)*.6+n*.55)*np.minimum(1,x*14)*np.sin(np.pi*np.minimum(1,x/d))**.5*(.75+.25*np.sin(2*np.pi*31*x)),g)
def paso(t,g=.7):AT(t,thud(44,7),g);AT(t,noise(.25,50,400)*np.exp(-T(.25)*14),.3*g)
def chill(t,g=.14):
    for i in range(2):x=T(.1);AT(t+i*.16,np.sin(2*np.pi*(2100*x+4200*x*x))*np.sin(np.pi*x/.1),g)
fin_=e_('fin')
AT(0,noise(fin_+.6,900,5200),.016)
[paso(i*.42,.75) for i in range(4)];rug(.05,1.2,.5);x=W('hook','dinosaurios');rug(x,1.2,.55,64);AT(x,whoosh(),.3);x=W('hook','extinguido');AT(x,horn((26,33,38),1.1),.32);AT(x,boom(),.6)
AT(S['roca'],whoosh(),.3);[AT(S['roca']+.1+i*.14,knock(),.12) for i in range(10)];x=W('roca','la');viento(x,2,.36);AT(x,horn((26,33,39),1.5),.32);x=W('roca','mató');AT(x,boom(),.55);x=W('roca','pasa');AT(x-.1,whoosh(),.7);viento(x,1.6,.5);AT(W('roca','largo'),harp(),.26)
pajaro(S['rey']+.3);AT(S['rey'],harp(),.24);x=W('rey','el');[paso(x+i*.4,.5) for i in range(2)];rug(x+.5,1.3,.46,62);AT(W('rey','rey'),bell(1400),.24);x=W('rey','y');[AT(x+i*.11,pop(),.16) for i in range(7)];x=W('rey','son');chill(x+.2);AT(x,ding(),.24)
AT(S['noche'],noise(D['noche'],2600,5200)*.5,.03);chill(S['noche']+.4,.1);AT(S['noche']+1,heart(),.5);x=W('noche','si');AT(x,heart(),.55);AT(x+.35,pop(),.3);x=W('noche','se');AT(x,whoosh(),.5);AT(x+.38,thud(60,9),.95);AT(x+.38,clang(),.13);rug(x,.7,.45,72)
x=S['hielo'];AT(x,whoosh(),.4);[AT(x+.1+i*.13,knock(),.1) for i in range(9)];x=W('hielo','llega');viento(x,3,.42);AT(x,bell(1900),.2);x=W('hielo','cubren');AT(x,harp(),.3);AT(x,whoosh(),.35);rug(x+.2,1,.34,66)
x=S['listo'];[AT(x+i*.12,knock(),.2) for i in range(7)];chill(x+.8);x=W('listo','muy');AT(x,pop(),.4);AT(x,harp(),.24);x=W('listo','troodon');AT(x-.15,whoosh(),.3);AT(x,horn((31,38,43),1),.3);AT(x,boom(),.5)
AT(S['cientifico'],ding(),.3);[AT(S['cientifico']+.3+i*.2,scratch(),.1) for i in range(5)];AT(W('cientifico','imaginó'),pop(),.4);x=W('cientifico','se' if 0 else 'en',1);[AT(x+.05+i*.32,pop(),.42) for i in range(3)];AT(W('cientifico','convertiría'),horn((26,33,39),1.2),.32)
x=S['dosp'];AT(x,boom(),.7);[paso(x+i*.36,.4) for i in range(4)];x=W('dosp','tiene');AT(x,pop(),.4);x=W('dosp','tiene',1);AT(x,whoosh(),.35);AT(W('dosp','enormes'),bell(1300),.24);x=W('dosp','piensa');AT(x,harp(),.34);AT(x,boom(),.6)
x=S['ciudad'];AT(x,harp(),.34);AT(x,horn((38,45,50),1.6),.24);pajaro(x+.8);[AT(W('ciudad',w),pop(),.42) for w in('calles','casas')];AT(W('ciudad','escuelas'),bell(1250),.32);AT(W('ciudad','escuelas')+.2,bell(1250),.26)
x=S['museo'];AT(x,bell(900),.2);AT(W('museo','raro'),ding(),.3);AT(W('museo','es'),pop(),.32);x=W('museo','nada');AT(x-.6,heart(),.5);AT(x+.2,heart(),.6)
x=S['tu'];AT(x,boom(),1);AT(x,horn((26,33,39),1.5),.42);AT(x,whoosh(),.4);x=W('tu','sin');viento(x,1.5,.4);expl(W('tu','los')-.12,.95);x=W('tu','existiríamos');AT(x,harp(),.2);viento(x-.3,1.6,.26)
x=S['fin'];AT(x,heart(),.6);AT(x+.8,heart(),.6);x=W('fin','viene');viento(x-.3,1.7,.6);AT(x,horn((26,33,39),1.3),.36);AT(W('fin','otra'),boom(),.8)
