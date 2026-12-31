BPM=92;ORG=.36;DRUM=1.05;A=[[33,40,45],[29,36,41],[26,33,38],[28,35,40]]
e_=lambda l:S[l]+D[l]
quiet=[(W('ventana','ventanilla')+.5,e_('ventana')),(S['vivo'],W('vivo','no')),(W('hueso','y'),e_('hueso')),(W('dulces','y'),e_('dulces')),(W('regla','pero'),W('regla','empiezas')),(W('rio','qué'),e_('rio')),(S['noche'],e_('noche')),(S['voces'],W('voces','no')),(W('real','de'),e_('real')),(W('cine','a'),W('cine','un'))]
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
AT(0,boom(),1.4);AT(0,horn((21,28,33),1.6),.42);viento(0,D['hook']+.8,1.2);lat(.2,D['hook'],.8,.4);x=W('hook','con');hit(x,1.2)
x=S['avion'];hit(x,1.6);AT(x,horn((21,27,33),1.6),.46);alarma(x,3,.14);x=W('avion','se');grieta(x,1);grieta(x+.35,.9);hit(x+.5,1.5);ruge(x,1.8,1);viento(x,2,.8)
x=S['ventana'];AT(x,pop(),.4);viento(x,2,.35);x=W('ventana','ventanilla');AT(x,harp(),.3);AT(x+.4,buzz(),.18)
x=S['abajo'];AT(x,whoosh(),.8);AT(x,horn((28,27,26),2),.4);dd=W('abajo','pum')-x;viento(x,dd,1);lat(x,dd,1,.36);[AT(x+dd-.7+i*.1,noise(.08,500,3500),.35) for i in range(7)];x=W('abajo','pum');hit(x,2);grieta(x,1);grieta(x+.15,.9);ruge(x,1,1)
x=S['vivo'];viento(x,2.4,.2);lat(x,W('vivo','no')-x,.9,.6);x=W('vivo','no');hit(x,1.1);x=W('vivo','sigues');AT(x,harp(),.45);AT(x,horn((33,40,45,49),1.6),.46);AT(x,bell(1320),.3)
x=S['hueso'];x=W('hueso','hueso');grieta(x,1);hit(x,1.1);AT(x,horn((21,27,33),1.3),.4);x=W('hueso','y');viento(x,e_('hueso')-x+.3,.3);alas(x+.2,10,.25)
x=S['dulces'];AT(x,pop(),.4);AT(x,bell(660),.2);x=W('dulces','una');AT(x,noise(.3,2500,8000),.14);AT(x+.4,harp(),.28);x=W('dulces','y');[AT(x+.2+i*.3,pop(),.36) for i in range(3)];AT(x+1.1,buzz(),.16)
x=S['regla'];AT(x,horn((28,27),1.2),.28);tic(x,4,.45,.24);x=W('regla','pero');AT(x,whoosh(),.8);x=W('regla','empiezas');hit(x,1.3);AT(x,horn((33,40,45),1.5),.42);paso(x+.2,4,.3,.4)
x=S['agua'];AT(x,harp(),.4);AT(x,bell(880),.2);x=W('agua','sigue');hit(x,1);AT(x,horn((33,40,45,49),1.6),.4);lluvia(x,2,.16,20);x=W('agua','río');AT(x,noise(.6,300,1800),.3);x=W('agua','gente');AT(x,bell(1320),.3);pub(x,1.2,.24)
x=S['rio'];hit(x,1.2);AT(x,noise(.7,400,3000),.5);sorbo(x+.7,2,.3);x=W('rio','qué');lat(x,e_('rio')-x,1,.45);AT(x,horn((21,22,28),2.2),.36);x=W('rio','mejor');AT(x,noise(.4,300,1500),.35);AT(x,boom(),.8)
x=S['noche'];AT(x,horn((26,25),2),.3);[AT(x+i*.19,noise(.04,3500,7000),.1) for i in range(int(D['noche']/.19))];lat(x,D['noche'],.8,.6);x=W('noche','dentro');AT(x,noise(1,900,4200),.16);AT(x,horn((21,22),1.6),.4)
x=S['gusanos'];hit(x,1.9);AT(x,horn((21,27,33),1.7),.5);AT(x,noise(.5,3000,8000),.18);x=W('gusanos','y');sorbo(x,5,.4);AT(x,buzz(),.18);AT(x+.4,boom(),1)
x=S['dias'];dd=D['dias']*.45;[(AT(x+i*dd/11,pop(),.4),AT(x+i*dd/11,bell(520+i*60),.15)) for i in range(11)];x=W('dias','ya');AT(x,boom(),1);AT(x,horn((28,27,21),1.8),.38);[AT(x+.3+i*.5,noise(.3,300,1600),.3) for i in range(4)]
x=S['voces'];AT(x,harp(),.24);pub(x+.4,2.2,.16);lat(x,W('voces','no')-x,.8,.5);x=W('voces','son');hit(x,1.4);AT(x,horn((33,40,45,49),1.8),.5);AT(x,harp(),.4);pub(x,2.2,.4);x=W('voces','salvaste');AT(x,bell(1320),.3);AT(x,boom(),1)
x=S['real'];AT(x,noise(.09,2000,7000),.55);AT(x,clang(),.24);AT(x+.1,bell(880),.2);x=W('real','de');AT(x,horn((28,33),2),.26);x=W('real','solo');hit(x,1.1)
x=S['cine'];AT(x,whoosh(),.7);AT(x,bell(660),.22);x=W('cine','un');hit(x,1);AT(x,horn((33,40,45),1.3),.4);x=W('cine','años');tic(x,5,.18,.26);AT(x,harp(),.26);x=W('cine','mismo');hit(x,1.6);AT(x,horn((21,28,33),1.7),.48)
x=S['fin'];AT(x,pop(),.5);AT(x+.4,bell(880),.2);x=W('fin','piénsalo');AT(x,whoosh(),.8);lat(x,fin_-x,.9,.35);viento(x,fin_-x+.3,.9)
