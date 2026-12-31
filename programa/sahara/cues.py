BPM=92;ORG=.36;DRUM=1.05;A=[[33,40,45],[29,36,41],[26,33,38],[28,35,40]]
e_=lambda l:S[l]+D[l]
quiet=[(S['quieto'],W('quieto','pero')),(S['nadie'],e_('nadie')),(W('heli','y'),e_('heli')),(W('templo','bueno'),W('templo','murciélagos')),(W('calor','y'),e_('calor')),(W('sed','ya'),e_('sed')),(W('circ','y'),W('circ','son')),(W('mama','y'),e_('mama')),(W('carpas','otro'),W('carpas','te')),(W('carpas','pero'),e_('carpas')),(W('fin','imagínate'),e_('fin'))]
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
def alas(t,n=8,g=.3):[AT(t+i*.075,noise(.05,500,2600),g*(.6+.4*(i%2))) for i in range(n)]
def sorbo(t,n=3,g=.4):[AT(t+i*.24,noise(.16,500,2200)*np.linspace(0,1,len(T(.16))),g) for i in range(n)]
def rotor(t,d,g=.5):[AT(t+i*.085,thud(70,22),g*np.sin(np.pi*min(1,max(0,i*.085/d)))) for i in range(int(d/.085))]
AT(0,boom(),1.3);AT(0,horn((21,28,33),1.6),.42);sorbo(.1,4);alas(.05,14,.3);lat(.2,W('hook','y')-.2,.9,.4);x=W('hook','y');hit(x,1.2);AT(x,horn((22,28,34),1.2),.4);alas(x,10,.4)
x=S['orina'];AT(x,bell(660),.2);viento(x,2,.2);sorbo(x+.8,2,.3);x=W('orina','ya');AT(x,whoosh(),.6);AT(x+.2,pop(),.45);AT(x+.5,buzz(),.18);AT(x+.9,knock(),.4)
x=S['carr'];viento(x,2,.35);paso(x,4,.38,.26);x=W('carr','era');hit(x,1);AT(x,horn((33,40,45),1.3),.42);pub(x,2.2,.32);AT(x+.1,harp(),.34)
x=S['torm'];dd=W('torm','y')-x;paso(x,int(dd/.3),.3,.32);ruge(x,dd+1,.6);x=W('torm','y');dd=e_('torm')-x;alarma(x,int(dd/.42),.15);ruge(x,dd+1,1.1);viento(x+dd*.3,2.6,.8);hit(x+dd*.55,1.5);AT(x+dd*.55,horn((21,27,33),1.8),.46)
x=S['quieto'];dd=W('quieto','pero')-x;viento(x,dd+.4,.4);lat(x,dd,.7,.7);x=W('quieto','pero');hit(x,1.3);dd=e_('quieto')-x;viento(x,dd+.4,.8);paso(x,int(dd/.22),.22,.4);AT(x+.12,buzz(),.24)
x=S['nadie'];viento(x,2.6,.28);AT(x+.2,harp(),.18);x=W('nadie','ni');AT(x,noise(1.2,1800,6000),.14);AT(x+.4,horn((26,25),1.2),.32)
x=S['heli'];dd=W('heli','y')-x;AT(x,bell(1320),.3);rotor(x,dd+1.6,.75);AT(x,horn((33,40,45,49),1.4),.4);x=W('heli','y');dd=e_('heli')-x;AT(x,whoosh(),.9);AT(x+dd*.5,horn((28,27,26),1.2),.36)
x=S['templo'];viento(x,2,.25);paso(x,5,.42,.26);x=W('templo','bueno');AT(x,knock(),.4);lat(x,W('templo','murciélagos')-x,.9,.45);x=W('templo','murciélagos');hit(x,1.6);alas(x,26,.6);AT(x,horn((21,27,33),1.4),.46);AT(x+.1,noise(.5,3000,8000),.2)
x=S['calor'];hit(x,1.2);AT(x,noise(D['calor']+.2,2500,7000),.05);AT(x,horn((21,27,33),2),.42);x=W('calor','y');viento(x,e_('calor')-x,.3);paso(x,3,.5,.22)
x=S['sed'];AT(x,horn((21,22,28),2.2),.36);sorbo(x+.2,3,.3);lat(x,D['sed'],.95,.62);x=W('sed','ya');[(AT(x+i*.85,pop(),.3),AT(x+.55+i*.85,noise(.5,3000,8000),.16)) for i in range(2)]
x=S['agua'];AT(x,harp(),.5);AT(x,bell(1320),.3);AT(x,horn((33,40,45,49),1.6),.36);x=W('agua','corres');dd=W('agua','y')-x;paso(x,int(dd*.45/.16),.16,.4);AT(x+dd*.5,whoosh(),.9);x=W('agua','y');hit(x,1.7);AT(x,noise(.6,500,3500),.4);AT(x+.1,horn((28,27,21),1.5),.4)
x=S['circ'];dd=W('circ','y')-x;viento(x,dd,.4);paso(x,int(dd/.45),.45,.3);AT(x,horn((21,28),2.2),.24);x=W('circ','y');AT(x,pop(),.4);AT(x+.4,bell(880),.2);x=W('circ','son');hit(x,1.7);AT(x,horn((21,27,33),1.6),.5);x=W('circ','estás');AT(x,whoosh(),.8);dd=e_('circ')-x;tic(x,int(dd/.2),.2,.26);lat(x,dd,.8,.5);AT(x+dd*.75,boom(),1)
x=S['mama'];AT(x,harp(),.42);AT(x,bell(660),.26);AT(x+.5,bell(880),.2);x=W('mama','te');AT(x,horn((33,40,45,49),1.8),.3);AT(x,bell(990),.24);x=W('mama','corres');dd=W('mama','y')-x;paso(x,int(dd*.7/.18),.18,.36);lat(x,dd,.8,.4);x=W('mama','y');AT(x-.1,whoosh(),1);AT(x,noise(1.1,800,5000),.2);viento(x,e_('mama')-x,.5);AT(x+.3,horn((28,27,21),2),.34)
x=S['dias'];[AT(x+.25+i*.26,noise(.06,700,4200),.4) for i in range(6)];AT(x,pop(),.4);x=W('dias','nueve');dd=(e_('dias')-x)*.8;[(AT(x+i*dd/9,pop(),.42),AT(x+i*dd/9,bell(520+i*70),.17)) for i in range(9)];AT(x+dd,boom(),1.1)
x=S['carpas'];AT(x,harp(),.36);AT(x,horn((33,40,45),1.4),.32);x=W('carpas','otro');AT(x,buzz(),.16);lat(x,W('carpas','te')-x,.9,.45);x=W('carpas','te');hit(x,1);pub(x,1.6,.36);AT(x,horn((33,40,45,49),1.6),.42);x=W('carpas','pero');AT(x,buzz(),.18);[AT(x+i*.12,pop(),.42) for i in range(3)];lat(x+.4,e_('carpas')-x-.4,.9,.42)
x=S['pais'];hit(x,1.6);AT(x,horn((21,28,33),1.7),.48);alarma(x,3,.15);x=W('pais','cruzaste');AT(x,harp(),.26);dd=e_('pais')-x;tic(x,int(dd/.2),.2,.26);AT(x+dd*.55,boom(),1)
x=S['real'];AT(x,noise(.09,2000,7000),.55);AT(x,clang(),.24);AT(x+.1,bell(880),.2);x=W('real','y');dd=e_('real')-x;tic(x,int(dd*.4/.2),.2,.24);x=W('real','volvió');hit(x,1.2);AT(x,horn((33,40,45,49),1.6),.46);pub(x,1.8,.38)
x=S['fin'];AT(x,horn((28,27),1),.3);AT(x+.5,buzz(),.12);x=W('fin','y');AT(x,pop(),.5);AT(x,boom(),.8);x=W('fin','imagínate');AT(x,whoosh(),.8);lat(x,fin_-x,.8,.35);ruge(x,fin_-x,.6)
