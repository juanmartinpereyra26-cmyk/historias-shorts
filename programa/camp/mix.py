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
A=[[45,48,52],[41,45,48],[38,41,45],[40,44,47]];bt=60/104;b=0
def box(f):
    t=T(1.6);return np.exp(-t*3.2)*(np.sin(6.283*f*t)+.35*np.sin(6.283*f*2.756*t)*np.exp(-t*5)+.2*np.sin(6.283*f*5.4*t)*np.exp(-t*12))
q0=W('problema','los');quiet=[(0,W('hook','enterrado')),(W('problema','espantoso'),W('problema','mueven')),(W('nadie','que'),W('nadie','ninguna')),(W('fin','campana')-.1,99)]
while b*bt<N/sr:
    t=b*bt;q=any(x<=t<z for x,z in quiet);c=A[(b//4)%4]
    if b%4==0:
        for n in c:add(m,t,organ(hz(n),4*bt+.2),.075 if not q else .035)
        add(m,t,organ(hz(c[0]-12),4*bt+.2),.09)
    if not q:
        add(m,t,pizz(hz(c[0]-(12 if b%2==0 else 5))),.4)
        for h in(0,.5):
            z=(b*2+int(h*2))%8;add(m,t+h*bt,box(hz([c[0]+24,c[2]+24,c[1]+36,c[2]+24,c[0]+36,c[2]+24,c[1]+36,c[1]+24][z])),.06)
        if b%2:add(m,t,noise(.05,3000,9000)*np.exp(-T(.05)*80),.11)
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
for i in range(3):AT(.15+i*.62,heart(),.8)
AT(W('hook','dentro')-.02,thud(75,9),.6);AT(W('hook','enterrado'),thud(48,5),.8);AT(W('hook','vivo'),bell(147),.25)
AT(W('medicos','médicos')+.3,pop(),.3);AT(W('medicos','muerto'),knock(),.8);AT(W('medicos','muerto'),thud(80),.5);AT(W('medicos','muerto')+.18,pop(),.3)
AT(W('wash','esperaran')-.1,pop(),.3);AT(W('wash','antes')+.25,pop(),.25);AT(W('invento','médico')+.2,ding(),.22);AT(W('invento','ataúd'),pop(),.3)
for k in range(4):AT(W('invento','alarma')+k*.2,ding(),.2)
for w in('manos','pies','cabeza'):AT(W('cuerdas',w),pop(),.35)
for k in range(6):AT(W('cuerdas','sonaba')+k*.17,ding(),.24)
for k in range(9):AT(S['guardia']+k*.2,ding(),.09)
for k in range(9):AT(S['guardia']+.1+k*.15,knock(),.09)
z=W('guardia','bombearle')
for k in range(4):AT(z+k*.5,noise(.4,300,2200)*np.sin(np.linspace(0,np.pi,int(.4*sr)))**2,.3)
z=W('problema','mueven');AT(W('problema','espantoso'),bell(98),.3);AT(z,thud(55,6),.9);AT(z,bell(104),.3);AT(z,bell(110),.25);AT(z+.05,noise(.5,900,5000)*np.exp(-T(.5)*6),.25)
AT(W('gases','hincha')-.1,noise(.9,150,700)*np.linspace(.2,1,int(.9*sr))**2*(1+.6*np.sin(6.283*13*T(.9))),.3)
for k in range(6):AT(W('gases','campana')-.1+k*.2,ding(),.22)
for k in np.arange(S['nadie']+.25,W('nadie','ninguna')-.05,.09):AT(k,pop(),.09)
z=W('nadie','ninguna');AT(z,thud(50,5),.9);AT(z,bell(131),.25)
for k in range(5):AT(W('fin','campana')+k*.48,ding(),.2)
z=W('fin','caves');AT(z-.02,thud(45,5),1);AT(z,bell(98),.35);AT(z,bell(104),.3)
ir=noise(1.1,200,5000)*np.exp(-T(1.1)*5);ir/=np.sqrt((ir**2).sum());wet=fftconvolve(m*.5+fx*.5,ir)[:N]
env=sosfilt(butter(1,5,fs=sr,output='sos'),np.abs(v));duck=1-.55*np.clip(env/.08,0,1);f=np.ones(N);f[-int(.7*sr):]=np.linspace(1,0,int(.7*sr))
o=np.tanh((v*.95+(m+wet*.35)*duck*.62*f+fx*.75*(1-.25*np.clip(env/.08,0,1)))*1.05);sf.write('mix.wav',np.stack([o,o],1)/max(1,abs(o).max()),sr)
