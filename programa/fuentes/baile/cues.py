BPM=112;ORG=.6;DRUM=1.0;A=[[45,52,57],[48,55,60],[43,50,55],[40,47,52]]
e_=lambda l:S[l]+D[l]
quiet=[(W('hook','y'),W('hook','parar')),(W('ano','no'),W('ano','música')+.35),(W('medicos','y'),W('medicos','bailen')-.1),(W('caen','hasta'),W('caen','morir')),(W('final','pararon')-.2,W('final','por')),(W('final','todavía'),W('final','nadie'))]
#FX
def pasos(t0,d,g=.3,s=.187):
    for k in range(int(d/s)):AT(t0+k*s,thud(120+(k%2)*26,26),g);AT(t0+k*s,noise(.04,700,3000)*np.exp(-T(.04)*70),g*.35)
def tamb(t0,d,g=.3,s=.268):
    for k in range(int(d/s)):
        AT(t0+k*s,thud(95,14),g*1.4)
        if k%2:AT(t0+k*s+s/2,thud(150,24),g)
def laud(t0,d,g=.3,s=.134,N=(57,60,64,67,69,67,64,60,55,59,62,67,64,62,60,59)):
    for k in range(int(d/s)):AT(t0+k*s,pluck(hz(N[k%16]),.5),g*(1.2 if k%4==0 else .8))
AT(0,boom(),.6);pasos(.04,W('hook','y')-.05,.42);x=W('hook','parar');AT(x,boom(),1);AT(x,horn((38,44,50),1),.34);pasos(x+.15,max(.3,e_('hook')-x-.1),.36)
AT(S['ano']+.05,bell(320),.34);AT(S['ano']+.95,bell(320),.28);pasos(S['ano']+.1,W('ano','no')-S['ano'],.16)
x=W('ano','música');AT(x,scratch(),.42);AT(x+.05,pluck(hz(41),.9),.4);pasos(W('ano','y'),e_('ano')-W('ano','y'),.28)
for k in range(5):AT(S['dias']+.05+k*(W('dias','con')-S['dias'])/6.2,ding(),.16);AT(S['dias']+.05+k*(W('dias','con')-S['dias'])/6.2,knock()[:int(.08*sr)],.3)
pasos(W('dias','con'),W('dias','y')-W('dias','con')-.1,.5,.35);AT(W('dias','lastimados'),horn((44,45),.6),.2);x=W('dias','seguía');AT(x,boom(),.8);pasos(x,.7,.35)
x=W('contagio','contagioso');AT(x,boom(),1);AT(x,harp(),.16);AT(x+.03,buzz(.4),.1)
a=W('contagio','en');z=e_('contagio');pasos(a,z-a,.3);[AT(a+k*(z-a)*.72/12,pop(),.2) for k in range(12)];AT(W('contagio','treinta'),boom(),.6)
a=S['cientos'];z=W('cientos','cuatrocientos');AT(a+.05,roll(max(.4,z-a-.1)),.3);[AT(a+k*(z-a)/16,pop(),.16) for k in range(16)];AT(z,boom(),1);AT(z,crowd(1),.3);pasos(z,.8,.36,.12)
AT(S['medicos']+.05,pizz(hz(45)),.4);AT(S['medicos']+.4,pizz(hz(48)),.4);AT(S['medicos']+.75,pizz(hz(44)),.4)
x=W('medicos','sangre');AT(x,noise(.9,2500,8000)*np.exp(-T(.9)*3),.16);AT(x,boom(),.5);AT(W('medicos','cura'),knock(),.5);x=W('medicos','bailen')-.25;AT(x,boom(),.9);AT(x,horn((57,60,64),.8),.3);tamb(x+.1,e_('medicos')-x-.1,.3)
for k in range(5):AT(S['musicos']+.1+k*.19,knock(),.5)
AT(W('musicos','escenario'),horn((50,54,57),.6),.24);x=W('musicos','y');tamb(x,e_('musicos')-x+.2,.36);laud(x,e_('musicos')-x+.2,.3);AT(W('musicos','músicos'),ding(),.25)
x=W('peor','desastre');AT(x,boom(),.9);AT(x,horn((38,41,44),1),.36);x=W('peor','con');tamb(x,e_('peor')-x,.32,.2);laud(x,e_('peor')-x,.24,.1);AT(W('peor','gente'),crowd(1),.3)
AT(S['caen']+.05,thud(90,20),.3);pasos(S['caen']+.05,.7,.3);x=W('caen','desplomaban')+.2;AT(x,thud(48,7),1.1);AT(x,boom(),.6);AT(x+.03,noise(.3,200,1400)*np.exp(-T(.3)*12),.3)
pasos(W('caen','dicen'),W('caen','hasta')-W('caen','dicen'),.2,.26);x=W('caen','morir');AT(x,boom(),1);AT(x,bell(180),.45)
x=W('santo','prohibieron');AT(x-.05,scratch(),.5);AT(x,clang(),.4);AT(x+.1,boom(),.7);x=W('santo','y')
for k in range(int((e_('santo')-x)/.2)):AT(x+k*.2,knock()[:int(.05*sr)],.26 if k%2 else .4)
AT(W('santo','santo'),bell(440),.36);AT(W('santo','santo')+.4,bell(440),.26)
x=W('final','pararon');t=max(.4,x-S['final']-.3)
for k in range(5):AT(S['final']+.05+t*(k/5)**1.6,thud(120+(k%2)*26,26),.32-.04*k)
AT(x,harp(),.2);AT(W('final','por'),pizz(hz(52)),.4);AT(W('final','por')+.3,pizz(hz(56)),.4);AT(W('final','pasó'),pop(),.4)
x=W('final','nadie');AT(x,boom(),1);AT(x,horn((38,44,49),1.1),.34);pasos(x+.2,.8,.24,.14)
AT(S['fin']+.05,harp(),.18);AT(W('fin','porque'),roll(max(.4,e_('fin')-W('fin','porque'))),.32)
