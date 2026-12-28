BPM=96;ORG=.36;DRUM=1.05;A=[[33,40,45],[32,38,41],[29,36,41],[28,35,40]]
e_=lambda l:S[l]+D[l]
quiet=[(S['piojos'],S['pies']),(S['asomar'],W('asomar','asomarte')),(S['noche'],W('noche','y')),(W('salen','nadie'),e_('salen'))]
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
AT(.02,whoosh(),.4);AT(.15,boom(),.7);AT(.5,heart(),.6);AT(1.3,heart(),.6);x=W('hook','trinchera');AT(x,boom(),1);viento(x,2.5,.25);x=W('hook','primera');AT(x,horn((21,28,33),1.4),.42);AT(x,boom(),1.2);ruge(x+.3,2,.4)
AT(S['barro'],ding(),.32);viento(S['barro'],3,.28);x=W('barro','duermes');AT(x,thud(55,8),.6);x=W('barro','con');AT(x,whoosh(),.4);lluvia(x,2,.2,14);AT(W('barro','agua'),thud(80,12),.5)
AT(S['alba'],bell(330),.32);x=W('alba','todos');AT(x,boom(),.9);[AT(x+i*.16,bell(880),.24) for i in range(5)];paso(x+.2,5,.18,.35);x=W('alba','es');AT(x,horn((26,33,38),1.2),.34);[AT(x+.2+i*.55,heart(),.65) for i in range(5)]
x=W('ratas','tantas');AT(x,boom(),.8);AT(x,whoosh(),.4);[AT(x+i*.12,scratch(),.2) for i in range(8)];AT(W('ratas','que'),pop(),.36);AT(W('ratas','perros'),ding(),.28);x=W('ratas','para');AT(x,whoosh(),.5);paso(x,8,.12,.38)
[AT(S['piojos']+i*.13,scratch(),.24) for i in range(6)];x=W('piojos','viven');AT(x,ding(),.32);AT(x+.1,pop(),.35);x=W('piojos','la');lluvia(x,1,.2,18);x=W('piojos','y');AT(x,boom(),.8);AT(x,buzz(),.24);[AT(x+i*.08,pop(),.32) for i in range(5)]
AT(S['pies'],horn((26,33,38),1),.32);AT(W('pies','botas'),thud(50,7),1);x=W('pies','si');viento(x,2,.25);[AT(x+.2+i*.4,pop(),.2) for i in range(4)];x=W('pies','puedes');AT(x,boom(),1.1);AT(x,horn((21,28,33),1.2),.38);AT(x+.5,heart(),.65)
AT(S['asomar'],heart(),.65);AT(S['asomar']+.65,heart(),.65);x=W('asomar','asomarte');AT(x-.15,whoosh(),.6);AT(x,clang(),.3);AT(x,boom(),1.1)
AT(S['noche'],harp(),.38);AT(W('noche','nochebuena'),bell(523),.3);x=W('noche','y');viento(x,2,.2);x=W('noche','alguien')
[AT(x-.5+i*.36,bell(f),.27) for i,f in enumerate((392,440,392,330,392,440,392,330))]
viento(S['salen'],2.4,.22);paso(S['salen']+.2,6,.36,.28);x=W('salen','nadie');AT(x,thud(45,6),.8);[AT(x+.5+i*.7,heart(),.6) for i in range(2)]
AT(S['manos'],harp(),.38);x=W('manos','mano');AT(x,pop(),.4);AT(x+.05,ding(),.34);AT(W('manos','se',1),pop(),.4);AT(W('manos','comida'),bell(440),.28);AT(W('manos','tabaco'),pop(),.38);AT(W('manos','tabaco')+.05,bell(550),.28);x=W('manos','y');AT(x,whoosh(),.4);AT(W('manos','botones'),bell(660),.34);[AT(x+.1+i*.07,clang(),.08) for i in range(5)]
AT(S['pelota'],pop(),.3);x=W('pelota','hasta');paso(x,6,.17,.36);x=W('pelota','pelota');AT(x-.1,whoosh(),.5);AT(x,thud(90,14),1);AT(x,harp(),.36)
AT(S['duro'],horn((21,28,33),1.5),.36);AT(S['duro'],bell(220),.4);x=W('duro','y');AT(x,boom(),1.1);ruge(x,2.6,.6);AT(x+.8,boom(),.7);x=W('duro','casi');[AT(x+i*.33,knock(),.4) for i in range(4)];AT(x,thud(50,7),.9)
AT(S['fin'],harp(),.32);AT(S['fin'],thud(58,8),.6);x=W('fin','habrías');AT(x,whoosh(),.4);AT(W('fin','primero'),boom(),.9);AT(W('fin','primero'),bell(660),.34)
