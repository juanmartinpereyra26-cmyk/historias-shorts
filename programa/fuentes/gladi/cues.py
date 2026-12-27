BPM=112;ORG=.28;DRUM=1.1;A=[[50,57,62],[48,55,60],[46,53,58],[45,52,57]]
e_=lambda l:S[l]+D[l]
quiet=[(W('hook','en')-.1,W('hook','día')),(W('come','nada')-.2,W('come','carne')),(W('panza','esa')-.1,W('panza','pancita')),(W('sudor','sudor')+.35,W('sudor','como')),(W('juez','muerte')+.35,W('juez','entrenarte')),(W('pierde','rindes')+.3,W('pierde','decide')),(W('vive','significa')+.4,W('vive','libre')),(W('flama','cuatro',1)+.3,W('flama','volvió'))]
#FX
def fanf(t,g=.3,b=50):
    for i,(k,d) in enumerate([(0,.16),(0,.16),(7,.2),(12,.7)]):AT(t+[0,.17,.34,.52][i],horn((b+k,b+k+7),d+.1),g)
def pub_(t,d=1,g=.45):AT(t,crowd(d),g)
def furt(t0,n=5,s=.22,g=.38,b=(50,53,55,57,55,53)):
    for k in range(n):AT(t0+k*s,pizz(hz(b[k%6])),g)
def choque(t,g=.45):AT(t,clang(),g);AT(t,noise(.08,2500,9000)*np.exp(-T(.08)*50),g*.6)
AT(0,whoosh(),.4);fanf(.05,.3);pub_(.1,1.4,.35);x=W('hook','gladiador');AT(x,boom(),1);AT(x,thud(45,8),.8);choque(x+.05,.3);x=W('hook','roma');AT(x,ding(),.32);x=W('hook','día');AT(x,boom(),.8);AT(x,scratch(),.25)
AT(S['come']+.05,harp(),.26);furt(S['come']+.4,6);x=W('come','desayuno');AT(x,pop(),.45);x=W('come','carne');AT(x,buzz(.4),.32);AT(x,thud(60,10),.8);AT(x+.1,thud(60,10),.7);x=W('come','cebada');AT(x,splash(.4),.3);AT(x,pop(),.4);AT(W('come','frijoles'),horn((45,51),.5),.28)
AT(S['panza']+.05,pop(),.35);x=W('panza','pancita');[AT(x+i*.07,pluck(hz(50+i*4),.3),.35) for i in range(4)];x=W('panza','cortes')-.05;AT(x-.25,whoosh(),.55);u=T(.55);AT(x,np.sin(2*np.pi*np.cumsum(150+110*np.sin(2*np.pi*9*u)*np.exp(-u*4))/sr)*np.exp(-u*5),.6);AT(x,ding(),.3)
x=S['fama'];[AT(x+i*.12,noise(.06,2500,7500)*np.exp(-T(.06)*50),.4) for i in range(3)];AT(W('fama','esclavo'),horn((45,48),.6),.28);x=W('fama','estrella');AT(x-.05,harp(),.36);AT(x,ding(),.4);pub_(x,.9,.45);x=W('fama','escriben')
for k in range(7):AT(x+k*.17,noise(.1,1800,6000)*np.sin(np.pi*T(.1)/.1),.3)
AT(W('fama','paredes'),heart(),.6)
furt(S['sudor'],4)
for k in range(8):AT(W('sudor','vendían')-.2+k*.15,pluck(700+90*(k%4),.12),.24)
AT(W('sudor','sudor'),bell(880),.25);AT(W('sudor','sudor'),coin(),.35);x=W('sudor','belleza');AT(x,horn((41,47),.6),.34);AT(x,splash(.35),.32)
x=S['arena'];[AT(x+.05+i*.14,clang(),.13) for i in range(6)];AT(x,roll(max(.4,W('arena','arena')-x)),.28);x=W('arena','cincuenta');AT(x,boom(),1);pub_(x,1.8,.7);fanf(x+.05,.3);pub_(W('arena','gritando'),1,.6)
AT(S['rival'],horn((38,45),.6),.3);x=W('rival','red');AT(x-.1,whoosh(),.5);AT(x+.15,whoosh(),.4);x=W('rival','tridente');choque(x);AT(x,boom(),.8);AT(W('rival','casco'),bell(330),.3);x=W('rival','agujeritos');AT(x,pop(),.45);AT(x+.13,pop(),.45)
x=W('juez','árbitro');AT(x-.1,scratch(),.36);u=T(.45);AT(x,np.sin(2*np.pi*2350*u+3*np.sin(2*np.pi*28*u))*np.minimum(1,(.45-u)*20),.16);AT(x,ding(),.3)
for k in range(5):choque(W('juez','porque')+k*.26,.25)
x=W('juez','carísimo');AT(x,horn((53,52),.6),.28);[AT(x-.4+i*.11,coin(),.34) for i in range(9)]
x=W('pierde','atrapa');AT(x-.25,whoosh(),.6);AT(x,boom(),1);AT(x,thud(50,9),.8);pub_(x,.7,.5);AT(W('pierde','dedo'),pop(),.45);x=W('pierde','y');AT(x,roll(max(.5,W('pierde','decide')-x)),.4);[AT(x+i*.4,heart(),.5) for i in range(2)];AT(W('pierde','decide'),boom(),.9);AT(W('pierde','decide'),horn((38,44),.7),.28)
x=W('vive','salvas');AT(x,boom(),.8);pub_(x-.05,1.4,.7);fanf(x,.28,53);x=W('vive','espada');AT(x,harp(),.34);AT(W('vive','madera'),knock(),.8);AT(W('vive','madera')+.13,knock(),.6);x=W('vive','libre');AT(x,boom(),1);choque(x,.4);AT(x+.12,clang(),.2);pub_(x,1,.55);AT(x,horn((50,57,62,66),1.1),.32)
AT(S['flama']+.05,horn((38,45,50),.7),.28);x=W('flama','cuatro');[AT(x+i*.13,knock(),.8) for i in range(4)];AT(W('flama','cuatro',1),ding(),.36);x=W('flama','volvió');AT(x,whoosh(),.5);x=W('flama','pelear');AT(x,boom(),1);choque(x,.45);pub_(x,.8,.5)
AT(S['fin'],ding(),.3);AT(W('fin','piensa'),whoosh(),.5);choque(W('fin','piensa')+.15,.3);pub_(W('fin','piensa'),.9,.35)
