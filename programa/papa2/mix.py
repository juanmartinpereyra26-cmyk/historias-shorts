import numpy as np,soundfile as sf,json
from scipy.signal import resample_poly,butter,sosfilt,fftconvolve
sr=44100;TL=json.load(open('tl.json'));S={x['id']:x['s'] for x in TL};D={x['id']:x['e']-x['s'] for x in TL};N=int(TL[-1]['e']*sr)
v,_=sf.read('voz.wav');v=resample_poly(v,147,80)[:N];v=np.pad(v,(0,N-len(v)));rs=np.random.default_rng(5);m=np.zeros(N);fx=np.zeros(N)
def add(b,t,a,g):
    i=int(t*sr)
    if 0<=i<N:a=a[:N-i];b[i:i+len(a)]+=a*g
T=lambda d:np.arange(int(d*sr))/sr
hz=lambda n:440*2**((n-69)/12)
def pluck(f,d=.9):
    t=T(d);return sum(np.exp(-t*(4+k*2.2))*np.sin(6.283*f*k*t)/k**1.1 for k in range(1,7))*.6
def pizz(f):
    t=T(.35);return np.exp(-t*13)*(np.sin(6.283*f*t)+.4*np.sin(12.566*f*t))
def organ(f,d):
    t=T(d);e=np.minimum(1,t/.25)*np.minimum(1,(d-t)/.3);return e*sum(a*np.sin(6.283*f*k*t+.3*np.sin(6.283*5*t)*.1) for k,a in((1,1),(2,.5),(3,.22),(4,.15)))/1.9
def noise(d,lo,hi):return sosfilt(butter(2,[lo,hi],'band',fs=sr,output='sos'),rs.normal(size=int(d*sr)))
W=lambda l,w,n=0:[x[1] for x in next(q for q in TL if q['id']==l)['w'] if __import__('re').sub(r'\W','',x[0].lower())==w][n]
A=[[50,53,57],[43,46,50],[45,49,52],[50,53,57]];bt=60/126;b=0
def box(f):
    t=T(1.6);return np.exp(-t*3.2)*(np.sin(6.283*f*t)+.35*np.sin(6.283*f*2.756*t)*np.exp(-t*5)+.2*np.sin(6.283*f*5.4*t)*np.exp(-t*12))
quiet=[(W('grito','y'),S['grito']+D['grito']),(W('culpable','adivina'),W('culpable','culpable')),(W('mismo','lo',1),S['mismo']+D['mismo']),(W('caida','y'),S['caida']+D['caida']),(W('fin','todo'),S['fin']+D['fin'])]
while b*bt<N/sr:
    t=b*bt;q=any(x<=t<z for x,z in quiet);c=A[(b//4)%4]
    if b%4==0:
        for n in c:add(m,t,organ(hz(n),4*bt+.2),.075 if not q else .035)
        add(m,t,organ(hz(c[0]-12),4*bt+.2),.09)
    if not q:
        add(m,t,pizz(hz(c[0]-(12 if b%2==0 else 5))),.4)
        for h in(0,.5):
            z=(b*2+int(h*2))%8;add(m,t+h*bt,box(hz([c[0]+24,c[2]+24,c[1]+36,c[2]+24,c[0]+36,c[2]+24,c[1]+36,c[1]+24][z])),.06)
        if b%2:add(m,t,noise(.05,3000,9000)*np.exp(-T(.05)*80),.15)
        if b%4==0:tt=T(.3);add(m,t,np.exp(-tt*14)*np.sin(6.283*(52*tt+3*(1-np.exp(-tt*30)))),.5)
    b+=1
def whoosh(d=.28):return noise(d,400,3200)*np.sin(np.linspace(0,np.pi,int(d*sr)))**2
def pop():t=T(.09);return np.sin(6.283*(430*t+2000*t*t))*np.exp(-t*34)
def thud(f=60,k=11):t=T(.45);return np.exp(-t*k)*np.sin(6.283*f*t)+noise(.45,80,900)*np.exp(-t*30)*.9
def knock():t=T(.2);return np.exp(-t*30)*(np.sin(6.283*210*t)+.7*np.sin(6.283*530*t))+noise(.2,800,4000)*np.exp(-t*120)
def bell(f=440):t=T(2.2);return sum(a*np.exp(-t*k)*np.sin(6.283*f*r*t) for r,a,k in((1,1,1.8),(2.01,.6,2.6),(2.76,.4,3.5),(5.4,.2,6)))

def ding():t=T(1.5);return sum(a*np.exp(-t*k)*np.sin(6.283*1250*r*t) for r,a,k in((1,1,3),(2.4,.55,5),(3.9,.3,8),(5.2,.2,12)))
def heart():t=T(.5);x=np.exp(-t*16)*np.sin(6.283*52*t);y=np.zeros_like(x);n=int(.17*sr);y[n:]=x[:-n];return x+.7*y
AT=lambda t,a,g:add(fx,t,a,g)
import subprocess,re
cuts=json.loads(open('cortes.json').read())
for c in cuts[1:]:AT(c[1]-.12,whoosh(),.2)
def coin():t=T(.5);return np.exp(-t*9)*(np.sin(6.283*1976*t)*(t<.07)+np.sin(6.283*2637*t)*(t>=.07))
R2=np.random.default_rng(3)
def crowd(d):
    n=int(d*sr);o=np.zeros(n)
    for k in range(16):
        f=R2.uniform(130,330);t=T(d)[:n];ph=2*np.pi*np.cumsum(f*(1+.05*np.sin(6.283*R2.uniform(2,5)*t+R2.uniform(0,6))))/sr
        o+=sosfilt(butter(2,[450,1500],'band',fs=sr,output='sos'),np.sign(np.sin(ph)))*(.5+.5*np.sin(6.283*R2.uniform(1.5,3.5)*t+R2.uniform(0,6)))
    return o/abs(o).max()*np.minimum(1,np.minimum(T(d)[:n]/.1,(d-T(d)[:n])/.15))
def splash(d=1.1):return noise(d,500,7000)*np.exp(-T(d)*4.5)*np.minimum(1,T(d)/.02)
def buzz(d=1):t=T(d);x=np.zeros(len(t));ph=2*np.pi*np.cumsum(190+22*np.sin(6.283*2.1*t))/sr;x=np.sign(np.sin(ph));return sosfilt(butter(2,[300,2500],'band',fs=sr,output='sos'),x)*np.sin(np.linspace(0,np.pi,len(t)))
def scratch():
    d=.42;t=T(d);f=900+1500*np.abs(np.sin(6.283*3.2*t));return (np.sin(2*np.pi*np.cumsum(f)/sr)*.4+noise(d,900,6000)*1.2)*np.exp(-t*3)
def clang():t=T(1.3);return sum(a*np.exp(-t*k)*np.sin(6.283*f*t) for f,a,k in((181,1,4),(467,.7,5),(733,.6,6),(1190,.4,8),(1870,.3,10)))
def harp():
    o=np.zeros(int(1.6*sr))
    for i,n in enumerate((62,65,69,74,77,81,86)):
        a=pluck(hz(n),.9);k=int(i*.06*sr);o[k:k+len(a)]+=a*.5
    return o
def roll(d):
    o=np.zeros(int((d+.3)*sr));x=0
    while x<d:
        a=noise(.09,120,2500)*np.exp(-T(.09)*45);k=int(x*sr);o[k:k+len(a)]+=a*(.35+.65*x/d);x+=.045
    return o
def boom():t=T(1.1);return np.exp(-t*4.5)*np.sin(6.283*(44*t+4*(1-np.exp(-t*22))))+noise(1.1,60,500)*np.exp(-t*14)
def horn(ns,d=.7):
    t=T(d);return sum(sosfilt(butter(1,1800,fs=sr,output='sos'),2*((hz(n)*t)%1)-1) for n in ns)/len(ns)*np.minimum(1,t/.02)*np.exp(-t*3.2)
AT(0,boom(),1);AT(0,noise(.5,200,3000)*np.exp(-T(.5)*8),.5);AT(.05,horn((38,45,50,53),1),.3);AT(.45,knock(),.4)
AT(W('hook','gritarle')-.35,horn((50,56),.6),.18);AT(W('hook','gritarle'),boom(),.6);AT(W('hook','para')+.12,pop(),.35)
AT(S['quien']+.05,bell(392),.14);AT(S['quien']+.5,bell(523),.08)
x=W('quien','formoso')-.1;AT(W('quien','muerto'),buzz(1.1),.12);AT(x,thud(70),.6);x=W('quien','papa');AT(x,thud(60),.7);AT(x,horn((50,53,57),.6),.22)
AT(W('juicio','papa'),harp(),.22);AT(W('juicio','papa'),pop(),.45);x=W('juicio','trono')-.05;AT(x,boom(),.8);AT(x+.24,knock(),.25)
x=W('juicio','juicio');AT(x,knock(),.8);AT(x+.17,knock(),.8);AT(x,horn((38,50,57),.9),.28)
AT(W('grito','por'),boom(),.75);AT(W('grito','por'),horn((49,55),.6),.2)
x=W('grito','y');AT(x,buzz(.95),.16)
for k in range(3):AT(W('grito','y')+.6+k*.25,pizz(hz(57-k*3)),.5)
AT(S['diacono']+.1,whoosh(.4),.4);AT(W('diacono','diácono'),pop(),.4);AT(W('diacono','a',1)+.1,pop(),.4)
for k in range(5):AT(W('diacono','a',1)+.1+k*.24,pizz(hz(62+(k%2)*3)),.22)
AT(S['crimen']+.02,boom(),.6);AT(W('crimen','obispo'),pop(),.35);AT(W('crimen','papa'),harp(),.24);AT(W('crimen','papa'),coin(),.12)
AT(S['mismo']+.03,pop(),.4);AT(W('mismo','lo',1)-.02,scratch(),.55);AT(W('mismo','mismo'),boom(),.7)
x=W('culpable','adivina');AT(x,roll(W('culpable','culpable')-x),.55);x=W('culpable','culpable');AT(x,boom(),1);AT(x,knock(),.9);AT(x+.02,horn((38,44,50),1.1),.32)
AT(S['castigo']+.1,harp(),.12);x=W('castigo','dedos')-.12;AT(x-.12,noise(.22,2500,11000)*np.sin(np.linspace(0,np.pi,int(.22*sr))),.6);AT(x,knock(),.9);AT(x,thud(80),.6)
for k in range(3):AT(x+.55+k*.1,pop(),.18)
x=W('castigo','y')+.18;t=T(.75);AT(x,np.sin(6.283*np.cumsum(1500-1100*t/.75)/sr)*np.sin(np.linspace(0,np.pi,len(t)))**.5,.12);AT(x+.75,splash(),.75);AT(x+.75,thud(55),.6)
x=W('rio','lo')-.05
for k in range(8):AT(max(S['rio'],x-1)+k*.12,pop(),.1)
AT(x,splash(),.8);AT(x,boom(),.5);AT(x+.05,horn((57,62,66),.6),.2);AT(x+.75,splash(.7),.35)
AT(W('rio','y'),harp(),.2);AT(W('rio','milagros'),harp(),.3);AT(W('rio','milagros'),coin(),.2)
AT(S['caida'],crowd(max(.5,W('caida','esteban')-S['caida'])),.3);AT(S['caida'],boom(),.7)
x=W('caida','cárcel')-.05;AT(x,clang(),.55);AT(x,boom(),.7)
x=W('caida','y')
for k in range(3):AT(x+k*.42,heart(),.9)
x=W('caida','estrangularon')+.1;AT(x,boom(),.8);x+=.6;AT(x,knock(),.45);AT(x+.21,knock(),.25);AT(x+.38,knock(),.14)
AT(S['fin']+.05,bell(523),.16);AT(S['fin']+.5,harp(),.16);x=W('fin','prohibió');AT(x+.08,knock(),.9);AT(x+.08,boom(),.7)
x=W('fin','todo');e=S['fin']+D['fin'];n=max(.4,e-x);t=T(n);AT(x,noise(n,50,700)*(t/n)**2,.7);AT(x,np.sin(6.283*np.cumsum(55+60*(t/n)**2)/sr)*(t/n),.4)
ir=noise(1.1,200,5000)*np.exp(-T(1.1)*5);ir/=np.sqrt((ir**2).sum());wet=fftconvolve(m*.5+fx*.5,ir)[:N]
env=sosfilt(butter(1,5,fs=sr,output='sos'),np.abs(v));duck=1-.55*np.clip(env/.08,0,1);f=np.ones(N);f[-int(.12*sr):]=np.linspace(1,0,int(.12*sr))
o=np.tanh((v*.95+(m+wet*.35)*duck*.42*f+fx*.52*(1-.45*np.clip(env/.08,0,1)))*1.05);sf.write('mix.wav',np.stack([o,o],1)/max(1,abs(o).max()),sr)
