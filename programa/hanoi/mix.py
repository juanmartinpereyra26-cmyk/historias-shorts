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
A=[[50,53,57],[43,46,50],[45,49,52],[50,53,57]];bt=60/122;b=0
def box(f):
    t=T(1.6);return np.exp(-t*3.2)*(np.sin(6.283*f*t)+.35*np.sin(6.283*f*2.756*t)*np.exp(-t*5)+.2*np.sin(6.283*f*5.4*t)*np.exp(-t*12))
quiet=[(W('peste','peor')+.1,W('peste','peste')),(W('raro','hasta'),W('raro','sin')),(W('truco','por'),W('truco','porque')),(W('granja','peor')+.2,W('granja','criaderos'))]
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
def chi(f=2600,d=.13):t=T(d);return np.sin(6.283*(f*t+900*np.sin(t*40)/40*3))*np.sin(np.linspace(0,np.pi,len(t)))**2
def coin():t=T(.5);return np.exp(-t*9)*(np.sin(6.283*1976*t)*(t<.07)+np.sin(6.283*2637*t)*(t>=.07))
def snip():n=noise(.05,3500,12000)*np.exp(-T(.05)*50);y=np.zeros(int(.16*sr));y[:len(n)]=n;k=int(.09*sr);y[k:k+len(n)]+=n*1.3;return y
def sq(t0,n,g=.1,dt=.13):
    for k in range(n):AT(t0+k*dt+R2.uniform(0,.05),chi(R2.uniform(2100,3400),R2.uniform(.07,.16)),g)
R2=np.random.default_rng(3)
sq(.05,9);AT(W('hook','fuera') if 0 else .35,pop(),.3);sq(W('hook','empezó'),7,.1);AT(W('hook','criarlas'),thud(62,7),.7);AT(W('hook','criarlas'),pop(),.35)
AT(S['ciudad']+.05,bell(392),.12);AT(W('ciudad','estrenan'),pop(),.3);AT(W('ciudad','alcantarillas'),noise(1.2,250,1400)*np.sin(np.linspace(0,np.pi,int(1.2*sr))),.12)
for k in range(5):AT(W('hotel','hotel')+.2+k*.07,coin(),.12)
AT(W('hotel','hotel'),pop(),.3);AT(W('peste','peste'),bell(98),.35);AT(W('peste','peste'),bell(104),.3);AT(W('peste','peste'),thud(48,5),.9)
sq(S['caza']+.1,12,.09)
for k in range(12):AT(W('caza','mataron')-.1+k*.075,pop(),.13)
AT(W('caza','mataron')+.85,thud(55,6),.8);AT(S['oferta']+.4,pop(),.3)
for k in range(6):AT(W('oferta','dinero')+k*.11,coin(),.16)
AT(W('oferta','un'),pop(),.35);AT(W('oferta','centavo'),coin(),.3);AT(W('oferta','cola'),pop(),.3)
for k in range(12):AT(W('exito','llegaron')-.1+k*.07,pop(),.13)
AT(W('exito','montones'),coin(),.28);AT(W('raro','perfecto'),bell(523),.12);sq(W('raro','ratas'),4,.12);AT(W('raro','sin'),knock(),.7);AT(W('raro','sin'),thud(58,6),.9)
AT(W('truco','por')+.02,pop(),.4);AT(W('truco','cola')+.08,snip(),.75);AT(W('truco','cola')+.2,chi(3300,.22),.25);sq(W('truco','soltaban'),4,.12,.1)
for k in range(13):AT(W('truco','más')+k*.063,pop(),.17)
sq(W('truco','más'),9,.09,.08);AT(W('granja','criaderos'),knock(),.6);AT(W('granja','criaderos'),thud(55,6),.8);sq(W('granja','criaderos'),14,.1,.1)
AT(W('fin','canceló'),knock(),.9);AT(W('fin','canceló'),thud(75),.6);AT(W('fin','moraleja'),pop(),.3);AT(W('fin','pagas'),coin(),.25);AT(W('fin','pagas')+.7,coin(),.22)
sq(W('fin','te'),24,.12,.07)
for k in range(8):AT(W('fin','te')+k*.13,thud(90,16),.25)
AT(W('fin','más'),thud(50,5),.9)
ir=noise(1.1,200,5000)*np.exp(-T(1.1)*5);ir/=np.sqrt((ir**2).sum());wet=fftconvolve(m*.5+fx*.5,ir)[:N]
env=sosfilt(butter(1,5,fs=sr,output='sos'),np.abs(v));duck=1-.55*np.clip(env/.08,0,1);f=np.ones(N);f[-int(.7*sr):]=np.linspace(1,0,int(.7*sr))
o=np.tanh((v*.95+(m+wet*.35)*duck*.42*f+fx*.52*(1-.45*np.clip(env/.08,0,1)))*1.05);sf.write('mix.wav',np.stack([o,o],1)/max(1,abs(o).max()),sr)
