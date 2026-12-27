BPM=118;ORG=.5;DRUM=1.0;A=[[43,50,55],[46,53,58],[41,48,53],[38,45,50]]
e_=lambda l:S[l]+D[l]
quiet=[(W('pintura','lo'),W('pintura','lo',1)),(W('explota','al'),W('explota','revienta')),(W('pegados','cuanto')-.15,W('pegados','cuanto')+.2),(W('olor','todavía')-.1,W('olor','olor')),(W('fin','corre')-.35,W('fin','corre'))]
#FX
def ruge(t0,d,g=.4):
    n=max(.3,d);t=T(n);AT(t0,noise(n,40,420)*np.minimum(1,t*5)*np.minimum(1,(n-t)*5)*(1+.3*np.sin(t*22)),g*1.5);AT(t0,noise(n,900,3200)*np.minimum(1,t*4)*np.minimum(1,(n-t)*5),g*.16)
def corre(t0,d,g=.28):
    for k in range(int(d/.17)):AT(t0+k*.17,thud(130+(k%2)*24,26),g)
def gota(t,g=.35):
    n=.16;x=T(n);AT(t,np.sin(2*np.pi*(420*x+2600*x*x))*np.exp(-x*26),g)
def glup(t,g=.6):
    n=.4;x=T(n);AT(t,np.sin(2*np.pi*(240*x-190*x*x+6*np.sin(x*50)/50))*np.exp(-x*7),g);gota(t+.24,g*.6)
AT(0,boom(),.7);ruge(0,e_('hook'),.45);corre(.05,W('hook','destruyera')-.1,.34);x=W('hook','destruyera');AT(x,boom(),1);AT(x,horn((36,43,46),1),.34);AT(x,crowd(1),.3)
AT(S['ano']+.05,bell(300),.34);AT(W('ano','gigante'),boom(),.7);AT(W('ano','gigante'),horn((38,45),.8),.24);x=W('ano','lleno')
[gota(x+.05+k*.13,.24) for k in range(7)]
for k in range(7):gota(S['pierde']+.1+k*.24,.4)
AT(W('pierde','pierde'),buzz(.3),.12);AT(W('pierde','los'),harp(),.2);gota(W('pierde','baldes'),.5);AT(W('pierde','baldes')+.1,clang(),.1)
for k,n in enumerate((45,48,44)):AT(S['pintura']+.1+k*.3,pizz(hz(n)),.4)
AT(W('pintura','no'),boom(),.6);AT(W('pintura','no'),buzz(.35),.14)
x=W('pintura','lo',1)
for k in range(5):AT(x+k*.33,noise(.26,1200,4200)*np.sin(np.pi*T(.26)/.26),.2)
AT(W('pintura','para'),ding(),.4);AT(W('pintura','para')+.15,harp(),.2)
AT(S['explota']+.05,bell(420),.3);a=W('explota','al');z=W('explota','revienta')
AT(a,bell(210),.35);AT(a,noise(z-a,30,160)*np.linspace(.2,1,len(T(z-a))),.8);AT(a+.2,roll(max(.4,z-a-.2)),.26)
for k in range(9):AT(a+(z-a)*(1-(1-k/9)**1.7),knock()[:int(.05*sr)],.25+.03*k);
AT(z-.06,boom(),1.3);AT(z-.06,thud(38,5),1.2);AT(z-.05,noise(.9,150,5000)*np.exp(-T(.9)*4.5),.6);AT(z,clang(),.4);AT(z+.25,clang(),.25);AT(z+.1,horn((31,38,43),1.2),.36)
ruge(z,D['explota']+S['explota']-z+D['ola']+.4,.42);AT(W('ola','ocho'),boom(),.7);corre(W('ola','a'),e_('ola')-W('ola','a'),.3);AT(W('ola','cincuenta'),roll(.7),.2);AT(W('ola','cincuenta')+.7,ding(),.3)
ruge(S['rompe'],D['rompe'],.34)
for w,f in(('casas',50),('carros',60)):x=W('rompe',w);AT(x,thud(f,8),1);AT(x,noise(.5,200,3500)*np.exp(-T(.5)*8),.42);AT(x+.12,knock(),.5);AT(x+.24,knock(),.35)
x=W('rompe','dobla');AT(x,clang(),.6);AT(x+.12,clang(),.4);AT(x,boom(),.9);n=.8;t=T(n);AT(x,np.sin(2*np.pi*(170*t+90*t*t+4*np.sin(t*60)/9))*np.exp(-t*3),.18)
AT(W('pegados','peor'),boom(),.9);AT(W('pegados','peor'),horn((38,41,44),.9),.3);a=W('pegados','cuanto');z=W('pegados','hundes')
for k in range(int((z-a)/.34)):glup(a+.1+k*.34,.3)
glup(z,.9);AT(z,boom(),.8);gota(z+.5,.5);gota(z+.68,.35)
AT(S['muertos']+.05,bell(170),.5);AT(W('muertos','veintiuna'),boom(),.8);AT(W('muertos','heridos'),boom(),.6)
x=S['puerto']+.05;d=W('puerto','el')-x;t=T(max(.4,d));AT(x,noise(max(.4,d),1200,7000)*np.minimum(1,t*8)*np.minimum(1,(max(.4,d)-t)*8),.24);AT(W('puerto','el'),splash(1),.4);AT(W('puerto','marrón'),horn((41,46),.9),.26)
x=W('puerto','durante');z=e_('puerto');[AT(x+k*(z-x)/5.2,pop(),.35) for k in range(5)]
AT(S['olor']+.05,harp(),.22);AT(W('olor','olor'),boom(),.7);AT(W('olor','olor'),harp(),.2)
AT(S['fin']+.05,harp(),.2);AT(W('fin','dulce'),ding(),.24);x=W('fin','corre');AT(x,boom(),1);AT(x,horn((38,45,50),.8),.34);corre(x+.1,e_('fin')-x,.32);ruge(x,e_('fin')-x+.1,.42)
