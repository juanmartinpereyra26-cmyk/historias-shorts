BPM=116;ORG=.32;DRUM=1;A=[[50,57,62],[48,55,60],[46,53,58],[45,52,57]]
e_=lambda l:S[l]+D[l]
quiet=[(W('hook','en')-.1,W('hook','edad')),(W('ano','y')-.15,W('ano','nadie')),(W('prueba','y')-.15,W('prueba','todos')),(W('gremio','aquí')-.12,W('gremio','nadie')),(S['bolsa'],W('bolsa','la')),(W('tercera','te')-.12,W('tercera','rompen'))]
#FX
def crunch(t,g=.6):
    for k in range(5):AT(t+k*.045,noise(.05,1800,7000)*np.exp(-T(.05)*60),g*(1-.13*k))
def flauta(t,b=(74,77,81,79),g=.24,s=.13):
    for k,n in enumerate(b):AT(t+k*s,pluck(hz(n),.4),g)
def furt(t0,n=5,s=.22,g=.38,b=(45,46,48,46,44,45)):
    for k in range(n):AT(t0+k*s,pizz(hz(b[k%6])),g)
def monedas(t,n=7,g=.3):
    for k in range(n):AT(t+k*.09,coin(),g)
def pasos(t0,t1,s=.36,g=.7):
    k=0
    while t0+k*s<t1:AT(t0+k*s,thud(52,12),g);k+=1
def arrastre(t0,t1,g=.3):
    d=max(.4,t1-t0);AT(t0,noise(d,120,900),g*.6);k=0
    while t0+k*.17<t1:AT(t0+k*.17,knock(),g*(1 if k%2 else .6));k+=1
AT(0,whoosh(),.5);AT(.02,boom(),.8);flauta(.08,(74,77,81,86));x=W('hook','papas');AT(x-.03,boom(),.9);AT(x,ding(),.4);crunch(x+.06,.5);x=W('hook','edad');AT(x,boom(),1);AT(x,horn((38,45,50),.9),.34)
AT(S['ano']+.05,bell(440),.32);AT(S['ano']+.6,bell(330),.28);x=W('ano','puesto');AT(x,ding(),.4);flauta(x+.1);x=W('ano','nadie');[AT(x+k*.13,pop(),.4) for k in range(3)]
x=W('papa','no');AT(x,boom(),.9);AT(x,buzz(.45),.22);AT(W('papa','faltan'),splash(.9),.4);[AT(W('papa','faltan')+.1+k*.09,knock(),.22+.015*k) for k in range(11)];AT(W('papa','américa'),horn((50,57,62),.6),.24)
furt(S['prueba']+.05,4);crunch(W('prueba','una'),1);x=W('prueba','locos');AT(x-.4,roll(.4),.3);AT(x,boom(),1);AT(x,crowd(1.2),.6);crunch(x+.2,.5)
x=W('dulces','caramelos');AT(x,harp(),.34);[AT(x+k*.08,pop(),.3) for k in range(5)];x=W('dulces','rico');AT(x,boom(),.9);monedas(x-.2,9);AT(W('dulces','el'),harp(),.3);AT(W('dulces','azúcar'),ding(),.35);x=W('dulces','remedio');AT(x,ding(),.4);AT(x,pop(),.4)
pasos(S['gremio'],W('gremio','gremio')+.2);x=W('gremio','gremio');AT(x,boom(),1);AT(x,horn((41,44,48),1),.36);AT(W('gremio','permiso'),scratch(),.32);x=W('gremio','nadie');AT(x-.03,boom(),1);AT(x,crowd(.7),.3)
AT(S['ley']+.05,noise(.35,1500,6000)*np.exp(-T(.35)*8),.3);x=W('ley','peor');AT(x,bell(220),.4);AT(x,thud(60,12),.8);AT(W('ley','peso'),clang(),.3);arrastre(W('ley','lo'),W('ley','con',1),.42);AT(W('ley','arrastran'),crowd(1),.5);AT(W('ley','arrastran'),boom(),.8);AT(W('ley','cuello'),thud(70,12),.8);AT(W('ley','cuello'),horn((44,47,50),.8),.26)
AT(S['bolsa']+.05,heart(),.7);AT(S['bolsa']+.8,heart(),.7);AT(W('bolsa','la'),boom(),1);x=W('bolsa','aire');AT(x,pop(),.7);AT(x,noise(.9,700,4000)*np.exp(-T(.9)*3.5),.3);AT(x,horn((45,48,51),.9),.34)
arrastre(S['castigo'],W('castigo','segunda'),.45);AT(W('castigo','arrastran'),crowd(.9),.5);x=W('castigo','segunda');AT(x,boom(),.9);AT(x,knock(),.7);[AT(x+.35+k*.27,splash(.3),.34) for k in range(5)];AT(W('castigo','picota'),crowd(.9),.5)
AT(S['tercera'],roll(max(.4,W('tercera','rompen')-S['tercera'])),.34);x=W('tercera','rompen');AT(x-.02,boom(),1.1);[AT(x+k*.06,knock(),.7-.09*k) for k in range(6)];AT(x,scratch(),.3);x=W('tercera','nunca');AT(x,bell(196),.42);AT(x,horn((38,41,45),1.1),.3)
AT(S['fin'],noise(max(.6,W('fin','pregúntate')-S['fin']),200,2400),.12);AT(S['fin']+.05,harp(),.3);AT(W('fin','tiempo'),harp(),.3);x=W('fin','pregúntate');AT(x,ding(),.4);AT(x,roll(max(.3,e_('fin')-x)),.3)
