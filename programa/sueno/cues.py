BPM=92;ORG=.36;DRUM=1.05;A=[[33,40,45],[29,36,41],[26,33,38],[28,35,40]]
e_=lambda l:S[l]+D[l]
quiet=[(W('hook','si'),W('hook','pierdes')),(W('nausea','y'),e_('nausea')),(S['pared'],W('pared','qué')),(W('medico','ni'),e_('medico')),(W('resta','callas'),e_('resta')),(W('duerme','duermes'),W('duerme','y')),(W('cobro','de'),W('cobro','quince')),(S['karma'],W('karma','karma'))]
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
AT(0,horn((21,28,33),1.6),.5);hit(0,1.7);alarma(.05,2,.18);x=W('hook','si');lat(x,e_('hook')-x,.9,.55);x=W('hook','pierdes');hit(x,1.4);AT(x,buzz(),.22)
x=S['moneda'];AT(x,pop(),.4);AT(x+.5,ding(),.35);[AT(x+.7+i*.16,bell(1200+60*i),.1) for i in range(6)];x=W('moneda','y');hit(x,1.2);AT(x,horn((28,27),1.2),.34)
x=S['plan'];AT(x,whoosh(),.6);x=W('plan','no');hit(x,1);x=W('plan','para');AT(x,harp(),.35);AT(x,bell(880),.2)
x=S['fiesta'];AT(x,horn((33,40,45,49),1.4),.42);AT(x,harp(),.3);[AT(x+.3+i*.3,pop(),.4) for i in range(6)];pub(x+.2,2,.2)
x=S['nausea'];AT(x,horn((28,27,26),2),.36);sorbo(x+.5,2,.25);x=W('nausea','náuseas');AT(x,buzz(),.2);x=W('nausea','y');lat(x,e_('nausea')-x,.8,.5)
x=S['pared'];lat(x,W('pared','qué')-x,1,.6);viento(x+.2,2.4,.7);x=W('pared','respira');ruge(x,1.2,.6);x=W('pared','qué');hit(x,1.3);x=W('pared','alucinando');hit(x,1.8);AT(x,horn((21,27,33),1.6),.5)
x=S['cama'];AT(x,harp(),.35);AT(x+.3,bell(660),.18);x=W('cama','sientas');AT(x,noise(.4,200,1500),.3);x=W('cama','levantan');hit(x,1.7);AT(x,clang(),.4);alarma(x+.1,2,.18)
x=S['medico'];AT(x,whoosh(),.6);pip(x+.3,5,.16);x=W('medico','ni');AT(x,horn((26,25),2),.34);lat(x,e_('medico')-x,.8,.5)
x=S['resta'];AT(x,pop(),.4);tic(x+.6,6,.45,.3);x=W('resta','callas');hit(x,1.2);x=W('resta','porque');AT(x,buzz(),.2);AT(x,horn((28,27),1.4),.34)
x=S['pinball'];[AT(x+.2+i*.17,bell((880,1175,1320,988,1568)[i%5]),.17) for i in range(11)];AT(x,knock(),.5);x=W('pinball','ganas');hit(x,1.3);AT(x,horn((33,40,45,49),1.6),.46);AT(x,harp(),.35)
x=S['once'];hit(x,1.5);gong(x,2,.35);x=W('once','récord');AT(x,horn((33,40,45,49),1.8),.52);AT(x,bell(1320),.3);pub(x,1.6,.3)
x=S['duerme'];AT(x,harp(),.35);AT(x,noise(.5,150,900),.3);x=W('duerme','duermes');lat(x,1.6,.5,.8);x=W('duerme','y');AT(x,ding(),.3);AT(x,bell(880),.22)
x=S['real'];AT(x,noise(.09,2000,7000),.55);AT(x,clang(),.24);AT(x+.1,bell(880),.2)
x=S['cobro'];hit(x,1.4);AT(x,horn((26,25,21),2.2),.42);x=W('cobro','de');tic(x,8,.45,.28);x=W('cobro','quince');hit(x,1.4);AT(x,buzz(),.18)
x=S['karma'];AT(x,whoosh(),.5);x=W('karma','karma');hit(x,1.9);gong(x,1,.5);AT(x,horn((21,27,33),1.8),.46)
x=S['fin'];AT(x,pop(),.5);AT(x+.2,clang(),.2);x=W('fin','tú');AT(x,bell(880),.2);x=W('fin','pero');AT(x,whoosh(),.8);lat(x,e_('fin')-x,1,.45)
