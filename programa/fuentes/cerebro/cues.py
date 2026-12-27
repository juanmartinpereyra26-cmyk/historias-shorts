BPM=112;ORG=.38;DRUM=.95;A=[[45,52,57],[41,48,53],[38,45,50],[40,47,52]]
e_=lambda l:S[l]+D[l]
quiet=[(W('harvey','y')-.3,W('harvey','llevas')),(W('corta','y')-.12,W('corta','frascos')),(W('caja','en')-.12,W('caja','sidra')),(W('auto','con')-.15,W('auto','baúl')),(W('nieta','olvidas')-.25,W('nieta','cerebro')),(W('secreto','nadie')-.2,W('secreto','seguro')),(W('ojos','quedó')-.1,W('ojos','ojos'))]
#FX
def furt(t0,n=5,s=.22,g=.38,b=(45,46,48,46,44,45)):
    for k in range(n):AT(t0+k*s,pizz(hz(b[k%6])),g)
def pasos(t0,t1,g=.42,s=.17):
    k=0
    while t0+k*s<t1:AT(t0+k*s,thud(130 if k%2 else 105,28),g);k+=1
def burb(t0,n=4,g=.26):
    for k in range(n):AT(t0+k*.13,pop(),g)
def vidrio(t,g=.4):AT(t,ding(),g);AT(t+.05,pluck(hz(93),.4),g*.6)
pasos(.02,W('hook','cerebro')-.05);furt(.05,5,.24,.34);x=W('hook','robaras');AT(x,horn((45,48,51),.7),.3);AT(x,boom(),.6)
x=W('hook','cerebro');AT(x-.03,boom(),1);AT(x,splash(.6),.35);burb(x+.05);x=W('hook','einstein');AT(x,pop(),.6);AT(x,boom(),.8);AT(x+.02,harp(),.25)
AT(S['muere']+.05,bell(262),.34);AT(W('muere','albert'),harp(),.24);furt(W('muere','y'),4,.27,.3,(57,60,64,60));x=W('muere','cremen');AT(W('muere','que'),noise(1.3,150,1800)*np.sin(np.pi*T(1.3)/1.3),.34);AT(x,boom(),.9)
AT(S['harvey']+.05,horn((45,51),.8),.26);x=W('harvey','harvey');AT(x,boom(),.6);AT(W('harvey','autopsia'),clang(),.22);x=W('harvey','abres');AT(x,pop(),.7);AT(x,boom(),.7);AT(x+.05,harp(),.3);x=W('harvey','llevas');pasos(W('harvey','y'),e_('harvey')+.15,.5);AT(x,pizz(hz(69)),.4)
x=W('permiso','permiso');AT(x,thud(70,14),1.1);AT(x,boom(),.7);AT(x,buzz(.35),.2);furt(W('permiso','sin',1),5,.2,.34,(52,55,54,52,51));AT(W('permiso','familia'),crowd(.7),.28)
AT(S['corta']+.05,scratch(),.25);x=W('corta','doscientos');z=W('corta','y');n=max(4,int((z-x)/.09));[AT(x+k*.09,knock(),.2+.12*(k%2)) for k in range(n)];x=W('corta','frascos');[vidrio(W('corta','y')+k*.14,.24) for k in range(5)];AT(x,splash(.5),.3)
furt(S['echan']+.05,6,.26,.34,(57,60,62,64,62,60));x=W('echan','secreto');AT(x,harp(),.3);x=W('echan','pierdes');AT(x-.02,boom(),1);AT(x,horn((50,49),.8),.28);AT(x+.35,thud(45,7),.9);x=W('echan','quedas');AT(x,heart(),.7);AT(x,ding(),.4);AT(W('echan','cerebro'),boom(),.6)
AT(S['caja']+.05,bell(520),.24);[AT(W('caja','periodista')+k*.12,knock(),.2) for k in range(5)];furt(W('caja','dónde'),5,.24,.4);x=W('caja','caja');AT(x,noise(.4,300,3000)*np.exp(-T(.4)*8),.5);AT(x,pop(),.6);x=W('caja','sidra');AT(x-.03,boom(),1);AT(x,harp(),.32);AT(x,horn((57,61,64),.8),.28)
x=S['auto'];z=W('auto','con');n=max(.6,z-x);t=T(n);AT(x,(np.sin(2*np.pi*62*t+3*np.sin(2*np.pi*11*t))+.6*np.sin(2*np.pi*93*t))*np.minimum(1,t*6)*np.minimum(1,(n-t)*8),.2);n=.35;t=T(n);AT(W('auto','cruzas'),(np.sin(2*np.pi*415*t)+np.sin(2*np.pi*523*t))*np.minimum(1,t*40)*np.minimum(1,(n-t)*20),.13);AT(W('auto','en'),(np.sin(2*np.pi*415*t)+np.sin(2*np.pi*523*t))*np.minimum(1,t*40)*np.minimum(1,(n-t)*20),.1)
x=W('auto','baúl');AT(x-.03,boom(),1);AT(x,thud(90,12),.8);AT(x+.06,ding(),.4);AT(x+.1,horn((57,61,64,69),.7),.26)
AT(S['nieta']+.05,knock(),.6);AT(S['nieta']+.2,knock(),.6);AT(W('nieta','nieta'),harp(),.26);pasos(W('nieta','y'),W('nieta','olvidas')-.3,.38,.24);x=W('nieta','olvidas');AT(x-.05,scratch(),.4);x=W('nieta','cerebro');AT(x,boom(),1);AT(x,horn((64,65,68),.9),.36)
AT(S['secreto']+.05,roll(.5),.2);x=W('secreto','genio');AT(x,harp(),.3);x=W('secreto','cuarenta');z=W('secreto','y',2);[AT(x+k*.2,knock(),.26) for k in range(int((z-x)/.2))];x=W('secreto','nadie');AT(x,horn((50,49,48),.9),.28);AT(x,pop(),.5);AT(W('secreto','seguro'),boom(),.7)
AT(S['ojos']+.1,bell(196),.36);furt(W('ojos','único'),5,.22,.34);AT(W('ojos','otro'),horn((45,51),.8),.24);x=W('ojos','ojos');AT(x-.03,boom(),1);AT(x,splash(.6),.35);burb(x+.05,5);AT(x+.1,pop(),.6)
furt(S['fin']+.05,5,.24,.4);x=W('fin','cabeza');AT(x,clang(),.4);AT(x,boom(),.8);x=W('fin','porque');AT(x,roll(max(.4,e_('fin')-x)),.32)
