BPM=108;ORG=.34;DRUM=.95;A=[[45,52,57],[41,48,53],[48,55,60],[43,50,55]]
e_=lambda l:S[l]+D[l]
quiet=[(W('hook','una')-.1,W('hook','choque')),(W('grita','dicen')-.2,W('grita','insumergible')),(W('vigia','llave')+.2,W('vigia','tierra')),(W('radio','contestan')+.2,W('radio','cállate')),(W('choca','y',1)-.1,W('choca','despierta')),(W('cuenta','personas')+.2,W('cuenta','mitad')),(W('bote','cinco')+.2,W('bote','veintiocho')),(W('agua','aguantarías')-.2,W('agua','minutos')),(W('salva','súbete')-.2,W('salva','bote'))]
#FX
def bocina(t,g=.4,d=1.1):AT(t,horn((33,40,45),d),g);AT(t,horn((34,),d),g*.5)
def mar(a,b,g=.16):
    d=b-a;AT(a,noise(d,80,700)*(.6+.4*np.sin(2*np.pi*.6*T(d))),g)
def tic(a,b,s=.25,g=.3):
    k=0
    while a+k*s<b:AT(a+k*s,knock(),g*(1 if k%2 else .7));k+=1
def morse(t,p='-.-.--.-',g=.16):
    for c in p:
        d=.13 if c=='-' else .05;AT(t,np.sin(2*np.pi*720*T(d)),g);t+=d+.05
def crujido(t,g=.7):AT(t,noise(1.3,60,1500)*np.exp(-T(1.3)*2.2),g);[AT(t+.05+i*.09,knock(),.7-.08*i) for i in range(6)];AT(t,boom(),1)
def olas(t,g=.45):AT(t,splash(),g)
AT(0,whoosh(),.5);AT(.02,bell(440),.3);AT(.35,bell(440),.25);x=W('hook','titanic');bocina(x,.42);x=W('hook','una');tic(x,W('hook','choque'));x=W('hook','choque');AT(x,boom(),1);AT(x,clang(),.3)
AT(S['grita']+.02,whoosh(),.4);x=W('grita','iceberg');AT(x,horn((57,60,64),.6),.3);AT(x,bell(880),.35);AT(x+.2,bell(880),.3);x=W('grita','ríen');AT(x,crowd(.9),.42);x=W('grita','insumergible');AT(x,ding(),.4);AT(x,buzz(.35),.2)
mar(S['vigia'],e_('vigia'));AT(S['vigia']+.05,whoosh(),.4);x=W('vigia','binoculares');AT(x,pop(),.4);x=W('vigia','llave');AT(x,coin(),.45);x=W('vigia','tierra');AT(x,boom(),.9);AT(x,horn((41,),.7),.34);AT(x+.1,coin(),.4)
morse(S['radio']+.1);morse(S['radio']+1.1,'.--.-.-');x=W('radio','hielo');AT(x,ding(),.35);x=W('radio','cállate');AT(x,buzz(.5),.36);AT(x,boom(),.9);AT(x,scratch(),.3)
tic(S['choca'],W('choca','chocan'),.22,.4);x=W('choca','chocan');crujido(x,.9);olas(x+.3);x=W('choca','despierta');AT(x,pluck(hz(57),.6),.35);AT(x+.2,pluck(hz(52),.6),.35)
AT(S['hielo']+.05,pop(),.4);x=W('hielo','fútbol');AT(x,thud(90,12),.7);AT(x+.1,crowd(.7),.35);x=W('hielo','iceberg');AT(x,thud(90,12),.8);AT(x,ding(),.36)
x=W('cuenta','dos');AT(x,roll(max(.5,W('cuenta','personas')-x)),.32);AT(W('cuenta','personas'),ding(),.4);x=W('cuenta','mitad');AT(x,boom(),1);AT(x,buzz(.5),.3)
mar(S['bote'],e_('bote'));AT(S['bote']+.05,whoosh(),.45);x=W('bote','vacío');AT(x,horn((41,),.7),.36);olas(x);x=W('bote','sesenta');AT(x,pop(),.35);x=W('bote','veintiocho');AT(x,boom(),.9);AT(x,ding(),.36)
AT(S['banda']+.03,pop(),.35)
for k,n in enumerate((64,67,69,67,64,60,62,64)):
    if W('banda','banda')+k*.2<e_('banda')+.2:AT(W('banda','banda')+k*.2,pluck(hz(n),.5),.32)
mar(S['agua'],e_('agua'),.22);x=W('agua','grados');AT(x,harp(),.26);[AT(W('agua','aguantarías')+k*.34,heart(),.7) for k in range(4)];x=W('agua','minutos');AT(x,boom(),.9)
AT(S['salva']+.03,whoosh(),.4);x=W('salva','fácil');AT(x,ding(),.45);AT(x,pop(),.35);x=W('salva','bote');AT(x,horn((60,64,67),.8),.3);AT(x,crowd(.6),.3)
AT(S['fin']-.05,whoosh(),.4);AT(S['fin'],harp(),.3);x=W('fin','quizás');AT(x,bell(440),.35)
