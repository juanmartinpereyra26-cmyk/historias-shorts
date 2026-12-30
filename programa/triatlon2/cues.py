BPM=92;ORG=.36;DRUM=1.05;A=[[33,40,45],[29,36,41],[26,33,38],[28,35,40]]
e_=lambda l:S[l]+D[l]
quiet=[(S['calam'],W('calam','se')),(W('muro','te'),W('muro','es')),(S['gatea'],W('gatea','así')),(W('fin','y'),W('fin','en'))]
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
AT(.02,whoosh(),.6);AT(.1,horn((26,33,38),1.2),.36);AT(.05,boom(),1.2);[AT(.1+i*.33,thud(66,12),.5) for i in range(3)];x=W('hook','un');AT(x,boom(),1.1);pub(x,1.4,.2);x=W('hook','sin');AT(x,buzz(),.16);AT(x,pop(),.4)
x=S['iron'];AT(x,noise(.6,400,3500),.22);AT(x,boom(),.8);x=W('iron','ciento');AT(x,whoosh(),.45);AT(x,boom(),.9);x=W('iron','y');AT(x,horn((21,28,33),1.2),.32);AT(x,boom(),1.1)
x=S['limite'];AT(x,clang(),.3);[AT(x+i*.2,knock(),.34) for i in range(int((W('limite','ya')-x)/.2))];x=W('limite','ya');AT(x,horn((33,33),.5),.32);AT(x+.1,noise(1.1,300,5000),.55);AT(x+.1,boom(),1.2);pub(x,1.2,.24)
x=S['agua'];[AT(x+i*.714+.3,noise(.3,400,3500),.2) for i in range(4)];[hit(x+.32+i*.714,.7) for i in range(int((W('agua','ya')-x)/.714))];x=W('agua','ya');AT(x,thud(42,6),.9);[AT(x+i*.3,buzz(),.09) for i in range(4)];lat(x,1.6,.6)
lat(S['calam'],W('calam','se')-S['calam'],.8,.4);x=W('calam','se');ruge(x,W('calam','calambre')-x,.6);[grieta(x+.5+i*.45,.4) for i in range(3)];x=W('calam','calambre');hit(x,1.1);AT(x,horn((22,28,34),1.1),.42);AT(x,buzz(),.24);lat(x+.3,1,.9,.32)
AT(S['bici'],noise(.7,300,4000),.35);[AT(S['bici']+i*.13,knock(),.1) for i in range(14)];x=W('bici','te');AT(x,noise(1.4,200,2600),.42);AT(x,boom(),1);lat(x,1,.7,.36);x=W('bici','y');[AT(x+i*.09,ding(),.07) for i in range(16)];AT(x,thud(44,6),.8)
AT(S['mara'],harp(),.26);x=W('mara','y');AT(x,boom(),1.2);[AT(x+i*.17,knock(),.26) for i in range(9)];AT(x,buzz(),.18);x=W('mara','ahora');AT(x,horn((21,28,33),1.5),.42);AT(x,boom(),1.2)
x=S['ampo'];[AT(x+.184+i*.526,thud(46,6),1.1) for i in range(int((W('ampo','la')-x)/.526+.6))];x=W('ampo','la');AT(x,noise(.8,700,4200),.24);[AT(x+.12+i*.2,pop(),.34) for i in range(5)];x=W('ampo','y');ruge(x,1.6,.5);[AT(x+i*.17,pop(),.22) for i in range(7)]
x=S['revien'];dd=W('revien','uñas')-x;[(AT(x+dd*.3+i*dd*.075,pop(),.6),AT(x+dd*.3+i*dd*.075,noise(.14,500,4500),.4)) for i in range(5)];AT(x+dd*.3,boom(),1);x=W('revien','uñas');[AT(x+i*.17,thud(50+i*3,8),.6) for i in range(5)];x=W('revien','y');[AT(x+i*.36,thud(66,12),.6) for i in range(3)];AT(x,horn((21,28),1),.3)
x=S['muro'];[AT(x+i*.36,thud(66,12),.4) for i in range(4)];x=W('muro','te');AT(x,buzz(),.2);[AT(x+i*.3,buzz(),.07) for i in range(1,6)];ruge(x,1.6,.4);x=W('muro','es');dd=W('muro','y')-x;AT(x,whoosh(),.6);AT(x+dd*.35,boom(),1.5);AT(x+dd*.35,thud(40,5),1.2);grieta(x+dd*.35,.7);x=W('muro','y');dd=e_('muro')-x;[AT(x+dd*(.12+.22*i),buzz(),.24) for i in range(2)];[AT(x+i*.05,pop(),.2) for i in range(5)]
x=S['cae'];dd=W('cae','y')-x;[grieta(x+.15+i*.35,.5) for i in range(4)];lat(x,dd,.9,.33);AT(x,horn((22,28,34),1.3),.36);x=W('cae','y');dd=e_('cae')-x;AT(x,whoosh(),.4);hit(x+dd*.45,1.2)
lat(S['gatea'],W('gatea','así')-S['gatea'],.8,.62);viento(S['gatea'],2.2,.2);x=W('gatea','así');AT(x,harp(),.26);AT(x,horn((33,40),1.4),.26);[AT(x+i*.4,noise(.2,300,1800),.24) for i in range(4)]
x=S['cruza'];dd=W('cruza','cruzas')-x;[AT(x+i*.15,knock(),.3) for i in range(int(dd/.15))];pub(x,dd,.2);ruge(x,dd,.4);x=W('cruza','cruzas');AT(x,boom(),1.4);AT(x,horn((33,40,45,49),2),.44);AT(x+.1,harp(),.4);pub(x,3,.42)
x=S['manana'];AT(x,bell(392),.22);x=W('manana','ni');dd=(e_('manana')-x)/4;[AT(x+dd*(i+.95),thud(62,9),.9) for i in range(4)];AT(x+dd*4,pop(),.3)
AT(S['fin'],thud(58,8),.6);x=W('fin','en');[AT(x+i*.33,thud(66,12),.5) for i in range(5)];lat(x,1.6,.7,.33);AT(x,whoosh(),.4);AT(fin_-.12,boom(),1.2)
