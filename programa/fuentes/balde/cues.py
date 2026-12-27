BPM=122;ORG=.4;DRUM=1.05;A=[[45,52,57],[43,50,55],[41,48,53],[40,47,52]]
e_=lambda l:S[l]+D[l]
quiet=[(W('hook','por')-.12,W('hook','balde')),(W('roban','y')-.15,W('roban','balde')),(W('devuelvan','que')-.35,W('devuelvan','no')),(W('batalla','y')-.15,W('batalla','salen')),(W('muertos','y')-.1,W('muertos','quedaron')),(W('verdad','como')-.15,W('verdad','trofeo')),(W('fin','nunca')-.1,W('fin','devolvieron'))]
#FX
def tambor(t0,t1,g=.55,s=.246):
    n=max(1,int((t1-t0)/s))
    for k in range(n):AT(t0+k*s,thud(62 if k%4==0 else 84,16),g*(1.25 if k%4==0 else .65))
def espadas(t0,n,s=.3,g=.32):
    for k in range(n):AT(t0+k*s,clang(),g*(1 if k%2 else .75))
def balde(t,g=.8):AT(t,knock(),g);AT(t,thud(150,22),g*.6);AT(t+.07,knock(),g*.4)
def furt(t0,n=5,s=.22,g=.38,b=(45,46,48,46,44,45)):
    for k in range(n):AT(t0+k*s,pizz(hz(b[k%6])),g)
def fanf(t,g=.3,b=(57,61,64)):AT(t,horn(b,.35),g);AT(t+.2,horn(tuple(x+5 for x in b),.8),g)
def marcha(t0,t1,g=.4):
    k=0
    while t0+k*.21<t1:AT(t0+k*.21,noise(.09,200,1500)*np.exp(-T(.09)*26),g*(1 if k%2 else .75));k+=1
AT(0,horn((45,52,57),.8),.34);tambor(0,W('hook','por')-.1,.6);AT(.05,crowd(1.1),.4);espadas(.3,4,.27);AT(W('hook','guerra'),boom(),.9)
x=W('hook','balde');AT(x-.03,boom(),1);balde(x);AT(x+.08,ding(),.4)
AT(S['ano']+.05,bell(520),.28);AT(S['ano']+.55,bell(390),.24);AT(W('ano','módena'),thud(70,14),.8);AT(W('ano','bolonia'),thud(70,14),.8);x=W('ano','muerte');AT(x,boom(),.9);AT(x,buzz(.4),.18);AT(W('ano','se'),roll(max(.3,x-W('ano','se'))),.25)
AT(S['roban']+.05,harp(),.3);furt(W('roban','se'),7);x=W('roban','robaron');AT(x,scratch(),.35);AT(W('roban','balde'),boom(),.9);balde(W('roban','balde'),1);AT(W('roban','balde')+.12,horn((57,61,64),.6),.24)
balde(S['pozo']+.1,.9);AT(W('pozo','madera'),knock(),.6);x=W('pozo','pozo');AT(x,splash(.9),.5);AT(x,bell(300),.2);AT(W('pozo','pueblo'),crowd(.8),.35)
AT(S['devuelvan']+.05,buzz(.35),.16);x=W('devuelvan','devuélvanlo');AT(x,boom(),.9);AT(x,crowd(1),.5);AT(x,horn((45,48,51),.8),.3)
furt(W('devuelvan','y'),4,.24,.34,(52,55,54,52));x=W('devuelvan','no');AT(x-.04,boom(),1);AT(x,pop(),.5);AT(x+.05,crowd(.7),.35)
tambor(S['ejercito'],W('ejercito','treinta'),.6);marcha(S['ejercito']+.1,W('ejercito','treinta'));fanf(W('ejercito','ejército'),.3,(45,52,57))
x=W('ejercito','treinta');AT(x,boom(),1);[AT(x+k*.13,pop(),.24) for k in range(8)];x=W('ejercito','hombres');AT(x,crowd(1),.55);AT(x,horn((45,52,57,60),.8),.32)
furt(S['siete']+.05,4,.25,.4);x=W('siete','siete');AT(x,ding(),.45);AT(W('siete','cinco'),boom(),1);AT(W('siete','cinco'),horn((44,48,51),.9),.32);AT(W('siete','uno'),pop(),.5)
AT(S['batalla']+.05,horn((45,52),1.1),.3);AT(S['batalla']+.05,heart(),.6);x=W('batalla','ataca');AT(x-.4,roll(.4),.3);AT(x,boom(),1);AT(x,crowd(1.2),.6);espadas(x+.05,5,.2)
x=W('batalla','salen');AT(x,scratch(),.3);marcha(x,e_('batalla')+.2,.6);[AT(x+k*.11,pizz(hz(72-k*2)),.34) for k in range(9)]
marcha(S['puertas'],W('puertas','hasta'),.55);tambor(S['puertas'],W('puertas','hasta'),.5);x=W('puertas','puertas');AT(x,thud(40,6),1.2);AT(x,boom(),.7)
x=W('puertas','burlaron');[AT(x+k*.2,horn((62-k*2,),.16),.32) for k in range(4)];AT(W('puertas','cara'),pop(),.5);AT(W('puertas','cara'),crowd(.9),.45)
AT(S['muertos']+.05,bell(220),.42);AT(S['muertos']+.05,boom(),.6);balde(W('muertos','balde'),.8);x=W('muertos','quedaron');AT(x,boom(),.9);fanf(x,.34);AT(x+.1,crowd(1),.5)
AT(S['verdad']+.08,noise(.35,1500,6000)*np.exp(-T(.35)*8),.24);furt(W('verdad','lo'),6);x=W('verdad','trofeo');AT(x,ding(),.55);AT(x,harp(),.34);AT(x,boom(),.7);AT(x,horn((57,61,64,69),1),.3)
a=S['fin'];z=W('fin','y');[AT(a+.05+k*(z-a)/9,knock(),.22+.02*k) for k in range(9)];x=W('fin','guarda');AT(x,bell(520),.3);AT(x,harp(),.26)
x=W('fin','devolvieron');AT(x-.03,boom(),1);AT(x,crowd(.8),.4);x=W('fin','por');AT(x,roll(max(.4,e_('fin')-x)),.32)
