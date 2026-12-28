BPM=96;ORG=.34;DRUM=1.1;A=[[33,40,45],[29,36,41],[31,38,43],[28,35,40]]
e_=lambda l:S[l]+D[l]
quiet=[(W('explota','reactor'),W('explota','explotó')),(W('turno','te',1),W('turno','biorrobot')),(S['reloj'],S['corre']),(S['invisible'],W('invisible','pero'))]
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
def tic(t,g=.3):AT(t,noise(.012,2500,9000)*np.exp(-T(.012)*300),g)
def geiger(t,d,a=8,b=30,g=.3):
    import random;r=random.Random(int(t*100));x=0
    while x<d:tic(t+x,g*(.6+.4*r.random()));x+=r.expovariate(1)/(a+(b-a)*x/d)
def metal(t,g=.6):AT(t,clang(),g);AT(t,thud(60,9),g*.8)
fin_=e_('fin')
AT(0,noise(fin_+.6,120,700),.03)
AT(.02,whoosh(),.4);AT(.2,boom(),.9);geiger(.3,W('hook','chernóbil')-.3,10,34,.34);x=W('hook','chernóbil');AT(x,boom(),1);AT(x,horn((21,28,33),1.3),.4)
AT(S['explota'],pop(),.35);x=W('explota','explotó');AT(x-.5,whoosh(),.5);AT(x,boom(),1.3);AT(x,noise(1.6,60,1400)*np.exp(-T(1.6)*2.4),.7);[metal(x+.45+i*.23,.3) for i in range(4)]
x=W('explota','pedazos');metal(x,.7);geiger(x,e_('explota')-x,14,46,.36);AT(W('explota','radiactivos'),buzz(),.2)
AT(W('robots','robots'),ding(),.36);AT(W('robots','robots')+.15,ding(),.26);x=W('robots','pero');geiger(x,e_('robots')-x-.6,18,60,.34);x=W('robots','quema');[AT(x+i*.21,buzz(),.24) for i in range(4)];x=W('robots','mueren');metal(x,.9);AT(x,boom(),.8);AT(x,scratch(),.25)
x=W('turno','toca');AT(x,thud(58,8),.9);AT(x,horn((26,33,38),.9),.3);AT(W('turno','llaman'),heart(),.6);x=W('turno','biorrobot');AT(x,boom(),1);AT(x,horn((21,28,33),1.2),.4);AT(x,clang(),.35)
AT(S['plomo'],whoosh(),.3);AT(W('plomo','trajes'),buzz(),.24);x=W('plomo','planchas');metal(x,.7);metal(W('plomo','plomo'),.8);metal(W('plomo','propias'),.45)
x=S['reloj'];AT(x,bell(880),.4);[AT(x+i*.25,knock(),.34) for i in range(int((S['corre']-x)/.25))];x=W('reloj','ni');AT(x,boom(),.8);AT(x,horn((26,33,38),.7),.3)
x=S['corre'];AT(x,whoosh(),.5);paso(x,5,.17,.45);x=W('corre','pedazo');metal(x,.6);geiger(x,W('corre','tiras')-x,20,60,.36);x=W('corre','tiras');AT(x,whoosh(),.5);x=W('corre','agujero');AT(x,thud(45,6),.9);AT(x+.1,clang(),.4);x=W('corre','vas');AT(x,boom(),.7);paso(x,4,.16,.45)
viento(S['invisible'],2,.3);AT(W('invisible','ves'),pop(),.25);AT(W('invisible','hueles'),pop(),.25);x=W('invisible','metal');AT(x,bell(1250),.4);AT(x,clang(),.4)
x=S['bajas'];geiger(x,D['bajas'],16,70,.4);x=W('bajas','más');AT(x,boom(),.8);[AT(x+i*.55,heart(),.6) for i in range(3)];AT(W('bajas','años'),horn((21,28,33),1),.3)
AT(S['hombres'],thud(58,8),.6);paso(S['hombres'],8,.3,.34);x=W('hombres','tres');AT(x,boom(),1);AT(x,horn((33,40,45),1.4),.34);x=W('hombres','hicieron');AT(x,harp(),.32);AT(W('hombres','pudieron'),bell(660),.34)
AT(S['arco'],harp(),.3);x=W('arco','arco');metal(x,.55);viento(S['arco'],2.4,.25)
AT(S['fin'],thud(58,8),.8);x=W('fin','habrías');geiger(x,fin_+.4-x,14,44,.36);AT(x,boom(),.8);AT(x,horn((21,28,33),1.2),.3)
