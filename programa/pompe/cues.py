BPM=92;ORG=.34;DRUM=1.1;A=[[33,40,45],[29,36,41],[31,38,43],[28,35,40]]
e_=lambda l:S[l]+D[l]
quiet=[(S['calle'],W('explota','explota')),(W('peor','llega'),W('peor','y')),(W('ceniza','ciudad'),S['forma']),(W('yeso','aparecieron'),e_('yeso'))]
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
AT(0,noise(fin_+.6,120,700),.025)
AT(.02,whoosh(),.4);AT(.15,boom(),.7);AT(.5,heart(),.6);AT(1.3,heart(),.6);x=W('hook','pompeya');AT(x,bell(660),.35);x=W('hook','último');AT(x,boom(),1.2);AT(x,horn((21,28,33),1.4),.42);ruge(x,1.4,.6)
AT(S['calle'],harp(),.32);AT(W('calle','setenta'),pop(),.3);paso(W('calle','sales'),6,.3,.3);AT(W('calle','pan'),pop(),.35);AT(W('calle','pan')+.08,ding(),.25);AT(W('calle','vecinos'),pop(),.25);x=W('calle','montaña');ruge(x,1.3,.3);AT(W('calle','tranquila'),bell(520),.28)
AT(S['explota'],bell(880),.35);x=W('explota','explota');ruge(x-1,1.2,.7);AT(x-.5,whoosh(),.5);AT(x,boom(),1.4);AT(x+.12,thud(38,4),1);AT(x,noise(2.4,40,1300)*np.exp(-T(2.4)*1.6),.8)
ruge(S['nube'],3,.6);AT(W('nube','tapa'),horn((21,28,33),1.2),.36);x=W('nube','piedras');lluvia(W('nube','cielo'),e_('nube')-W('nube','cielo'),.24,20);AT(x+.2,thud(60,8),1);AT(x+.2,clang(),.2)
lluvia(S['horas'],D['horas'],.2,22);[AT(S['horas']+i*.2,knock(),.3) for i in range(6)];AT(W('horas','tres'),whoosh(),.35);x=W('horas','metros');AT(x,boom(),.7);AT(x,ding(),.3)
[AT(S['techos']+i*.5,scratch(),.25) for i in range(3)];x=W('techos','peso');AT(x+.1,boom(),1.2);AT(x+.1,noise(1.3,80,2200)*np.exp(-T(1.3)*2.6),.7);[AT(x+.2+i*.09,knock(),.5) for i in range(8)];lluvia(x+.3,1.2,.25,30);x=W('techos','ya');AT(x,buzz(),.3);AT(x,thud(55,8),.8)
AT(S['elige'],horn((26,33,38),.8),.3);AT(W('elige','te'),pop(),.32);x=W('elige','o');AT(x,whoosh(),.5);paso(x,8,.17,.42);lluvia(x,e_('elige')-x,.2,20)
viento(S['peor'],2,.32);x=W('peor','peor');AT(x,boom(),1);AT(x,horn((21,28,33),1.2),.38);ruge(x,1.6,.6);AT(W('peor','lava'),buzz(),.28);AT(W('peor','no'),heart(),.6)
x=S['ceniza'];d=W('ceniza','en')-x;ruge(x,d+.5,1);viento(x,d+.4,.6);AT(x+d-.5,whoosh(),.6);AT(x+d,boom(),1);[AT(x+d+.15+i*.25,knock(),.32) for i in range(7)];x=W('ceniza','ciudad');AT(x,bell(330),.3);viento(x,2,.16)
x=W('forma','dos');AT(x,boom(),.8);AT(x,horn((21,28,33),1.2),.28);AT(W('forma','cubrió')-.4,noise(1,300,2400)*np.sin(np.pi*T(1))**2,.25);x=W('forma','guardó');AT(x,harp(),.3);AT(W('forma','forma'),bell(660),.36)
AT(S['yeso'],pop(),.32);AT(S['yeso']+.05,ding(),.25);x=W('yeso','echó');AT(x,noise(1.6,350,1600)*np.sin(np.pi*T(1.6)/1.6)**.7,.26);x=W('yeso','aparecieron');AT(x,harp(),.36);AT(x+.1,bell(440),.36);AT(W('yeso','tal'),bell(330),.36)
AT(S['fin'],thud(58,8),.7);x=W('fin','te');AT(x,boom(),.9);AT(x,horn((21,28,33),1.2),.3);lluvia(x,fin_+.3-x,.18,20)
