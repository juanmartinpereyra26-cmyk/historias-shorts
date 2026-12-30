BPM=92;ORG=.36;DRUM=1.05;A=[[33,40,45],[29,36,41],[26,33,38],[28,35,40]]
e_=lambda l:S[l]+D[l]
quiet=[(W('dos','y'),e_('dos')),(S['cae'],e_('cae')),(S['mano'],W('mano','una')),(W('foto','salió'),e_('foto'))]
#FX
def fanf(t,g=.3,b=50):
    for i,(k,d) in enumerate([(0,.16),(0,.16),(7,.2),(12,.7)]):AT(t+[0,.17,.34,.52][i],horn((b+k,b+k+7),d+.1),g)
def furt(t0,n=5,s=.22,g=.38,b=(45,48,52,53,52,48)):
    for k in range(n):AT(t0+k*s,pizz(hz(b[k%6])),g)
def marcha(t,n=5,s=.27,g=.5):
    for k in range(n):AT(t+k*s,thud(70,14),g);AT(t+k*s,noise(.05,900,5000)*np.exp(-T(.05)*60),g*.5)
def clic(t,g=.5):AT(t,noise(.03,2500,9000)*np.exp(-T(.03)*90),g);AT(t+.07,noise(.04,1800,8000)*np.exp(-T(.04)*70),g*.8)
def viento(t,d=1.2,g=.25):AT(t,noise(d,200,900)*np.sin(np.pi*T(d)/d)**2,g)
def paso(t,n,dt=.42,g=.4):[AT(t+i*dt,knock(),g) for i in range(n)]
def lluvia(t,d,g=.2,v=16):
    import random;r=random.Random(int(t*100));x=0
    while x<d:AT(t+x,noise(.04,500+r.random()*900,3200)*np.exp(-T(.04)*110),g*(.4+.6*r.random()));x+=r.expovariate(1)/v
def ruge(t,d,g=.5):AT(t,noise(d,28,150)*np.sin(np.pi*T(d)/d)**.6,g)
fin_=e_('fin')
def pip(t,n=1,g=.2):[AT(t+i*.13,ding(),g) for i in range(n)]
def alarma(t,n,g=.2):[AT(t+i*.42,buzz(),g) for i in range(n)]
AT(0,noise(fin_+.6,150,520),.05)
def hit(x,g=1):AT(x-.12,whoosh(),.5*g);AT(x,boom(),1.15*g);AT(x,thud(48,8),.9*g)
def gong(x,n=3,g=.4):[AT(x+i*.24,bell(880),g) for i in range(n)]
def pub(x,d,g=.2):AT(x,crowd(d),g)
def lat(x,d,g=.7,dt=.5):[AT(x+i*dt,heart(),g) for i in range(max(1,int(d/dt)))]
def grieta(x,g=.5):AT(x,noise(.09,900,5000),g);AT(x+.07,noise(.06,600,3600),g*.8);AT(x+.12,knock(),g)
tic=lambda x,n,dt=.5,g=.3:[AT(x+i*dt,knock(),g*(1 if i%2 else .7)) for i in range(max(1,int(n)))]
viento(0,2.4,.55);AT(.0,whoosh(),.8);AT(.03,boom(),1.2);[AT(.25+i*.33,thud(62,10),.8) for i in range(4)];AT(.1,horn((26,33,38),1.2),.36);x=W('hook','el');AT(x,boom(),1.2);AT(x,horn((21,28,33),1.5),.4);x=W('hook','sin');AT(x,buzz(),.18);AT(x,pop(),.4)
x=S['prom'];dd=W('prom','treinta')-x;viento(x,3,.4);lat(x,dd,.7,.4);AT(x+dd*.42,whoosh(),.8);AT(x+dd*.45,boom(),.9);x=W('prom','treinta');dd=e_('prom')-x;[AT(x+i*.1,ding(),.1) for i in range(int(dd*.6/.1))];AT(x+dd*.58,boom(),1.1);[grieta(x+dd*.58+i*.13,.6) for i in range(4)]
x=S['regla'];AT(x,bell(660),.24);AT(x,pop(),.3);x=W('regla','si');dd=W('regla','te')-x;tic(x,dd*.74/.16,.16,.34);AT(x+dd*.74,boom(),1.2);gong(x+dd*.74,2,.34);x=W('regla','te');AT(x,whoosh(),.7);AT(x+.15,thud(60,9),.8)
x=S['ocho'];AT(x,harp(),.26);pip(x,2,.16);dd=W('ocho','un')-x;paso(x+.2,int(dd/.42),.42,.3);x=W('ocho','un');dd=e_('ocho')-x;AT(x+dd*.42,thud(58,9),.9);[AT(x+dd*.5+i*.8,noise(.5,500,1800),.34) for i in range(max(1,int(dd*.5/.8)))]
x=S['fila'];pip(x,2,.16);viento(x,2,.25);x=W('fila','cien');AT(x,horn((28,33),1.4),.3);pub(x,1.8,.16);x=W('fila','y');dd=e_('fila')-x;alarma(x,int(dd/.42),.13);lat(x,dd,.7,.42)
x=S['dos'];hit(x,1.3);gong(x,3,.44);x=W('dos','te');AT(x,horn((21,28,33),1.6),.36);viento(x,1.6,.35);x=W('dos','tu');lat(x,1.6,.8,.33);x=W('dos','abajo');AT(x,boom(),1.4);AT(x,horn((22,28,34),1.2),.4);x=W('dos','y');viento(x,2,.4);tic(x,(e_('dos')-x)/.45,.45,.4)
x=S['cima'];dd=W('cima','cima')-x;[AT(x+i*.4,noise(.18,300,1800),.26) for i in range(int(dd/.4))];x=W('cima','cima');AT(x,boom(),1.4);AT(x,horn((33,40,45,49),1.8),.44);AT(x+.1,harp(),.4);pub(x,1.4,.3);x=W('cima','una');dd=W('cima','y')-x;AT(x+dd*.45,clang(),.22);AT(x+dd*.45,noise(.08,2000,7000),.5);x=W('cima','y');AT(x,horn((21,28),2),.4);AT(x,boom(),1);viento(x,2.4,.45)
x=S['ojos'];viento(x,2.6,.5);lat(x,2,.7,.4);x=W('ojos','el');AT(x,bell(1320),.2);AT(x,noise(1,3000,8000),.1);x=W('ojos','te');AT(x,boom(),1.2);AT(x,buzz(),.2);AT(x,noise(1.1,1800,7000),.3)
x=S['cae'];dd=W('cae','y')-x;AT(x,whoosh(),.6);hit(x+dd*.42,1.3);x=W('cae','y');dd=e_('cae')-x;viento(x,dd+.5,.4);lat(x,dd,.8,.8)
x=S['calor'];lat(x,W('calor','sientes')-x,.9,.5);x=W('calor','sientes');dd=W('calor','te')-x;hit(x,1.1);ruge(x,dd+1.5,.8);AT(x,noise(dd+1.4,500,2600),.22);lat(x,dd,.9,.33);x=W('calor','te');dd=e_('calor')-x;AT(x+dd*.3,whoosh(),1);AT(x+dd*.3,harp(),.3)
x=S['trampa'];AT(x,boom(),1.6);[grieta(x+i*.09,.9) for i in range(4)];viento(x,4,.55);AT(x,horn((21,27,33),1.8),.44);x=W('trampa','te');[grieta(x+.2+i*.3,.45) for i in range(5)];x=W('trampa','y');ruge(x,2,.5);alarma(x,4,.16);lat(x,1.8,.8,.33)
x=S['mano'];lat(x,W('mano','una')-x,1,.75);x=W('mano','una');dd=W('mano','tu')-x;AT(x+dd*.2,whoosh(),.6);hit(x+dd*.33,1.2);x=W('mano','tu');AT(x,horn((33,40,45),1.6),.42);AT(x,harp(),.36)
x=S['cuerda'];dd=e_('cuerda')-x;viento(x,dd,.4);tic(x,dd/.2,.2,.24);paso(x,int(dd/.5),.5,.3)
x=S['foto'];AT(x,horn((33,40,45,49),1.6),.36);AT(x,harp(),.4);[AT(x+.2+i*.3,bell(1200+i*140),.09) for i in range(4)];x=W('foto','y');AT(x,pop(),.3);x=W('foto','salió');AT(x,buzz(),.26);AT(x+.2,horn((26,25),.9),.36)
x=S['fin'];AT(x,thud(58,8),.8);AT(x,pop(),.3);x=W('fin','a');AT(x,boom(),1);AT(x+.25,pop(),.5);AT(x+.5,pop(),.5);tic(x,(fin_-x)/.33,.33,.4);AT(fin_-.12,boom(),1.2)
