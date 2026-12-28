BPM=118;ORG=.3;DRUM=1.05;A=[[45,52,57],[48,55,60],[41,48,53],[43,50,55]]
e_=lambda l:S[l]+D[l]
quiet=[(W('hook','con')-.1,W('hook','dinosaurios')),(W('noche','no')-.1,W('noche','noche')),(W('tri','pero')-.15,W('tri','elefante')),(W('rex','película')+.35,W('rex','error')),(W('ve','mordida')+.3,W('ve','huesos')),(W('raptor','no')-.2,W('raptor','plumas')),(W('aste','estrella')+.3,W('aste','es',1)),(W('peor','posibles')+.3,W('peor','último'))]
#FX
def rug(t,g=.8,d=1.1,f=70):
    x=T(d);e=np.minimum(x*14,1)*np.exp(-x*2.6);w=np.sin(2*np.pi*np.cumsum(f*(1+.5*np.exp(-x*3))+9*np.sin(2*np.pi*23*x))/sr);AT(t,np.tanh(3*w)*e*.5+noise(d,90,1100)*e*.9,g)
def paso(t,g=.9):AT(t,thud(38,9),g);AT(t,noise(.18,60,400)*np.exp(-T(.18)*16),g*.5)
def pasos(a,b,s=.5,g=.8):
    k=0
    while a+k*s<b:paso(a+k*s,g);k+=1
def furt(t0,n=5,s=.22,g=.38,b=(45,46,48,46,44,45)):
    for k in range(n):AT(t0+k*s,pizz(hz(b[k%6])),g)
def grillos(a,b,g=.09):
    k=0
    while a+k*.42<b:
        for j in range(3):AT(a+k*.42+j*.05,np.sin(2*np.pi*4300*T(.03))*np.exp(-T(.03)*60),g)
        k+=1
AT(0,whoosh(),.5);rug(.02,.75);pasos(.1,W('hook','día'),.24,.6);x=W('hook','día');AT(x,pop(),.4);AT(x,ding(),.32);x=W('hook','dinosaurios');AT(x,boom(),1);rug(x,1);AT(x,horn((33,40,45),1),.34)
AT(S['viaje']+.05,harp(),.32);AT(S['viaje']+.05,whoosh(),.5);x=W('viaje','sesenta');AT(x,roll(max(.4,W('viaje','pasado')-x)),.3);AT(W('viaje','pasado'),ding(),.42);x=W('viaje','calor');AT(x,noise(.6,1500,6000)*np.exp(-T(.6)*5),.22);AT(x,pop(),.35)
for k in range(8):AT(W('viaje','día')+k*.16,knock(),.3)
AT(W('viaje','media'),ding(),.4)
AT(S['noche']+.03,harp(),.24);pasos(W('noche','porque'),W('noche','noche'),.42,.85);x=W('noche','noche');AT(x,boom(),.9);rug(x,.5,.8,55);AT(x,horn((38,41,44),.9),.28)
furt(S['tri']+.05,5);x=W('tri','triceratops');AT(x,horn((53,57,60),.6),.26);AT(x,ding(),.32)
for k in range(5):AT(W('tri','plantas')+k*.2,noise(.07,900,5000)*np.exp(-T(.07)*40),.4)
AT(W('tri','vaca'),horn((41,),.6),.36);x=W('tri','elefante');AT(x,boom(),1.1);paso(x,1);AT(x+.04,crowd(.5),.25)
pasos(S['rex'],W('rex','tiranosaurio'),.4,.95);x=W('rex','tiranosaurio');rug(x,.95);AT(x,boom(),.9);AT(x,horn((33,39,45),1),.32);AT(W('rex','te'),scratch(),.3)
for k in range(3):AT(W('rex','quieto')+k*.36,heart(),.6)
x=W('rex','error');AT(x,buzz(.5),.34);AT(x,boom(),1);rug(x,.8)
AT(S['ve']+.02,pop(),.4);AT(W('ve','perfecto'),ding(),.36)
for k in range(3):AT(W('ve','huele')+k*.22,noise(.14,700,3500)*np.exp(-T(.14)*14),.4)
AT(W('ve','mordida'),roll(max(.35,W('ve','huesos')-W('ve','mordida'))),.3);x=W('ve','huesos');AT(x,boom(),1);[AT(x+k*.045,knock(),.9-.15*k) for k in range(5)];AT(x,clang(),.25)
AT(S['vuela']+.1,noise(1,150,1300)*np.sin(np.pi*T(1)),.35);x=W('vuela','reptil');AT(x,whoosh(),.5);AT(x+.4,whoosh(),.4);AT(W('vuela','volador'),horn((57,60,64),.6),.24);x=W('vuela','jirafa');AT(x,boom(),.9);AT(x,ding(),.42)
grillos(S['raptor'],W('raptor','plumas'));[AT(S['raptor']+.2+i*.16,pluck(hz(69+i*2),.4),.2) for i in range(5)];x=W('raptor','escamas');AT(x,pop(),.4);x=W('raptor','no');AT(x,buzz(.35),.28);x=W('raptor','plumas');AT(x,boom(),1);AT(x,harp(),.34);rug(x,.4,.6,190)
grillos(S['estrella'],e_('estrella'),.07);x=W('estrella','estrella');AT(x,harp(),.34);AT(x,ding(),.3);x=W('estrella','y')
for k in range(4):AT(x+(e_('estrella')-x)*k/4,bell(262*2**(k*2/12)),.3)
furt(S['aste']+.05,4);x=W('aste','es',1);AT(x,boom(),1.1);AT(x,noise(1.4,60,900)*np.exp(-T(1.4)*1.5),.6);AT(x,horn((33,36,39),1.2),.36);x=W('aste','diez');AT(x,thud(60,12),.8);AT(W('aste','kilómetros'),boom(),.8)
for k in range(int((W('peor','elegiste')-S['peor'])/.143)):AT(S['peor']+k*.143,knock(),.3)
x=W('peor','elegiste');AT(x,noise(max(.8,e_('peor')-x+.2),50,700)*np.linspace(.2,1,len(T(max(.8,e_('peor')-x+.2)))),.7);x=W('peor','último');AT(x,boom(),1.1);AT(x,crowd(.8),.35);AT(x,horn((32,38,44),1.1),.34)
AT(S['fin']-.05,whoosh(),.5);AT(S['fin'],harp(),.3);x=W('fin','piénsalo');rug(x+.25,.4,.7,60);AT(x,ding(),.36)
