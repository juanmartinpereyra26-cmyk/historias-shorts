BPM=100;ORG=.42;DRUM=.95;A=[[45,52,57],[41,48,53],[48,52,55],[43,50,55]]
e_=lambda l:S[l]+D[l]
quiet=[(S['hook'],W('hook','día')),(W('lanc','le'),e_('lanc')),(W('ryan','porque'),e_('ryan')),(S['dest'],W('dest','pero')),(W('fin','y'),e_('fin'))]
#FX
def fanf(t,g=.3,b=50):
    for i,(k,d) in enumerate([(0,.16),(0,.16),(7,.2),(12,.7)]):AT(t+[0,.17,.34,.52][i],horn((b+k,b+k+7),d+.1),g)
def furt(t0,n=5,s=.22,g=.38,b=(45,48,52,53,52,48)):
    for k in range(n):AT(t0+k*s,pizz(hz(b[k%6])),g)
def marcha(t,n=5,s=.27,g=.5):
    for k in range(n):AT(t+k*s,thud(70,14),g);AT(t+k*s,noise(.05,900,5000)*np.exp(-T(.05)*60),g*.5)
def clic(t,g=.5):AT(t,noise(.03,2500,9000)*np.exp(-T(.03)*90),g);AT(t+.07,noise(.04,1800,8000)*np.exp(-T(.04)*70),g*.8)
def ola(t,d=1.6,g=.25):AT(t,noise(d,150,1400)*np.sin(np.pi*T(d)/d)**2,g)
def viento(t,d=1.2,g=.25):AT(t,noise(d,200,900)*np.sin(np.pi*T(d)/d)**2,g)
def paso(t,n,dt=.24,g=.4):[AT(t+i*dt,knock(),g) for i in range(n)]
def ruge(t,d,g=.5):AT(t,noise(d,28,150)*np.sin(np.pi*T(d)/d)**.6,g)
def amor(t,g=.26):[AT(t+i*.11,bell(f),g) for i,f in enumerate((523,659,784,1047))]
def expl(t,g=.8):AT(t,noise(1.3,30,900)*np.exp(-T(1.3)*4),g);AT(t,boom(),g)
def lejos(t,d,g=.16):[AT(t+i*.55+(i%3)*.12,noise(.8,30,220)*np.exp(-T(.8)*5),g*2) for i in range(int(d/.55))]
def bala(t,n=4,g=.1):[AT(t+i*.21,noise(.12,2500,7000)*np.exp(-T(.12)*30),g) for i in range(n)]
fin_=e_('fin')
AT(0,noise(fin_+.6,90,420),.06);lejos(1.2,fin_-2)
AT(.02,boom(),1);[AT(i*S['lanc']*.1,knock(),.45) for i in range(4)];[AT(.1+i*.6,heart(),.7) for i in range(3)];ola(.1,1.8,.3);x=W('hook','se');AT(x,clang(),.35);AT(x,noise(.7,60,400)*np.sin(np.linspace(0,np.pi,int(.7*sr))),.5);x=W('hook','día');expl(x,.9);AT(x,horn((26,33,38),1.5),.45)
x=W('lanc','treinta');AT(x-.05,whoosh(),.4);[AT(x+.1+i*.045,knock(),.16) for i in range(28)];x=W('lanc','casi');ola(x,1.4,.4);x=W('lanc','vomitan');AT(x,scratch(),.25);AT(x+.35,splash(.7),.4);x=W('lanc','al');AT(x,whoosh(),.35);x=W('lanc','le');[AT(x+i*.07,knock(),.2) for i in range(16)];AT(x,heart(),.8);AT(x+.5,heart(),.8)
x=S['tanq'];AT(x,ding(),.3);AT(W('tanq','veintinueve'),harp(),.3);[AT(x+.3+i*.09,noise(.09,60,500),.18) for i in range(22)];x=W('tanq','que');AT(x,pop(),.4);AT(x+.1,ding(),.3);x=W('tanq','bueno');AT(x,scratch(),.35);AT(x+.2,splash(1.2),.6);[AT(x+.5+i*.12,pop(),.2) for i in range(8)];x=W('tanq','se');[AT(x+i*.055,knock(),.24) for i in range(24)];x=W('tanq','veintisiete');AT(x,boom(),1);AT(x,buzz(),.16)
x=S['ramp'];AT(x,clang(),.5);expl(x+.55,.7);AT(x+.5,splash(1),.5);x=W('ramp','saltas');AT(x,whoosh(),.5);AT(x+.65,splash(1.6),.9);x=W('ramp','y');ola(x,2,.45);bala(x+.3,5);AT(W('ramp','cuello'),boom(),.8)
x=S['arena'];AT(x,splash(.8),.5);paso(x,5,.2,.4);x=W('arena','trescientos');AT(x-.1,whoosh(),.5);AT(x,boom(),.8);x=W('arena','y');bala(x,6);AT(x,harp(),.22);x=W('arena','árbol');AT(x,buzz(),.2);AT(x,thud(55,7),.7)
AT(S['cruz'],whoosh(),.35);AT(S['cruz']+.1,clang(),.3);x=W('cruz','las');y=W('cruz','hoy');x+=(y-x)*.55;AT(x,clang(),.7);AT(x,boom(),1);AT(x+.05,splash(1),.4);bala(y,8,.13);[AT(y+.2+i*.4,clang(),.12) for i in range(3)];AT(W('cruz','escudo'),ding(),.35)
x=S['hitl'];AT(x,whoosh(),.3);y=W('hitl','durmiendo');[AT(y+.1+i*1.1,noise(.7,70,260)*np.sin(np.linspace(0,np.pi,int(.7*sr))),.55) for i in range(3)];x=W('hitl','nadie');AT(x,scratch(),.25);AT(x+.15,pop(),.4);AT(x+.6,pop(),.4)
x=S['ryan'];expl(x+.1,.4);AT(W('ryan','ryan'),bell(660),.34);AT(W('ryan','ryan'),pop(),.45);AT(W('ryan','casi'),harp(),.34);x=W('ryan','soldado');paso(x,5,.26,.3);amor(W('ryan','casa'),.22);x=W('ryan','porque');AT(x,noise(.2,1500,5000)*np.exp(-T(.2)*14),.2);x=W('ryan','tres');[(AT(x+i*.22,thud(50,6),.7),AT(x+i*.22,bell(220),.2)) for i in range(3)]
x=S['dest'];viento(x,1.6,.35);AT(x+.2,heart(),.8);AT(x+.8,heart(),.8);x=W('dest','pero');AT(x,horn((33,40,45),1.8),.5);ola(x+.3,2,.35);x=W('dest','casi');AT(x,noise(1,60,300)*np.sin(np.linspace(0,np.pi,int(sr))),.5);AT(W('dest','fondo'),clang(),.3);x=W('dest','y');[expl(x+i/2.4,.8) for i in range(max(2,int((e_('dest')-x)*2.4)))]
x=S['coro'];AT(x,whoosh(),.35);bala(x,6);AT(W('coro','aquí'),thud(50,6),.7);AT(W('coro','muertos'),boom(),.7);x=W('coro','morir');expl(x,.7);AT(x,horn((28,35,40),1.2),.4)
x=S['cima'];paso(x,9,.15,.45);expl(x+.15,.6);bala(x+.3,5);x=W('cima','trepas');paso(x,4,.2,.4);AT(x,whoosh(),.4);AT(W('cima','arriba'),harp(),.4);x=W('cima','y');viento(x,1.8,.35);AT(x,horn((33,40,45,52),2),.35)
x=S['fin'];amor(x,.24);AT(x,horn((36,43,48),2),.35);AT(W('fin','mil'),boom(),.8);x=W('fin','y');AT(x,whoosh(),.45);[AT(x+.1+i*.5,heart(),.85) for i in range(6)];x=W('fin','abrirse');AT(x,clang(),.5);AT(x,noise(.7,60,400)*np.sin(np.linspace(0,np.pi,int(.7*sr))),.6)
