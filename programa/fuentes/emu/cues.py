BPM=126;ORG=.7;DRUM=1.0;A=[[45,52,57],[43,50,55],[41,48,53],[40,47,52]]
e_=lambda l:S[l]+D[l]
import random as _r;R_=[_r.Random(i).random() for i in range(9)]
quiet=[(W('hook','y'),W('hook','perdieras')),(W('trampa','y'),e_('trampa')),(W('vigia','tiene')+.3,W('vigia','un')),(W('tanques','balas')+.2,W('tanques','como'))]
#FX
def rafaga(t0,d,g=.42):
    k=0
    while k*.085<d:AT(t0+k*.085,thud(110,60)+0,g);AT(t0+k*.085,noise(.06,900,5200)*np.exp(-T(.06)*50),g*.8);k+=1
def graz(t0,g=.3,f=70):
    t=T(.28);AT(t0,np.sin(6.283*np.cumsum(f*2+30*np.sin(t*40))/sr)*np.exp(-t*7)*(1+.6*np.sin(6.283*28*t)),g)
def pasos(t0,d,g=.22,s=.09):
    for k in range(int(d/s)):AT(t0+k*s,thud(80+(k%3)*14,30),g)
AT(0,boom(),.7);rafaga(.08,W('hook','pájaros')-.12);x=W('hook','pájaros');pasos(x,W('hook','y')-x,.3);graz(x+.1);graz(x+.5,.3,62)
x=W('hook','perdieras');AT(x,boom(),1);AT(x,horn((38,44,50),1),.36);AT(x+.15,harp(),.16)
AT(S['invade']+.05,harp(),.14);x=W('invade','invaden');pasos(x,W('invade','y')-x,.32);AT(x,boom(),.7);AT(x+.1,crowd(1),.14)
for k in range(6):AT(W('invade','comen')-.1+k*.16,scratch()[:int(.12*sr)],.34)
AT(W('invade','todo'),boom(),.6)
AT(S['piden']+.05,crowd(max(.5,W('piden','ametralladoras')-S['piden'])),.26);x=W('piden','ametralladoras');AT(x,boom(),.8);AT(x,clang(),.25)
AT(W('piden','manda'),knock(),.8);AT(W('piden','manda')+.05,ding(),.3)
AT(S['mayor']+.05,horn((50,57,62),.8),.3)
for k in range(6):AT(S['mayor']+k*.2,knock()[:int(.07*sr)],.28)
AT(W('mayor','dos'),clang(),.25);x=W('mayor','diez');AT(x,boom(),.6)
for k in range(16):AT(x+.1+k*.07,bell(1500+R_[k%7]*400)[:int(.12*sr)],.1)
AT(S['trampa']+.1,pizz(hz(45)),.4);AT(S['trampa']+.4,pizz(hz(46)),.4);AT(S['trampa']+.7,pizz(hz(47)),.4)
AT(W('trampa','apuntan'),clang(),.22);AT(W('trampa','apuntan')+.1,roll(max(.3,W('trampa','disparan')-W('trampa','apuntan')-.1)),.28)
x=W('trampa','disparan');rafaga(x,min(.75,W('trampa','y')-x),.5);x=W('trampa','traba');AT(x-.05,clang(),.5);AT(x+.2,knock(),.6);AT(x+.5,knock(),.45);AT(x+.35,buzz(.5),.12)
AT(S['vigia']+.05,pizz(hz(50)),.4);AT(S['vigia']+.35,pizz(hz(53)),.4);graz(S['vigia']+.6);x=W('vigia','se');pasos(x,W('vigia','cada')-x,.26);x=W('vigia','vigía');AT(x,ding(),.35);AT(x,boom(),.6);AT(x+.35,pop(),.4)
t=T(max(.6,D['camion']-.1));AT(S['camion']+.05,np.sign(np.sin(6.283*np.cumsum(52+14*np.minimum(1,t/1.5))/sr))*.5*np.minimum(1,t*6),.09)
AT(W('camion','camión'),clang(),.3);x=W('camion','pero');pasos(x,e_('camion')-x,.34,.075);AT(W('camion','rápido'),boom(),.6);graz(W('camion','rápido')+.1)
AT(S['tanques']+.08,pop(),.45);x=W('tanques','aguantan')
for k in range(7):AT(x+k*.17,clang()[:int(.2*sr)],.2)
x=W('tanques','como');AT(x,boom(),1);AT(x,horn((38,45,50),1.1),.36);AT(W('tanques','tanques'),boom(),.9)
for k,m in enumerate((57,56,55,54)):AT(W('retira','ejército')+k*.26,horn((m-12,),.3),.3)
x=W('retira','miles')
for k in range(9):AT(x+k*.09,bell(1700+(k%4)*230)[:int(.12*sr)],.09)
x=W('retira','casi');AT(x,crowd(1.6),.3);AT(W('retira','siguen'),boom(),.6);graz(x+.4);graz(x+.8,.3,60)
AT(S['fin']+.05,harp(),.2)
x=W('fin','emú');AT(x,boom(),1);AT(x,horn((50,57,62),1),.34);AT(x+.1,ding(),.3);graz(x+.2,.34)
AT(W('fin','porque'),roll(max(.4,e_('fin')-W('fin','porque'))),.32)
