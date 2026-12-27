BPM=112;ORG=1.1;DRUM=.6;A=[[50,53,57],[46,50,53],[43,46,50],[45,49,52]]
e_=lambda l:S[l]+D[l]
quiet=[(W('hook','enterraran'),S['muerto']),(W('muerto','y'),e_('muerto')),(S['muertos'],W('muertos','los')),(W('cero','que'),e_('cero')),(W('fin','no'),e_('fin'))]
#FX
def ding2(t0,n,g=.3,gap=.24,f=880):
    for k in range(n):AT(t0+k*gap,bell(f*(1 if k%2==0 else 1.12)),g)
AT(0,boom(),.7);ding2(.02,9,.3);x=W('hook','enterraran')-.05;AT(x,boom(),.9);AT(x,noise(.9,60,900)*np.exp(-T(.9)*3),.5)
for k in range(5):AT(x+.8+k*.2,bell(620)[:int(.6*sr)],.08)
for k in range(6):AT(S['muerto']+.05+k*.22,pizz(hz(50+k)),.4)
x=W('muerto','y');AT(x,boom(),1);AT(x,horn((38,44,50),1.1),.35);AT(x+.1,buzz(.9),.12)
x=W('invento','inventó');AT(x,ding(),.3);AT(x,pop(),.4);x=W('invento','alarma');ding2(x-.05,5,.3,.2);AT(x,boom(),.6)
AT(S['panico']+.05,crowd(max(.5,W('panico','de')-S['panico'])),.28);x=W('panico','de')
for k in range(9):AT(x+k*.19,knock(),.45)
AT(x,boom(),.8);AT(x,horn((49,55),.7),.2);AT(W('panico','viva'),boom(),.7)
AT(S['wash']+.03,horn((50,57,62),.8),.26);AT(S['wash']+.03,boom(),.5);AT(W('wash','pidió'),pop(),.45)
for k in range(9):AT(W('wash','antes')+k*.25,knock()[:int(.05*sr)],.22)
for w in('manos','pies','cabeza'):AT(W('cuerdas',w)-.03,pop(),.5);AT(W('cuerdas',w)-.03,pluck(196,.4),.3)
x=W('cuerdas','mueves')
for k in range(4):AT(x+k*.16,pluck(130+k*12,.4),.3)
ding2(W('cuerdas','y',1)+.05,6,.32,.21)
for k in range(8):AT(S['aire']+k*.17,thud(95,25),.3)
x=W('aire','y')
for k in range(5):AT(x+k*.42,noise(.3,300,2600)*np.sin(np.linspace(0,np.pi,int(.3*sr))),.42)
AT(W('aire','aire'),harp(),.2)
AT(S['muertos'],boom(),.6);
for k in range(3):AT(S['muertos']+.2+k*.45,heart(),.7)
x=W('muertos','mueven');AT(x,boom(),.9);AT(x,horn((49,55,61),.9),.3)
for k in range(4):AT(x+k*.17,knock(),.4)
x=W('muertos','hincha');t=T(.9);AT(x-.1,np.sin(6.283*np.cumsum(90+190*(t/.9)**2)/sr)*np.sin(np.linspace(0,np.pi,len(t))),.3);AT(x+.3,buzz(.8),.1)
ding2(W('muertos','cuerda')-.05,6,.32,.21);AT(W('muertos','cuerda'),boom(),.6)
AT(S['cero']+.05,roll(max(.4,W('cero','que')-S['cero'])),.3);x=W('cero','ni');AT(x,boom(),1);AT(x,horn((38,44,50),1.1),.35);AT(x,scratch(),.4)
ding2(W('fin','escuchas'),3,.2,.4,740);x=W('fin','no');AT(x,boom(),1);AT(x,horn((38,45,51),1),.34);AT(x+.1,knock(),.5)
x=W('fin','porque');AT(x,noise(max(.4,e_('fin')-x),50,700)*np.linspace(0,1,int(max(.4,e_('fin')-x)*sr))**2,.7)
