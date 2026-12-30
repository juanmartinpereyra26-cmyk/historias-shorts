BPM=92;ORG=.36;DRUM=1.05;A=[[33,40,45],[29,36,41],[26,33,38],[28,35,40]]
e_=lambda l:S[l]+D[l]
quiet=[(W('esca','abajo'),e_('esca')),(S['paso'],e_('pies')),(W('cae','y'),W('gatea','de')),(W('fin','y'),W('fin','hasta'))]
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
viento(0,3.4,.5);AT(.02,whoosh(),.6);AT(.1,horn((26,33,38),1.2),.36);AT(.05,boom(),1.2);x=W('hook','everest');AT(x,boom(),1.2);AT(x,horn((21,28,33),1.5),.4);x=W('hook','sin');AT(x,buzz(),.16);AT(x,pop(),.4);lat(x,1,.6,.4)
x=S['base'];dd=W('base','y')-x;[AT(x+i*dd/8,knock(),.36) for i in range(8)];AT(x,harp(),.22);[AT(x+dd*i/8.5,ding(),.07) for i in range(1,8)];x=W('base','y');hit(x,.9);lat(x,1.5,.9,.36);AT(x,horn((22,28,34),1),.34)
x=S['mal'];dd=W('mal','no')-x;AT(x,noise(max(.5,dd*.8),220,1500),.4);[AT(x+i*.1,pop(),.2) for i in range(7)];x=W('mal','no');viento(x,1.4,.3);AT(x,bell(392),.2);x=W('mal','el');dd=e_('mal')-x;AT(x,horn((22,28,34),1.2),.34);[(AT(x+dd*(.2+i*.17),thud(60,10),.8),AT(x+dd*(.2+i*.17),buzz(),.14)) for i in range(3)]
x=S['casc'];hit(x,1);AT(x,horn((21,28,33),1.5),.36);AT(x+.1,harp(),.24);x=W('casc','bloques');ruge(x,1.4,.6);[grieta(x+.2+i*.5,.4) for i in range(3)];x=W('casc','que');ruge(x,2.2,.9);[grieta(x+.1+i*.36,.55) for i in range(6)];AT(x,boom(),1.2)
x=S['esca'];dd=W('esca','abajo')-x;[AT(x+.15+i*.42,clang(),.16) for i in range(int(dd/.42))];lat(x,dd,.6,.42);x=W('esca','abajo');AT(x,boom(),1.4);viento(x,2.4,.5);AT(x,horn((14,21),2),.36);lat(x+.2,1.6,1,.33)
x=S['tos'];dd=W('tos','algunos')-x;[AT(x+.14+i*.698,noise(.16,400,2600),.5) for i in range(int(dd/.698))];viento(x,2,.25);x=W('tos','algunos');dd=e_('tos')-x;[AT(x+.05+i*.35,noise(.13,400,2600),.36) for i in range(max(1,int(dd*.3/.35)))];x+=dd*.32;[grieta(x+i*.03,1) for i in range(3)];AT(x,boom(),1.5);AT(x,thud(44,6),1);AT(x,buzz(),.2)
x=S['ocho'];AT(x,horn((21,28,33),1.6),.36);AT(x,noise(1.2,300,2400),.2);x=W('ocho','cada');dd=e_('ocho')-x;AT(x,boom(),.9);[AT(x+i*1.1,noise(.6,500,1800),.3) for i in range(int(dd/1.1)+1)];lat(x,dd,.8,.5);AT(x+dd*.3,buzz(),.14)
for a_,b_ in((S['paso'],W('paso','otro')),(W('paso','otro'),e_('paso'))):
    dd=b_-a_;viento(a_,dd,.35);AT(a_+dd*.2,noise(.2,300,1800),.4);AT(a_+dd*.42,thud(58,9),.9);AT(a_+dd*.55,noise(.55,500,1800),.34);lat(a_+dd*.42,dd*.5,.7,.6)
x=S['pies'];AT(x,bell(330),.16);viento(x,2,.3);x=W('pies','se');[grieta(x+i*.3,.4) for i in range(4)];AT(x,horn((22,28,34),1.2),.36);AT(x,boom(),1)
x=S['cima'];dd=W('cima','llegas')-x;[AT(x+i*.4,noise(.18,300,1800),.24) for i in range(int(dd/.4))];AT(x,horn((33,40),1.4),.24);x=W('cima','llegas');AT(x,boom(),1.4);AT(x,horn((33,40,45,49),2),.44);AT(x+.1,harp(),.4);pub(x,1.8,.3)
x=S['giro'];dd=W('giro','más')-x;AT(x,horn((28,33),.6),.24);x+=dd*.35;AT(x,boom(),1.3);AT(x,horn((22,28,34),1.4),.42);AT(x,buzz(),.18);x=W('giro','más');dd=e_('giro')-x;[AT(x+dd*(.12+i*.08),thud(56,9),.8) for i in range(6)]
x=S['cae'];dd=W('cae','y')-x;viento(x,3,.45);lat(x,dd,.9,.33);x=W('cae','y');dd=e_('cae')-x;AT(x,whoosh(),.4);hit(x+dd*.45,1.3)
x=S['gatea'];dd=W('gatea','de')-x;AT(x,noise(max(.8,dd),300,2600),.34);viento(x,4,.45);x=W('gatea','de');[AT(x+i*.4,noise(.22,250,1600),.36) for i in range(int((e_('gatea')-x)/.4))];lat(x,2,.7,.45);AT(x,horn((21,28),1.6),.3)
x=S['vivo'];AT(x,boom(),1.2);AT(x,harp(),.36);AT(x,horn((33,40,45),1.5),.36);pub(x,1.4,.26);x=W('vivo','con');[AT(x+i*.1,ding(),.1) for i in range(9)];AT(x,whoosh(),.4);x=W('vivo','y');dd=e_('vivo')-x;[(AT(x+dd*(.02+i*.31),thud(48,8),1),AT(x+dd*(.02+i*.31),buzz(),.18)) for i in range(2)]
AT(S['fin'],thud(58,8),.6);x=W('fin','hasta');dd=e_('fin')-x;[AT(x+dd*i/5,thud(66-i*4,12),.7) for i in range(4)];lat(x,1.4,.6,.33);AT(fin_-.12,boom(),1.2)
