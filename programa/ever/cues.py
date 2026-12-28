BPM=96;ORG=.36;DRUM=1.05;A=[[33,40,45],[32,38,41],[29,36,41],[28,35,40]]
e_=lambda l:S[l]+D[l]
quiet=[(S['cuerpo'],W('cuerpo','tu')),(W('mente','que'),e_('mente')),(S['cuerpos'],e_('cuerpos')),(S['desp'],W('desp','abrió'))]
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
AT(.02,whoosh(),.45);AT(.1,boom(),1);viento(0,2.6,.5);x=W('hook','muerte');AT(x,boom(),1.2);AT(x,horn((21,28,33),1.4),.4);ruge(x,1.8,.4);AT(W('hook','everest'),bell(330),.3)
AT(S['zona'],whoosh(),.4);x=W('zona','ocho');AT(x,harp(),.3);AT(W('zona','metros'),thud(60,9),.7);x=W('zona','respiro');viento(x,1,.34);x=W('zona','solo');AT(x,boom(),.9);AT(x+.2,buzz(),.16)
viento(S['cuerpo'],2.6,.3);x=W('cuerpo','tu');[AT(x+i*.55,heart(),.75) for i in range(3)];x=W('cuerpo','morir');AT(x,boom(),1);AT(x,horn((26,33,38),1.1),.3)
AT(S['tanque'],ding(),.34);x=W('tanque','oxígeno');AT(x,pop(),.4);AT(x,noise(.7,1800,6000)*np.exp(-T(.7)*4),.14);x=W('tanque','dura');AT(x,thud(55,7),.7);x=W('tanque','seis');AT(x,boom(),.8);alarma(x+.25,3,.17)
AT(S['torm'],whoosh(),.4);x=W('torm','una');AT(x,boom(),1.35);AT(x,horn((21,28,33),1.4),.42);ruge(x,4,.6);viento(x,2.4,.7);viento(x+1.4,2.8,.6)
viento(S['dedos'],3,.6);viento(S['dedos']+2.2,3.2,.45);AT(W('dedos','congela'),clang(),.22);x=W('dedos','negros');AT(x,boom(),.9);AT(x,horn((26,33,38),1.1),.28);AT(W('dedos','sientes'),thud(48,6),.8)
AT(S['mente'],bell(196),.34);AT(S['mente']+.3,bell(207),.28);AT(W('mente','hablan'),harp(),.3);x=W('mente','que');AT(x,whoosh(),.55);[AT(x+.3+i*.6,heart(),.75) for i in range(3)];AT(W('mente','existen'),boom(),1)
[AT(S['cuerpos']+i*.09,knock(),.17) for i in range(14)];x=W('cuerpos','cuerpos');AT(x,boom(),1);AT(x,horn((21,28,33),1.4),.36);viento(x,2.2,.4)
AT(S['medico'],whoosh(),.4);AT(S['medico']+.1,pop(),.35);AT(W('medico','increíble'),harp(),.34);AT(W('medico','beck'),ding(),.32);x=W('medico','lo');viento(x,2.2,.5);x=W('medico','muerto');AT(x,boom(),1.2);AT(x,horn((26,33,38),1.1),.34)
[AT(S['familia']+.05+i*.06,bell(1180 if i%2 else 990),.12) for i in range(11)];x=W('familia','avisar');AT(x,thud(50,6),.8);AT(x,bell(220),.25)
viento(S['desp'],2,.34);x=W('desp','abrió');AT(x-.1,whoosh(),.5);AT(x,boom(),1.2);AT(x,bell(660),.32);x=W('desp','y');paso(x,5,.3,.42);x=W('desp','campamento');AT(x,harp(),.45);AT(x,boom(),.9);[AT(x+.15+i*.09,pop(),.24) for i in range(6)]
AT(S['precio'],thud(60,9),.7);AT(W('precio','nariz'),knock(),.4);x=W('precio','volvió');[AT(x+i*.12,bell(f),.28) for i,f in enumerate((523,660,784))];AT(W('precio','casa'),harp(),.4)
AT(S['fin'],harp(),.32);AT(S['fin'],thud(58,8),.6);x=W('fin','levantado');AT(W('fin','habrías'),whoosh(),.4);AT(x,boom(),.9);AT(x,bell(660),.34)
