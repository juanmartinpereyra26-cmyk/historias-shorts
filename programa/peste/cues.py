BPM=96;ORG=.36;DRUM=1.05;A=[[33,40,45],[32,38,41],[29,36,41],[28,35,40]]
e_=lambda l:S[l]+D[l]
quiet=[(S['llegas'],W('llegas','ratas')),(S['pulga'],S['fiebre']),(W('medico','no'),W('medico','ese')),(S['espera'],W('espera','quien'))]
#FX
def fanf(t,g=.3,b=50):
    for i,(k,d) in enumerate([(0,.16),(0,.16),(7,.2),(12,.7)]):AT(t+[0,.17,.34,.52][i],horn((b+k,b+k+7),d+.1),g)
def furt(t0,n=5,s=.22,g=.38,b=(45,48,52,53,52,48)):
    for k in range(n):AT(t0+k*s,pizz(hz(b[k%6])),g)
def marcha(t,n=5,s=.27,g=.5):
    for k in range(n):AT(t+k*s,thud(70,14),g);AT(t+k*s,noise(.05,900,5000)*np.exp(-T(.05)*60),g*.5)
def clic(t,g=.5):AT(t,noise(.03,2500,9000)*np.exp(-T(.03)*90),g);AT(t+.07,noise(.04,1800,8000)*np.exp(-T(.04)*70),g*.8)
def viento(t,d=1.2,g=.25):AT(t,noise(d,200,900)*np.sin(np.pi*T(d)/d)**2,g)
def paso(t,n,dt=.42,g=.4):[AT(t+i*dt,knock(),g) for i in range(n)]
def lluvia(t,d,g=.2,v=16):
    import random;r=random.Random(int(t*100));x=0
    while x<d:AT(t+x,noise(.04,500+r.random()*900,3200)*np.exp(-T(.04)*110),g*(.4+.6*r.random()));x+=r.expovariate(1)/v
def ruge(t,d,g=.5):AT(t,noise(d,28,150)*np.sin(np.pi*T(d)/d)**.6,g)
fin_=e_('fin')
AT(0,noise(fin_+.6,120,700),.025)
AT(.02,whoosh(),.4);AT(.15,boom(),.7);AT(.5,heart(),.6);AT(1.3,heart(),.6);x=W('hook','peste');AT(x,boom(),1.2);AT(x,horn((21,28,33),1.4),.42);AT(x+.5,bell(330),.35)
AT(S['llegas'],harp(),.32);AT(W('llegas','gente'),pop(),.3);paso(W('llegas','barro'),5,.28,.35);x=W('llegas','ratas');AT(x,boom(),.8);AT(x,whoosh(),.4);[AT(x+i*.12,scratch(),.2) for i in range(6)];AT(W('llegas','nadie'),buzz(),.24);[AT(W('llegas','nadie')+.3+i*.2,scratch(),.12) for i in range(5)]
AT(S['pulga'],ding(),.3);AT(W('pulga','salta')-.05,whoosh(),.5);AT(W('pulga','salta'),pop(),.4);x=W('pulga','pica');AT(x,thud(90,14),.8);AT(x+.03,clang(),.2);AT(W('pulga','ni'),pop(),.3);AT(W('pulga','notas'),ding(),.25)
[AT(S['fiebre']+i*.35,knock(),.3) for i in range(3)];x=W('fiebre','fiebre');AT(x,boom(),.8);[AT(x+i*.6,heart(),.65) for i in range(4)];x=W('fiebre','bulto');AT(x,horn((21,28,33),1.2),.4);AT(x,boom(),1.2)
paso(S['medico'],7,.18,.4);viento(S['medico'],1.6,.25);x=W('medico','el');AT(x,horn((26,33,38),.8),.28);AT(W('medico','pico'),bell(330),.35);x=W('medico','no');AT(x,buzz(),.36);AT(x,thud(55,8),.9);x=W('medico','casi');[AT(x+i*.11,knock(),.2) for i in range(10)];AT(x+1.2,ding(),.3)
AT(S['planetas'],pop(),.3);x=W('planetas','los');AT(x,harp(),.4);AT(x,whoosh(),.4);[AT(x+.25+i*.2,bell(f),.3) for i,f in enumerate((440,550,660))];x=W('planetas','alinearon');AT(x,thud(55,8),.8);AT(W('planetas','mal'),buzz(),.26)
AT(S['cura'],ding(),.3);x=W('cura','sacarte');AT(x,clang(),.3);AT(x+.05,horn((26,33,38),.8),.24);[AT(x+.35+i*.25,pop(),.28) for i in range(4)];AT(W('cura','hierbas')-.3,harp(),.3);AT(W('cura','hierbas'),pop(),.3)
AT(W('tiempo','funciona'),buzz(),.34);AT(S['tiempo'],thud(55,8),.8);x=W('tiempo','muchos');AT(x,bell(220),.6);AT(x+.9,bell(220),.5);AT(W('tiempo','menos'),bell(220),.42);viento(x,3,.25);AT(W('tiempo','semana'),heart(),.6)
x=S['tercio'];ruge(x,2.4,.5);AT(W('tercio','europa'),boom(),1);AT(W('tercio','europa'),horn((21,28,33),1.4),.4);x=W('tercio','uno');AT(x+.55,whoosh(),.4);AT(x+1,thud(45,6),1);AT(x+1,bell(330),.35)
AT(S['espera'],harp(),.36);AT(S['espera'],noise(3,200,900)*np.sin(np.pi*T(3)/3)**2,.12);AT(W('espera','nuevo'),ding(),.32);x=W('espera','quien');paso(x,3,.25,.35);AT(W('espera','afuera'),clang(),.26);AT(W('espera','afuera'),thud(58,8),.7);x=W('espera','espera');[AT(x+i*.09,knock(),.24) for i in range(10)];AT(W('espera','treinta')+.1,ding(),.3)
AT(W('palabra','cuarenta'),boom(),.7);AT(W('palabra','cuarenta'),ding(),.32);AT(W('palabra','y'),harp(),.3);x=W('palabra','cuarentena');AT(x-.4,whoosh(),.45);AT(x,boom(),1.1);AT(x,horn((21,28,33),1.2),.36);AT(x+.3,bell(660),.36)
AT(S['causa'],heart(),.6);x=W('causa','bacteria');AT(x-.3,whoosh(),.5);AT(x,boom(),1);AT(x,horn((21,28,33),1.2),.32);x=W('causa','encontraron');AT(x,harp(),.34);[AT(x+.3+i*.1,knock(),.18) for i in range(10)]
AT(S['fin'],thud(58,8),.7);x=W('fin','pulga');AT(W('fin','habrías')+.1,whoosh(),.4);AT(x,pop(),.4);AT(x+.1,boom(),1);AT(x+.1,horn((21,28,33),1.2),.3)
