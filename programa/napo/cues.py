BPM=108;ORG=.3;DRUM=1.05;A=[[45,52,57],[44,52,56],[41,48,53],[40,47,52]]
e_=lambda l:S[l]+D[l]
quiet=[(W('hook','perdido')-.05,W('hook','perdido')+.15),(W('real','volvieron')-.3,W('real','unas')),(W('moscu','moscú')+.4,W('moscu','ardió')),(W('giro','rinde')-.1,W('giro','ahora')),(W('ingla','aislada')+.45,W('ingla','nadie')),(W('guerra','tal')-.3,W('guerra','vez')),(W('latin','josé')+.4,W('latin','hermano')),(W('idioma','dices')+.2,W('idioma','bonjour')),(W('perdio','perdió')-.1,W('perdio','todavía')),(W('fin','de'),e_('fin'))]
#FX
def fanf(t,g=.3,b=50):
    for i,(k,d) in enumerate([(0,.16),(0,.16),(7,.2),(12,.7)]):AT(t+[0,.17,.34,.52][i],horn((b+k,b+k+7),d+.1),g)
def furt(t0,n=5,s=.22,g=.38,b=(45,48,52,53,52,48)):
    for k in range(n):AT(t0+k*s,pizz(hz(b[k%6])),g)
def marcha(t,n=5,s=.27,g=.5):
    for k in range(n):AT(t+k*s,thud(70,14),g);AT(t+k*s,noise(.05,900,5000)*np.exp(-T(.05)*60),g*.5)
def clic(t,g=.5):AT(t,noise(.03,2500,9000)*np.exp(-T(.03)*90),g);AT(t+.07,noise(.04,1800,8000)*np.exp(-T(.04)*70),g*.8)
def viento(t,d=1.2,g=.25):AT(t,noise(d,200,900)*np.sin(np.pi*T(d)/d)**2,g)
def fuego(t,d=1.8,g=.35):AT(t,noise(d,150,1400)*np.sin(np.pi*T(d)/d)**.6,g);[AT(t+i*d/9,knock(),.18) for i in range(8)]
AT(0,boom(),1);AT(0,horn((33,40,45),.9),.34);viento(0,1.4,.2);x=W('hook','napoleón');AT(x-.12,whoosh(),.4);fanf(x,.3,50);x=W('hook','perdido');AT(x,scratch(),.4);AT(x+.12,boom(),.9)
x=S['real'];AT(x,whoosh(),.35);marcha(x+.1,6);x=W('real','medio');AT(x,boom(),.8);marcha(x+.1,5);x=W('real','volvieron');viento(x-.3,2.2,.34);AT(W('real','decenas'),horn((33,39,45),1),.32)
AT(W('moscu','moscú'),ding(),.35);x=W('moscu','ardió');AT(x-.1,boom(),1);fuego(x,1.9);x=W('moscu','caída');AT(x,horn((33,39,44),1),.34);AT(x,boom(),.7)
AT(W('giro','imagina'),harp(),.4);x=W('giro','rinde');AT(x,scratch(),.38);AT(x+.1,pop(),.4)
x=W('giro','ahora');[AT(x+i*.2,pop(),.34) for i in range(6)];x=W('giro','obedece');AT(x,boom(),.8);fanf(x+.05,.34,50)
AT(S['ingla'],ding(),.35);furt(S['ingla']+.1,3);x=W('ingla','aislada');[AT(x+i*.09,bell(900+i*90),.12) for i in range(4)];AT(x,boom(),.8);x=W('ingla','comprarle');AT(x,knock(),.6);AT(x,buzz(.35),.35)
AT(S['alema'],whoosh(),.35);x=W('alema','nunca');AT(x,buzz(.35),.4);AT(x,boom(),.6);x=W('alema','queda');AT(x,scratch(),.3);[AT(x+.35+i*.1,pop(),.32) for i in range(5)];furt(W('alema','en'),6)
AT(S['guerra']+D['guerra']*.13,whoosh(),.4);x=W('guerra','tal');AT(x,harp(),.3);x=W('guerra','guerra');AT(x,boom(),.9);AT(x,buzz(.3),.35);x=W('guerra','segunda');AT(x,boom(),1);AT(x,horn((38,45,50),1),.34)
AT(S['latin'],ding(),.4);AT(S['latin']+.1,harp(),.3);AT(W('latin','rey'),bell(880),.25);x=W('latin','josé');AT(x,whoosh(),.35);x=W('latin','hermano');AT(x,boom(),.8);fanf(x,.36,53)
x=S['idioma'];furt(x+.2,8,.24,.34,(57,60,64,60,55,59));x=W('idioma','contestas');[AT(x+i*.07,bell(1300 if i%2 else 1050),.17) for i in range(12)];x=W('idioma','bonjour');AT(x,boom(),.7);AT(x,ding(),.4);AT(x+.05,harp(),.35)
AT(W('perdio','sí'),boom(),.8);AT(W('perdio','sí'),ding(),.35);viento(W('perdio','napoleón'),1.5,.28);AT(W('perdio','perdió'),horn((33,39,45),1),.32);x=W('perdio','reglas');AT(x,boom(),.9);AT(x,whoosh(),.35)
x=S['codigo'];AT(x,thud(55,9),.9);AT(x,harp(),.35);x=W('codigo','inspiró');[AT(x+.15+i*.28,pop(),.4) for i in range(3)];x=W('codigo','también');[AT(x+.1+i*.16,thud(75,14),.5) for i in range(5)];fanf(W('codigo','américa'),.36,50)
AT(S['fin'],ding(),.3);x=W('fin','perdió');AT(x-.1,whoosh(),.4)
