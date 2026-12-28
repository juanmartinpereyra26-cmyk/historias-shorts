BPM=84;ORG=.34;DRUM=.8;A=[[38,45,50],[34,41,46],[36,43,48],[33,40,45]]
e_=lambda l:S[l]+D[l]
quiet=[(W('avion','nadie')-.1,S['flash']),(W('flash','todo')-.25,S['golpe']-.05),(W('nube','ciudad')-.1,S['lluvia']),(W('lluvia','sed'),S['sotano']),(W('sotano','papeles')+.3,W('sotano','sobrevivió')),(W('fin','tú')+.3,e_('fin'))]
#FX
def fanf(t,g=.3,b=50):
    for i,(k,d) in enumerate([(0,.16),(0,.16),(7,.2),(12,.7)]):AT(t+[0,.17,.34,.52][i],horn((b+k,b+k+7),d+.1),g)
def furt(t0,n=5,s=.22,g=.38,b=(45,48,52,53,52,48)):
    for k in range(n):AT(t0+k*s,pizz(hz(b[k%6])),g)
def marcha(t,n=5,s=.27,g=.5):
    for k in range(n):AT(t+k*s,thud(70,14),g);AT(t+k*s,noise(.05,900,5000)*np.exp(-T(.05)*60),g*.5)
def clic(t,g=.5):AT(t,noise(.03,2500,9000)*np.exp(-T(.03)*90),g);AT(t+.07,noise(.04,1800,8000)*np.exp(-T(.04)*70),g*.8)
def viento(t,d=1.2,g=.25):AT(t,noise(d,200,900)*np.sin(np.pi*T(d)/d)**2,g)
def ola(t,d=1.8,g=.34):AT(t,noise(d,120,1500)*np.sin(np.pi*T(d)/d)**1.5,g)
def expl(t,g=1):AT(t,boom(),g);AT(t,thud(42,5),g);AT(t,noise(.9,60,900)*np.exp(-T(.9)*5),.55*g)
def sire(t,d=1.7,g=.2):
    x=T(d);f=330+190*np.sin(np.pi*x/d)**1.2;p=2*np.pi*np.cumsum(f)/len(x)*d;AT(t,(np.sin(p)+.45*np.sin(2*p)+.2*np.sin(3*p))*np.sin(np.pi*x/d)**.6*.6,g)
def pito(t,g=.12):x=T(2.4);AT(t,np.sin(2*np.pi*3400*x)*np.minimum(1,x*8)*np.exp(-x*1.3),g)
def pajaro(t,g=.1):
    for i in range(3):x=T(.09);AT(t+i*.13,np.sin(2*np.pi*(2600*x+5200*x*x*(1 if i%2 else -1)))*np.sin(np.pi*x/.09),g)
fin_=e_('fin')
AT(0,noise(fin_+.6,900,5200),.02)
expl(0,.85);AT(0,horn((26,33,38),1.2),.32);x=W('hook','despertaras');AT(x,whoosh(),.3);x=W('hook','hiroshima');AT(x,boom(),.8);AT(W('hook','bomba'),horn((26,33,39),1),.3)
AT(S['sirena'],ding(),.3);x=W('sirena','suena');sire(x,1.9,.2);AT(x,boom(),.4);x=W('sirena','pero');AT(x,harp(),.25);AT(W('sirena','peligro'),ding(),.3)
AT(S['calle'],harp(),.28);pajaro(S['calle']+.5);x=W('calle','tranvía');AT(x-.1,bell(1250),.26);AT(x+.16,bell(1250),.26);[AT(x+.3+i*.17,knock(),.14) for i in range(6)];pajaro(W('calle','mañana'))
[AT(S['avion']+i*.5,knock(),.2) for i in range(2)];AT(W('avion','brilla'),bell(1900),.3);AT(W('avion','brilla'),noise(3.6,70,240)*np.minimum(1,T(3.6)),.16);x=W('avion','nadie');AT(x,heart(),.55);AT(x+.8,heart(),.55);x=W('avion','avión');AT(x,horn((26,32,38),1),.26)
x=S['flash'];AT(x+.05,heart(),.6);x=W('flash','todo');AT(x-.02,bell(2400),.16);pito(x,.13);pito(W('flash','ni'),.08)
x=S['espera'];AT(x+.1,heart(),.6);AT(x+.95,heart(),.5);[AT(W('espera',w,n),knock(),.55) for w,n in(('uno',0),('dos',0),('tres',1))];[AT(W('espera',w,n)+.03,heart(),.7) for w,n in(('uno',0),('dos',0),('tres',1))];x=W('espera','cuentas');d=S['golpe']-x;AT(x,noise(d,60,420)*(T(d)/d)**2.5,.55)
x=S['golpe'];expl(x-.03,1);AT(x+.2,boom(),.8);AT(x,horn((26,33,39),1.4),.34);viento(x,2.6,.42);ola(x+.4,3,.4);x=W('golpe','techos');[AT(x+i*.12,knock(),.34) for i in range(5)];AT(x,clang(),.16);x=W('golpe','piso');AT(x,thud(55,8),1);AT(x,boom(),.7)
viento(S['nube'],2.2,.26);x=W('nube','nube');AT(x,horn((26,33,38),1.8),.34);AT(x,boom(),.8);AT(x,noise(2.6,40,260)*np.sin(np.pi*T(2.6)/2.6),.4);viento(W('nube','ciudad'),2.2,.3)
x=S['lluvia'];d=D['lluvia'];AT(x,noise(d,1400,6500)*np.minimum(1,T(d)*2),.075);AT(W('lluvia','negra'),boom(),.6);x=W('lluvia','bebe');AT(x,horn((26,32,38),1.2),.3);[AT(x-1+i*.21,pop(),.12) for i in range(4)]
x=S['sotano'];viento(x,1.5,.22);AT(W('sotano','un'),harp(),.24);[AT(W('sotano','bajado')+i*.24,knock(),.3) for i in range(4)];x=W('sotano','papeles')+.25;expl(x,1);AT(x,clang(),.14);x=W('sotano','sobrevivió');AT(x,harp(),.45);AT(x,ding(),.34)
AT(S['tranvia'],harp(),.3);viento(S['tranvia'],1.4,.16);x=W('tranvia','tranvía');AT(x,bell(1250),.3);AT(x+.26,bell(1250),.3);[AT(x+.4+i*.2,knock(),.16) for i in range(6)];pajaro(W('tranvia','andar'))
x=W('fin','habrías');AT(x,noise(1.6,70,240)*np.minimum(1,T(1.6)*2),.2);AT(x,heart(),.5);AT(W('fin','cielo'),bell(2400),.22);pito(W('fin','cielo'),.07)
