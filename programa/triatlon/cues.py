BPM=96;ORG=.36;DRUM=1.05;A=[[33,40,45],[32,38,41],[29,36,41],[28,35,40]]
e_=lambda l:S[l]+D[l]
quiet=[(W('cuerpo','se'),e_('cuerpo')),(W('chris','nadie'),e_('chris')),(S['flex'],e_('flex'))]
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
AT(.02,whoosh(),.6);AT(.1,horn((26,33,38),1.2),.36);pub(0,3,.26);AT(.12,boom(),1);x=W('hook','triatlón');AT(x,boom(),1.1);AT(x,ding(),.3)
AT(S['iron'],whoosh(),.4);x=W('iron','ironman');AT(x,clang(),.3);AT(x,boom(),.9);[AT(x+.35+i*.3,pop(),.36) for i in range(3)];x=W('iron','diecisiete');[AT(x+i*.22,knock(),.3) for i in range(9)];AT(W('iron','terminarlo'),bell(440),.3)
AT(S['primero'],harp(),.3);x=W('primero','quince');AT(x,ding(),.32);pub(x,1.4,.2);x=W('primero','solo');[AT(x+i*.14,buzz(),.12) for i in range(3)];AT(W('primero','doce'),thud(55,8),.8)
AT(S['camp']-.05,horn((33,33),.5),.3);AT(S['camp']+.12,noise(1.1,300,5000),.5);AT(S['camp']+.12,boom(),1.1);pub(S['camp'],1.4,.24)
x=S['nado'];[AT(x+i*.42,noise(.35,400,3500),.2) for i in range(int(D['nado']/.42))];x=W('nado','entre');[hit(x+.29+i*.645,.75) for i in range(int((S['nado']+D['nado']-x)/.645)+1)]
AT(S['bici'],noise(.7,300,4000),.4);x=W('bici','pedaleas');AT(x,whoosh(),.55);[AT(x+i*.11,knock(),.13) for i in range(24)];AT(W('bici','ciento'),thud(58,9),.6)
AT(S['mara'],harp(),.38);pub(S['mara'],.9,.3);x=W('mara','no');AT(x,boom(),1.3);AT(x,buzz(),.24);x=W('mara','ahora');[AT(x+i*.36,thud(66,12),.5) for i in range(8)];AT(W('mara','maratón'),horn((21,28,33),1.2),.3)
AT(S['cuerpo'],whoosh(),.4);AT(S['cuerpo']+.1,noise(2.2,100,900),.22);AT(W('cuerpo','nueve'),boom(),.9);x=W('cuerpo','tus');[AT(x+i*.55,heart(),.7) for i in range(3)];x=W('cuerpo','se');AT(x,thud(42,6),1);[AT(x+.15+i*.2,buzz(),.08) for i in range(3)]
AT(S['julie'],thud(48,7),.8);x=W('julie','julie');AT(x,ding(),.32);pub(x,1.7,.22);x=W('julie','y');AT(x,thud(50,6),.8);[AT(x+.3+i*.4,thud(74,14),.3) for i in range(4)];pub(x,1.8,.26)
AT(S['chris'],bell(392),.24);x=W('chris','chris');AT(x,harp(),.36);AT(x,ding(),.3);AT(W('chris','nadie'),thud(40,6),.9);AT(W('chris','jamás'),bell(220),.24)
AT(S['flex'],bell(262),.26);AT(W('flex','una'),ding(),.32);AT(W('flex','una')+.5,heart(),.7)
AT(S['cae'],whoosh(),.4);h=(W('cae','pero')-S['cae'])/2;[hit(S['cae']+h*i+h*.62,.9) for i in range(2)];x=W('cae','pero');AT(x,harp(),.32);AT(x,horn((33,40,45),1.2),.3);pub(x,1.6,.22)
x=S['gana'];[AT(x+i*.3,knock(),.28) for i in range(6)];pub(x,2,.18);x=W('gana','cruzó');AT(x,boom(),1.3);AT(x,horn((33,40,45,49),1.8),.42);AT(x+.1,harp(),.4);pub(x,3.2,.42)
AT(S['fin'],thud(58,8),.6);x=W('fin','hasta');AT(x,whoosh(),.4);AT(fin_-.12,boom(),1.1)
