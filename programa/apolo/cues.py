BPM=96;ORG=.36;DRUM=1.05;A=[[33,40,45],[32,38,41],[29,36,41],[28,35,40]]
e_=lambda l:S[l]+D[l]
quiet=[(S['silencio'],e_('silencio')),(S['frio'],W('frio','duermes')),(S['aire'],W('aire','tu')),(W('radio','la',1),e_('radio'))]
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
AT(0,noise(fin_+.6,60,260),.05)
AT(.02,whoosh(),.4);AT(.15,boom(),.7);x=W('hook','explotara');AT(x,boom(),1.25);AT(x,horn((21,28,33),1.4),.4);ruge(x,2.2,.55);AT(x+.1,clang(),.3);AT(W('hook','luna'),bell(330),.28)
pip(S['viaje'],2,.28);x=W('viaje','vas');AT(x,harp(),.34);AT(W('viaje','trece'),bell(440),.28);x=W('viaje','a');AT(x,whoosh(),.45);[AT(x+i*.11,pop(),.16) for i in range(12)]
AT(S['bum'],heart(),.6);x=W('bum','bum');AT(x-.12,whoosh(),.5);AT(x,boom(),1.35);AT(x,clang(),.36);ruge(x,2.6,.65);x=W('bum','oxígeno');AT(x,boom(),.8);AT(x,noise(.9,900,5000)*np.exp(-T(.9)*3),.18);alarma(x+.3,2)
alarma(S['apaga'],2);x=W('apaga','apaga');AT(x,thud(45,5),1);x=W('apaga','alunizaje');AT(x,horn((26,33,38),1.1),.32);x=W('apaga','ahora');AT(x,boom(),.8);[AT(x+i*.5,heart(),.6) for i in range(3)]
AT(S['bote'],whoosh(),.45);AT(W('bote','módulo'),clang(),.24);AT(W('bote','dos'),pop(),.4);x=W('bote','tres');AT(x,boom(),.95);AT(x,buzz(),.22)
viento(S['frio'],3.2,.32);AT(W('frio','duermes'),bell(220),.24);x=W('frio','vasito');AT(x,ding(),.32);AT(x+.12,pop(),.34);AT(W('frio','día'),thud(60,9),.6)
AT(S['aire'],horn((26,33,38),1.1),.3);x=W('aire','respiración');viento(x,1.3,.32);x=W('aire','envenenando');AT(x,boom(),1);alarma(x+.1,2,.22)
AT(S['filtro'],pop(),.36);x=W('filtro','cuadrados');AT(x,thud(80,12),.9);AT(x,pop(),.3);x=W('filtro','redondo');AT(x,boom(),.9);AT(x,clang(),.3);AT(x+.3,knock(),.5);AT(x+.5,knock(),.5)
AT(S['cinta'],ding(),.32);[AT(W('cinta',w),pop(),.42) for w in ('bolsas','cartón','calcetín')];x=W('cinta','cinta');AT(x,scratch(),.4);AT(x+.12,scratch(),.36);x=W('cinta','funciona');AT(x,harp(),.42);AT(x,bell(660),.3);AT(x,boom(),.7)
AT(S['radio'],whoosh(),.45);x=W('radio','entras');AT(x,boom(),1);ruge(x,2.6,.75);x=W('radio','la',1);AT(x,noise(.9,900,4200),.09);x=W('radio','corta');AT(x,thud(48,6),.9)
[AT(S['silencio']+i*.5,knock(),.24) for i in range(3)];x=W('silencio','nadie');[AT(x+i*.55,heart(),.72) for i in range(3)];AT(x,noise(1.3,900,3800),.035)
x=W('vivos','paracaídas');AT(x-.15,whoosh(),.6);AT(x,boom(),1);AT(x,harp(),.45);x=W('vivos','los');AT(x,bell(523),.3);AT(x+.12,bell(660),.3);AT(x+.24,bell(784),.3);x=W('vivos','vivos');AT(x,boom(),.8);[AT(x+i*.09,pop(),.26) for i in range(7)]
AT(S['fin'],harp(),.32);AT(S['fin'],thud(58,8),.6);AT(W('fin','habrías'),whoosh(),.4);x=W('fin','calma');AT(x,boom(),.9);AT(x,bell(660),.34)
