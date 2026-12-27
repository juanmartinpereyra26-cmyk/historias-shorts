BPM=100;ORG=.34;DRUM=1.15;A=[[38,45,50],[34,41,46],[36,43,48],[33,40,45]]
e_=lambda l:S[l]+D[l]
quiet=[(S['gritos'],W('gritos','explosiones')),(W('mar','grados')+.3,W('mar','nadie')),(W('pileta','pies')+.3,W('pileta','agua')),(W('sueno','duermen')+.35,W('sueno','unas')),(W('ve','volador')+.3,W('ve','era')),(W('campana','veces')+.4,W('campana','todo')),(W('cafe','piso')+.3,W('cafe','junto')),(W('mayoria','llevas')+.3,W('mayoria','un')),(W('fin','la')-.1,e_('fin'))]
#FX
def fanf(t,g=.3,b=50):
    for i,(k,d) in enumerate([(0,.16),(0,.16),(7,.2),(12,.7)]):AT(t+[0,.17,.34,.52][i],horn((b+k,b+k+7),d+.1),g)
def furt(t0,n=5,s=.22,g=.38,b=(45,48,52,53,52,48)):
    for k in range(n):AT(t0+k*s,pizz(hz(b[k%6])),g)
def marcha(t,n=5,s=.27,g=.5):
    for k in range(n):AT(t+k*s,thud(70,14),g);AT(t+k*s,noise(.05,900,5000)*np.exp(-T(.05)*60),g*.5)
def clic(t,g=.5):AT(t,noise(.03,2500,9000)*np.exp(-T(.03)*90),g);AT(t+.07,noise(.04,1800,8000)*np.exp(-T(.04)*70),g*.8)
def viento(t,d=1.2,g=.25):AT(t,noise(d,200,900)*np.sin(np.pi*T(d)/d)**2,g)
def ola(t,d=1.8,g=.34):AT(t,noise(d,120,1500)*np.sin(np.pi*T(d)/d)**1.5,g)
def expl(t,g=1):AT(t,boom(),g);AT(t,thud(42,5),g);AT(t,noise(.9,60,900)*np.exp(-T(.9)*5),.55*g)
def camp_(t,g=.4):AT(t,bell(620),g);AT(t,bell(930),g*.45);AT(t,clang(),g*.35)
fin_=e_('fin')
AT(0,noise(fin_+.6,900,5200),.028)
expl(0,.9);AT(0,horn((26,33,38),1.1),.34);ola(.1,1.8,.24);x=S['hook'];marcha(x+.9,6);x=W('hook','un');AT(x,boom(),.9);AT(x,horn((26,33,39),1),.34)
AT(S['gritos'],ding(),.28);[AT(S['gritos']+i*.24,knock(),.22) for i in range(3)];x=W('gritos','explosiones');expl(x-.04,1);expl(x+.5,.7);x=W('gritos','gritos');AT(x,buzz(.45),.36);expl(x+.25,.6);x=W('gritos','semana');AT(x,boom(),1);AT(x,horn((26,33,39),1.2),.36)
ola(S['mar'],2,.34);AT(W('mar','orilla'),splash(),.4);ola(W('mar','abrazado'),2,.3);x=W('mar','doce');AT(x,ding(),.35);AT(x,boom(),.7);x=W('mar','nadie');AT(x,boom(),.9);AT(x,horn((26,33,38),1),.32)
AT(S['arena'],whoosh(),.4);x=W('arena','rodar');AT(x,thud(60,11),.8);[AT(x+i*.22,noise(.16,400,2600)*np.exp(-T(.16)*12),.35) for i in range(4)];AT(W('arena','mojado'),splash(),.3);AT(W('arena','helado'),bell(1300),.2);AT(W('arena','raspándote'),scratch(),.35);x=W('arena','todo');AT(x,boom(),.8)
AT(S['bote'],harp(),.3);x=W('bote','corriendo');AT(x,scratch(),.36);marcha(x+.12,6,.17,.6);x=W('bote','bote');AT(x,thud(48,7),1);AT(x,boom(),.8)
AT(S['pileta'],whoosh(),.35);AT(W('pileta','atan'),knock(),.55);AT(W('pileta','manos'),knock(),.55);AT(W('pileta','pies'),knock(),.65);x=W('pileta','agua');AT(x-.05,splash(1.4),.75);AT(x,boom(),.8);[AT(x+.3+i*.13,pop(),.2) for i in range(6)]
AT(S['sueno'],harp(),.25);[AT(W('sueno','toda')+i*.14,pop(),.32) for i in range(5)];x=W('sueno','cuatro');AT(x,boom(),1);AT(x,horn((26,32,38),1),.34)
[AT(S['ve']+i*.55,heart(),.5) for i in range(3)];x=W('ve','caballo');AT(x-.1,harp(),.42);AT(x+.1,whoosh(),.3);x=W('ve','era');AT(x,scratch(),.36);x=W('ve','avión');AT(x,buzz(.5),.3);AT(x,boom(),.7)
viento(S['campana'],1.6,.28);camp_(W('campana','campana'),.24);x=W('campana','tócala')+.12;q=min(1,(W('campana','todo')-W('campana','tócala'))/1.45);[camp_(x+a*q,.46) for a in (0,.42,.84)];x=W('campana','todo');AT(x,boom(),.8);viento(x,1.4,.3)
AT(W('cafe','ducha'),pop(),.35);AT(W('cafe','comida'),pop(),.35);AT(W('cafe','cama'),pop(),.35);AT(S['cafe'],harp(),.3);AT(W('cafe','casco'),whoosh(),.3);AT(W('cafe','piso'),thud(85,12),.9);AT(W('cafe','piso'),knock(),.5);x=W('cafe','junto');[AT(x+i*.09,knock(),.24) for i in range(9)];AT(x,horn((26,33,38),1.2),.3)
x=S['mayoria'];[AT(x+.35+i*.24,pop(),.36) for i in range(4)];x=W('mayoria','un');expl(x,1);AT(x,horn((26,33,39),1),.35)
camp_(W('fin','la'),.34);viento(S['fin'],1.4,.24)
