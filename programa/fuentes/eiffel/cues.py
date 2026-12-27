BPM=108;ORG=.35;DRUM=.9;A=[[45,52,57],[41,48,53],[43,50,55],[40,47,52]]
e_=lambda l:S[l]+D[l]
quiet=[(W('hook','y')-.2,W('hook','tuya')),(W('secreto','pero')-.1,W('secreto','secreto')),(W('coima','y')-.1,W('coima','soborno')),(W('verguenza','nunca')-.2,W('verguenza','al')),(W('fin','desconfía')-.1,W('fin','porque'))]
#FX
def vals(t0,d,g=.26,b=(57,64,69,56,64,68)):
    for k in range(int(d/.27)):AT(t0+k*.27,pluck(hz(b[k%6]-(12 if k%3==0 else 0)),.6),g*(1.3 if k%3==0 else .8))
def caja(t,g=.4):AT(t,ding(),g*.7);AT(t+.05,coin(),g);AT(t+.15,coin(),g*.8)
def sello(t,g=.9):AT(t,thud(70,14),g);AT(t,knock(),g*.6)
def furt(t0,n=5,s=.24,g=.38,b=(45,46,48,46,44,45)):
    for k in range(n):AT(t0+k*s,pizz(hz(b[k%6])),g)
vals(0,W('hook','y')-.2,.26);x=W('hook','torre');AT(x,boom(),.9);sello(x);AT(x+.05,clang(),.25);x=W('hook','tuya');AT(x-.05,boom(),1);AT(x,horn((45,48,51),.9),.32)
AT(S['ano']+.05,bell(520),.26);AT(S['ano']+.5,bell(390),.24);vals(S['ano']+.2,W('ano','la')-S['ano']-.2,.2)
x=W('ano','oxidada');n=.9;t=T(n);AT(x-.15,np.sin(2*np.pi*(95*t+60*t*t+3*np.sin(t*70)/8))*np.sin(np.pi*t/n),.16);[AT(x+k*.13,clang(),.1) for k in range(4)]
x=W('ano','y');z=W('ano','fortuna');[AT(x+k*(z-x)/7,coin(),.24) for k in range(7)];caja(z,.5)
AT(S['idea']+.08,noise(.35,1500,6000)*np.exp(-T(.35)*8),.24);AT(W('idea','lustig'),boom(),.6);furt(W('idea','lo'),6);x=W('idea','ocurre');AT(x,ding(),.55);AT(x+.03,harp(),.28);AT(x,boom(),.5)
sello(W('papeles','papeles'),1.1);AT(W('papeles','papeles'),boom(),.6);AT(W('papeles','funcionario'),horn((57,61,64),.7),.26);x=W('papeles','y');[AT(x+.1+k*.25,thud(110,20),.5) for k in range(3)];caja(W('papeles','ricos'),.45)
furt(S['secreto']+.05,5);x=W('secreto','abajo');AT(x,scratch(),.4);AT(x,boom(),.8);AT(x+.14,scratch(),.4)
x=W('secreto','son')+.2;AT(x,thud(36,5),1.3);AT(x,clang(),.5);AT(x,boom(),1);AT(W('secreto','siete'),horn((33,40),.8),.26);x=W('secreto','secreto');AT(x,noise(.55,3000,9000)*np.sin(np.pi*T(.55)/.55),.13);AT(x,heart(),.6)
n=.5;t=T(n);AT(S['poisson']+.02,np.sin(2*np.pi*(900*t-700*t*t))*np.exp(-t*3),.14);AT(W('poisson','anzuelo'),splash(.7),.4);AT(W('poisson','anzuelo'),pop(),.5);AT(W('poisson','el',1),pizz(hz(57)),.4);AT(W('poisson','el',1)+.25,pizz(hz(60)),.4)
x=W('poisson','pescado');AT(x,splash(1),.55);AT(x,boom(),.7);AT(x+.02,harp(),.22);[AT(x+.1+k*.14,pop(),.26) for k in range(4)]
furt(S['coima']+.1,4,.3,.4,(48,47,46,45));x=W('coima','soborno');AT(x-.05,boom(),1);AT(x,horn((44,48,51),.9),.32);caja(x+.2,.5)
furt(S['cree']+.1,7,.27,.32,(52,55,54,52,51,52));x=W('cree','gobierno');AT(x,ding(),.5);AT(x,harp(),.3);AT(x,horn((57,61,64,69),.9),.28)
x=S['escapa'];z=W('escapa','y');[AT(x+.1+k*(z-x)/8,coin(),.28) for k in range(8)]
x=z;d=W('escapa','con')-x;[AT(x+k*.17,noise(.12,300,2600)*np.exp(-T(.12)*22),.42*(1.2 if k%4==0 else .8)) for k in range(int(d/.17))];n=.8;t=T(n);AT(x+.1,(np.sin(2*np.pi*740*t)+np.sin(2*np.pi*932*t)+np.sin(2*np.pi*1108*t))/3*np.minimum(1,t*14)*np.minimum(1,(n-t)*8),.2)
x=W('escapa','dinero');caja(x,.7);AT(x,boom(),.6);[AT(W('escapa','con')+k*.16,coin(),.2) for k in range(9)]
n=.9;t=T(n);AT(S['verguenza']+.15,noise(n,80,420)*np.sin(np.pi*t/n)**2,.8);AT(W('verguenza','nunca'),pop(),.4);x=W('verguenza','vergüenza');AT(x,buzz(.4),.14);AT(W('verguenza','al'),horn((50,49),.9),.2);AT(x,boom(),.5)
furt(S['otra']+.05,6,.24,.4);x=W('otra','vuelves');vals(x,W('otra','y',1)-x,.26);x=W('otra','vendes');sello(x);AT(x,boom(),.8);x=W('otra','otra');sello(x,1.1);AT(x,boom(),1);AT(x,horn((45,49,52,57),1),.34);caja(x+.15,.6);AT(x,crowd(1),.3)
vals(S['fin']+.05,W('fin','desconfía')-S['fin']-.2,.24);x=W('fin','desconfía');AT(x,scratch(),.5);AT(x,boom(),.8);x=W('fin','porque');AT(x,roll(max(.4,e_('fin')-x)),.3)
