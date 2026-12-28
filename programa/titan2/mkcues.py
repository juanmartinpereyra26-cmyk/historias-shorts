c=open('../corea/cues.py').read();i=c.index('#FX');defs=[]
for l in c[i:].split('\n'):
    if l.startswith(('#FX','def ','    ')):defs.append(l)
    else:break
head='''BPM=100;ORG=.42;DRUM=.95;A=[[45,52,57],[41,48,53],[48,52,55],[43,50,55]]
e_=lambda l:S[l]+D[l]
quiet=[(W('verdad','nunca'),e_('verdad')),(W('daw','y'),e_('daw')),(W('abue','ella'),e_('abue')),(S['agua'],e_('agua'))]
'''
fx='''def ola(t,d=1.6,g=.25):AT(t,noise(d,150,1400)*np.sin(np.pi*T(d)/d)**2,g)
def viento(t,d=1.2,g=.25):AT(t,noise(d,200,900)*np.sin(np.pi*T(d)/d)**2,g)
def paso(t,n,dt=.24,g=.4):[AT(t+i*dt,knock(),g) for i in range(n)]
def ruge(t,d,g=.5):AT(t,noise(d,28,150)*np.sin(np.pi*T(d)/d)**.6,g)
def amor(t,g=.26):[AT(t+i*.11,bell(f),g) for i,f in enumerate((523,659,784,1047))]
fin_=e_('fin')
AT(0,noise(fin_+.6,90,420),.05)
AT(.02,splash(),.55);AT(.05,boom(),.9);ola(.1,1.8,.4);x=W('hook','titanic');AT(x-.1,horn((33,40,45),1.6),.5);AT(x,boom(),.9);x=W('hook','jack');AT(x,pop(),.5);x=W('hook','rose');AT(x,pop(),.5);AT(x+.1,harp(),.4)
paso(S['proa'],5,.23,.45);x=W('proa','y');AT(x-.05,whoosh(),.5);AT(x+.1,harp(),.5);viento(x,2.4,.35);x=W('proa','dicaprio');AT(x-.06,scratch(),.3);AT(x+.1,ding(),.36);AT(x+.24,ding(),.26);x=W('proa','abre');viento(x,2,.4);amor(x)
AT(S['grita'],whoosh(),.4);x=W('grita','iceberg');AT(x,boom(),1.3);AT(x,horn((21,28,33),1.4),.42);ruge(x,1.4,.5);x=W('grita','pero');AT(x,scratch(),.28);amor(W('grita','solo'),.3)
x=S['verdad'];AT(x,boom(),.9);AT(x+.06,harp(),.36);x=W('verdad','nunca');AT(x,whoosh(),.6);AT(x+.05,pop(),.6);AT(x+.12,noise(.6,600,5000)*np.exp(-T(.6)*5),.2);AT(W('verdad','existieron'),thud(48,6),.9)
AT(S['daw'],knock(),.4);x=W('daw','j');AT(x,scratch(),.3);AT(x+.3,ding(),.32);x=W('daw','trabajaba');AT(x,boom(),.7);ruge(x,2.4,.55);[AT(x+.25+i*.9,noise(.3,700,4000)*np.exp(-T(.3)*9),.3) for i in range(2)];x=W('daw','y');AT(x,knock(),.6);AT(x+.4,knock(),.5);x=W('daw','ni');AT(x,boom(),.9);AT(x,buzz(),.17)
x=S['choca'];[AT(x+i*.42,knock(),.35) for i in range(5)];AT(x,bell(330),.35);x=W('choca','chocan');AT(x,boom(),1.5);AT(x,clang(),.6);ruge(x,2.2,.9);AT(x+.1,splash(1.6),.5);AT(x+.3,noise(1,1500,7000)*np.exp(-T(1)*4),.24)
ola(S['abue'],2.4,.25);AT(S['abue'],harp(),.28);x=W('abue','eran');AT(x,whoosh(),.4);x=W('abue','reales');AT(x,bell(660),.36);AT(x,boom(),.8);x=W('abue','rechazó');AT(x,thud(55,7),.9);x=W('abue','para');amor(x,.28);[AT(x+.2+i*.62,heart(),.6) for i in range(3)]
x=S['banda'];[AT(x+i*.16,pluck(f,.9),.16) for i,f in enumerate((440,554,659,880,659,554,440,659,880,1109))];AT(W('banda','real'),boom(),.7);x=W('banda','y');ola(x,2.6,.5);ruge(x,2.2,.4);[AT(x+i*.2,pluck(f,.9),.12) for i,f in enumerate((659,587,554,494,440,415,392))]
x=S['agua'];AT(x,splash(1.5),.7);ola(x+.4,3,.35);x=W('agua','dos');AT(x,boom(),.8);AT(x,bell(1568),.2);AT(x+.12,bell(1976),.16);x=W('agua','rose');AT(x+.2,splash(),.5);AT(x+.5,thud(70,8),.6);ola(x+.4,2,.3)
AT(S['tabla'],pop(),.5);AT(S['tabla']+.15,ding(),.3);x=W('tabla','el');AT(x,knock(),.6);AT(x+.1,whoosh(),.4);AT(W('tabla','dobles'),splash(.8),.35);x=W('tabla','y');ola(x,2,.3);x=W('tabla','salvaba');AT(x-.05,harp(),.5);AT(x,bell(784),.34)
ola(S['fin'],2.4,.4);AT(W('fin','titanic'),horn((33,40,45),1.2),.34);x=W('fin','hazle');AT(x,splash(1.3),.7);AT(x,boom(),1);AT(W('fin','jack'),harp(),.45);AT(W('fin','jack'),ding(),.34)
'''
open('cues.py','w').write(head+'\n'.join(defs)+'\n'+fx)
