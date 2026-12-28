BPM=96;ORG=.36;DRUM=1.05;A=[[33,40,45],[32,38,41],[29,36,41],[28,35,40]]
e_=lambda l:S[l]+D[l]
quiet=[(W('luz','y'),e_('luz')),(S['madre'],e_('madre'))]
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
AT(.02,whoosh(),.6);AT(.1,boom(),1.1);pub(0,3.2,.22);x=W('hook','mike');AT(x,boom(),1.2);AT(x,horn((21,28,33),1.4),.42)
AT(S['joven'],whoosh(),.4);AT(W('joven','veinte'),thud(60,9),.6);x=W('joven','campeón');AT(x,harp(),.36);pub(x,2.4,.25);AT(W('joven','joven'),ding(),.32)
AT(S['gorila'],pop(),.4);x=W('gorila','diez');[AT(x+i*.08,ding(),.12) for i in range(9)];AT(W('gorila','dólares'),bell(1180),.3);x=W('gorila','para');AT(x,whoosh(),.45);ruge(x,1.6,.5);[AT(x+.55+i*.12,thud(70,12),.42) for i in range(9)]
gong(S['camp'],4,.5);pub(S['camp'],1.6,.3)
AT(S['golpe'],whoosh(),.4);x=W('golpe','llega');[hit(x+.3+i*.62,.7) for i in range(3)];x=W('golpe','tú');AT(x,whoosh(),.55);AT(x,horn((26,33,38),1.1),.25);[AT(x+i*.6,heart(),.8) for i in range(6)]
hit(S['fuerza']+.05,1.2);pub(S['fuerza'],1.6,.28);x=W('fuerza','más');ruge(x,1.2,.5);AT(W('fuerza','seiscientos'),boom(),1);AT(W('fuerza','kilos'),clang(),.2)
AT(S['luz'],whoosh(),.6);x=W('luz','tu',1);[AT(x+i*.21,thud(64,9),.5*(.85**i)) for i in range(6)];x=W('luz','y');AT(x,thud(42,6),1);[AT(x+.4+i*.6,heart(),.7) for i in range(3)];AT(x+.75,buzz(),.12)
AT(S['treinta'],pop(),.36);x=W('treinta','un');gong(x,1,.4);pub(x,1.8,.2);x=W('treinta','le');[AT(x+i*.13,knock(),.24) for i in range(11)];x=W('treinta','treinta');gong(x,2,.36);AT(x,boom(),.8)
AT(S['nadie'],whoosh(),.4);x=W('nadie','subió');AT(x,horn((28,35,40),1.2),.3);pub(x,2,.2);x=W('nadie','casi');AT(x,thud(55,7),.8);AT(x,bell(220),.26)
AT(S['madre'],bell(196),.34);AT(S['madre']+.4,bell(207),.26);[AT(W('madre','veintitrés')+i*.6,heart(),.8) for i in range(3)]
hit(S['cae']+.08,.9);AT(S['cae']+.5,thud(40,6),1);pub(S['cae'],1.8,.28);x=W('cae','pero');AT(x,harp(),.32);AT(x,horn((33,40,45),1.2),.3);pub(x,1.8,.24)
gong(S['gana'],1,.42);AT(S['gana']+.4,whoosh(),.4);x=W('gana','noqueó');hit(x,1.3);AT(x,horn((21,28,33),1.4),.4);x=W('gana','mike');AT(x+.1,thud(38,5),1);pub(x,3,.42);gong(x+.3,4,.4)
AT(S['fin'],thud(58,8),.6);x=W('fin','cuántos');AT(x,whoosh(),.4);hit(fin_-.12,1.2)
