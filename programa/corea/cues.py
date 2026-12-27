BPM=108;ORG=.3;DRUM=1.05;A=[[45,52,57],[44,52,56],[41,48,53],[40,47,52]]
e_=lambda l:S[l]+D[l]
quiet=[(W('hook','por')-.05,W('hook','día')),(W('radio','pared')+.35,W('radio','propaganda')),(W('celu','no')-.15,W('celu','internet')),(W('titere','ahora')+.3,W('titere','estado')),(W('foto','a')-.1,W('foto','escondidas')),(W('sangre','depender')+.3,W('sangre','bisabuelo')),(W('voto','táchalo')+.4,W('voto','delante')),(W('usb','puede')-.2,W('usb','vida')),(W('otra','luz')+.2,W('otra','punto'))]
#FX
def fanf(t,g=.3,b=50):
    for i,(k,d) in enumerate([(0,.16),(0,.16),(7,.2),(12,.7)]):AT(t+[0,.17,.34,.52][i],horn((b+k,b+k+7),d+.1),g)
def furt(t0,n=5,s=.22,g=.38,b=(45,48,52,53,52,48)):
    for k in range(n):AT(t0+k*s,pizz(hz(b[k%6])),g)
def marcha(t,n=5,s=.27,g=.5):
    for k in range(n):AT(t+k*s,thud(70,14),g);AT(t+k*s,noise(.05,900,5000)*np.exp(-T(.05)*60),g*.5)
def clic(t,g=.5):AT(t,noise(.03,2500,9000)*np.exp(-T(.03)*90),g);AT(t+.07,noise(.04,1800,8000)*np.exp(-T(.04)*70),g*.8)
AT(0,whoosh(),.4);marcha(.05,4);x=W('hook','corea');AT(x,boom(),1);fanf(x,.3,45);marcha(x+.1,4);x=W('hook','día');AT(x,boom(),.8);AT(x,scratch(),.25)
AT(S['radio']+.05,ding(),.3);AT(S['radio']+.4,ding(),.22);x=W('radio','parlante');AT(x-.15,buzz(.35),.4);AT(x,boom(),.8);x=W('radio','propaganda');fanf(x-.1,.34,50);AT(x,boom(),.7)
x=W('visita','obligatorio');AT(x,thud(45,8),1);AT(x,boom(),.8);marcha(W('visita','y'),6);x=W('visita','casa');[AT(x+i*.14,knock(),.8) for i in range(3)];[AT(W('visita','casa',1)+.1+i*.14,knock(),.7) for i in range(3)];AT(W('visita','funcione'),ding(),.45)
furt(S['celu']+.05,4);x=W('celu','internet');AT(x,buzz(.4),.4);AT(x,boom(),.8);x=W('celu','red');AT(x,pop(),.4);AT(W('celu','gobierno'),horn((38,45),.7),.32)
x=S['titere']+.15
for k in range(9):clic(x+k*.13,.28)
x=W('titere','cambia');AT(x-.2,whoosh(),.5);AT(x,scratch(),.4);AT(x,boom(),.7);x=W('titere','estado');[AT(x+i*.1,pluck(hz(57-i*3),.3),.4) for i in range(4)];AT(W('titere','títere'),horn((41,47),.6),.3)
[AT(S['foto']+.1+i*.25,knock(),.35) for i in range(5)];x=W('foto','cinco');AT(x,ding(),.3);x=W('foto','captura');[clic(x+i*.22,.7) for i in range(4)];AT(x,boom(),.6);x=W('foto','escondidas');[AT(x+i*.35,heart(),.6) for i in range(2)];AT(x,horn((38,44),.7),.26)
AT(S['abuela']+.05,harp(),.34);furt(S['abuela']+.4,6,.2,.36,(57,60,64,65,64,60));AT(W('abuela','abuela'),ding(),.3);x=W('abuela','necesitas');AT(x,scratch(),.4);AT(x,boom(),.9);x=W('abuela','permiso');AT(x,pop(),.4);AT(x+.2,thud(45,8),1)
furt(S['sangre']+.05,4);AT(S['sangre']+.1,pop(),.4);AT(S['sangre']+.3,pop(),.4);x=W('sangre','puede');AT(x,whoosh(),.4);u=max(.5,W('sangre','lo')-x);[AT(x+i*u/4.4,thud(60,10),.7) for i in range(4)];x=W('sangre','bisabuelo');AT(x,boom(),.9);AT(x,horn((53,52),.6),.3)
fanf(S['voto']+.02,.34,53);AT(S['voto']+.1,crowd(1.2),.5);x=W('voto','solo');AT(x,pop(),.5);AT(x,horn((51,50),.6),.28);AT(W('voto','no'),pluck(hz(64),.3),.35);x=W('voto','táchalo');AT(x,noise(.16,1500,6000)*np.sin(np.pi*T(.16)/.16),.45);AT(x+.22,noise(.16,1500,6000)*np.sin(np.pi*T(.16)/.16),.45);x=W('voto','delante');AT(x,boom(),.9);AT(x,roll(.8),.3);[AT(x+.1+i*.38,heart(),.6) for i in range(3)]
furt(S['usb']+.05,5,.26,.34);x=W('usb','novela');AT(x-.05,harp(),.34);AT(W('usb','surcoreana'),bell(660),.25);x=W('usb','según');AT(x,whoosh(),.4);AT(x+.05,thud(60,10),.7);x=W('usb','compartirla');AT(x,pop(),.4);AT(x,roll(max(.5,W('usb','vida')-x)),.36);x=W('usb','vida');AT(x,boom(),1.1);AT(x,thud(40,6),1);AT(x,horn((33,39,45),1),.34)
x=W('otra','luz');AT(x,knock(),.6);x=W('otra','y');[AT(x+i*.22,knock(),.35) for i in range(5)];x=W('otra','el');AT(x-.05,buzz(.35),.42);AT(x,boom(),.9);fanf(x+.05,.36,50)
AT(S['fin'],ding(),.3);AT(W('fin','piensa'),whoosh(),.5);marcha(W('fin','piensa')+.05,4)
