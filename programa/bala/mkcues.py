c=open('../corea/cues.py').read();i=c.index('#FX');defs=[]
for l in c[i:].split('\n'):
    if l.startswith(('#FX','def ','    ')):defs.append(l)
    else:break
head='''BPM=112;ORG=.4;DRUM=1;A=[[45,52,57],[41,48,53],[48,52,55],[43,50,55]]
e_=lambda l:S[l]+D[l]
quiet=[(W('hook','te')-.05,W('hook','te')+.5),(W('frio','y'),e_('frio')+.4)]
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
AT(.08,boom(),.55);AT(.08,noise(.14,300,7000)*np.exp(-T(.14)*30),.45);AT(.02,whoosh(),.3)
x=W('hook','cinco');[AT(x+i*.28,knock(),.4) for i in range(4)];AT(W('hook','vida'),horn((38,44),.8),.3)
AT(S['pierna'],whoosh(),.5);pum(W('pierna','acaba'),.8);AT(W('pierna','arteria'),scratch(),.25);AT(W('pierna','de'),boom(),.5)
x=S['seg'];AT(x,pop(),.4);AT(W('seg','ni'),ding(),.3);AT(W('seg','la'),horn((40,47,52),1),.22);late(W('seg','la'),e_('seg'),.45,.5);AT(W('seg','engaña'),boom(),.6)
x=S['min1'];cae(x+.1,.8);late(x+.5,e_('min1'),.36,.75);[AT(W('min1','saca')+i*.28,pop(),.2) for i in range(5)]
x=S['manos'];AT(x,whoosh(),.5);[AT(x+i*.2,knock(),.25) for i in range(6)];pum(W('manos','apretar'),.7);[pum(W('manos','con')+i*.4,.3) for i in range(3)];AT(W('manos','sin'),clang(),.3)
AT(S['torni'],ding(),.3);x=W('torni','un');AT(x,whoosh(),.5);AT(x+.1,clang(),.3);x=W('torni','más');[AT(x+i*.09,knock(),.45) for i in range(6)];pum(W('torni','va'),.8);x=W('torni','y');AT(x,harp(),.45);AT(x,ding(),.45);AT(x+.15,coin(),.3)
x=S['frio'];d=e_('frio')-x;AT(x,noise(d,300,1500)*np.sin(np.pi*T(d)/d),.16);late(x,W('frio','y'),.8,.7);late(W('frio','y'),e_('frio'),1.0,1.0);AT(W('frio','sin'),horn((33,39),1.2),.35);AT(W('frio','y'),bell(196),.3)
x=S['amb'];pum(x+(e_('amb')-x)*.06,.6);x=W('amb','llega');sir(x,W('amb','la',1)-x);AT(x,horn((45,52,57),.8),.3);x=W('amb','la',1);AT(x,harp(),.45);AT(x,bell(880),.2)
AT(S['bala'],pop(),.5);AT(S['bala']+.1,whoosh(),.4);x=W('bala','jamás');AT(x+.25,buzz(.5),.4);pum(x+.25,.6);AT(W('bala','muchas'),ding(),.3);AT(W('bala','para'),pop(),.4)
AT(S['repaso'],horn((45,52,57),.7),.25);x=W('repaso','presiona');pum(x,.7);x=W('repaso','torniquete');pum(x,.7);AT(x+.1,clang(),.25);x=W('repaso','y');[AT(x+i*.14,bell(1046),.22) for i in range(3)]
AT(S['fin'],harp(),.35);late(W('fin','sabrías'),fin_+.3,.5,.55);pum(W('fin','torniquete'),.7)
'''
open('cues.py','w').write(head+'\n'.join(defs)+'\n'+fx)
