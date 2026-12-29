c=open('../corea/cues.py').read();i=c.index('#FX');defs=[]
for l in c[i:].split('\n'):
    if l.startswith(('#FX','def ','    ')):defs.append(l)
    else:break
head='''BPM=96;ORG=.4;DRUM=1;A=[[45,52,57],[41,48,53],[48,52,55],[43,50,55]]
e_=lambda l:S[l]+D[l]
quiet=[(W('hook','te')-.05,W('hook','te')+.5),(W('frio','y'),e_('frio')),(S['aviso'],e_('aviso'))]
'''
fx=r'''def pum(t,g=1):AT(t,thud(48,7),g);AT(t,noise(.16,300,3800)*np.exp(-T(.16)*32),g*.55);AT(t,boom(),g*.55);AT(t-.13,whoosh(),g*.45)
def gong(t,g=.4,n=3):[(AT(t+i*.24,bell(880),g),AT(t+i*.24,bell(1320),g*.6),AT(t+i*.24,clang(),g*.35)) for i in range(n)]
def publ(t,d,g=.4):AT(t,crowd(d),g);AT(t,noise(d,350,2200)*np.sin(np.pi*T(d)/d)**.7,g*.28)
def maza(t,g=.8):AT(t,knock(),g);AT(t,thud(80,12),g*.8)
def aleteo(t,n=8,g=.13):[AT(t+i*.075,noise(.06,400,2600)*np.sin(np.pi*T(.06)/.06),g) for i in range(n)]
def rug(t,d=1.2,g=.7):x=T(d);AT(t,(np.sign(np.sin(2*np.pi*np.cumsum(95-35*x/d)/sr))*.35+noise(d,60,900))*(.6+.4*np.sin(2*np.pi*27*x))*np.sin(np.pi*x/d)**.6,g)
def cae(t,g=1):AT(t,thud(38,5),g);AT(t,boom(),g);AT(t,noise(.5,30,300)*np.exp(-T(.5)*8),g*.6)
fin_=e_('fin')
AT(0,noise(fin_+.6,150,700),.02)
def late(a,b,p,g=.6):
    x=a
    while x<b:AT(x,heart(),g);x+=p
def sir(t,d,g=.16):x=T(d);AT(t,np.sin(2*np.pi*np.cumsum(760+220*np.sign(np.sin(2*np.pi*1.6*x)))/sr)*np.minimum(1,np.minimum(x*4,(d-x)*4)),g)
AT(.02,boom(),.45);AT(.02,noise(.14,300,7000)*np.exp(-T(.14)*30),.4);AT(W('hook','de'),whoosh(),.6);pum(W('hook','en'),.5)
x=S['seg1'];AT(x,pop(),.4);late(x,e_('seg1'),.55,.45);AT(W('seg1','adrenalina'),horn((40,47,52),1),.25)
x=S['seg10'];AT(x,pop(),.4);AT(W('seg10','llega'),noise(.7,2500,8000)*np.sin(np.pi*T(.7)/.7),.16);cae(e_('seg10')-.5,.9)
x=S['min1'];AT(x,ding(),.3);late(x,e_('min1'),.36,.75);[AT(W('min1','pierdes')+i*.32,pop(),.18) for i in range(5)]
x=S['aviso'];late(x,W('aviso','puedes'),.4,.7);AT(W('aviso','arteria'),boom(),.7);AT(W('aviso','arteria'),scratch(),.25);[AT(W('aviso','puedes')+i*.22,knock(),.4) for i in range(int((e_('aviso')-W('aviso','puedes'))/.22))]
x=S['ayuda'];AT(x,whoosh(),.5);[AT(x+i*.2,knock(),.25) for i in range(6)];x=W('ayuda','con');[pum(x+i*.45,.35) for i in range(3)];AT(W('ayuda','sin'),clang(),.25)
x=S['torni'];AT(x,ding(),.3);x=W('torni','un');AT(x,whoosh(),.5);AT(x+.1,clang(),.3);x=W('torni','bien');[AT(x+i*.09,knock(),.45) for i in range(6)];pum(x+.2,.8)
x=S['frio'];AT(x,noise(e_('frio')-x,300,1500)*np.sin(np.pi*T(e_('frio')-x)/(e_('frio')-x)),.16);late(x,W('frio','y'),.9,.6);late(W('frio','y'),e_('frio'),.8,1.0)
x=S['amb'];sir(x,S['oro']-x+1.2);AT(W('amb','llega'),horn((45,52,57),.8),.3);AT(x,boom(),.6)
x=W('oro','hora');AT(x,harp(),.45);AT(x,bell(880),.25);x=W('oro','cuanto');sir(x,W('oro','entres')-x,.1);x=W('oro','entres');AT(x,whoosh(),.5);[AT(x+.3+i*.55,bell(1320),.14) for i in range(3)]
x=S['bala'];AT(x,pop(),.45);AT(W('bala','muchas'),ding(),.35);AT(W('bala','sacarla'),whoosh(),.4)
x=S['fin'];AT(x,harp(),.35);x=W('fin','llama');[AT(x+i*.14,bell(1046),.22) for i in range(3)];pum(W('fin','y'),.7);AT(W('fin','lo'),ding(),.45);late(W('fin','lo'),fin_+.3,.5,.5)
'''
open('cues.py','w').write(head+'\n'.join(defs)+'\n'+fx)
