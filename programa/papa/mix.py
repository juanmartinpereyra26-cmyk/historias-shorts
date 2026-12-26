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
A=[[50,53,57],[46,50,53],[43,46,50],[45,49,52]];B=[[53,57,60],[48,52,55],[50,53,57],[46,50,53]]
bt=60/116/1;b=0
quiet=[(S['gritos']+D['gritos']*.36,S['gritos']+D['gritos']*.62),(S['veredicto'],S['veredicto']+D['veredicto']*.42),(S['carcel']+D['carcel']*.5,S['rescate'])]
while b*bt<N/sr:
    t=b*bt;q=any(a<=t<z for a,z in quiet);c=(B if t>=S['rescate'] else A)[(b//4)%4]
    if b%4==0:
        for n in c:add(m,t,organ(hz(n),4*bt+.2),.07 if not q else .05)
    if not q:
        add(m,t,pizz(hz(c[0]-(12 if b%2==0 else 0))),.38)
        for h in(0,.5):add(m,t+h*bt,pluck(hz(c[(b+int(h*2)*2)%3]+(24 if (b*2+int(h*2))%8 in(3,6) else 12))),.085)
        if b%2:add(m,t,noise(.05,3000,9000)*np.exp(-T(.05)*80),.12)
    b+=1
def whoosh(d=.28):return noise(d,400,3200)*np.sin(np.linspace(0,np.pi,int(d*sr)))**2
def pop():t=T(.09);return np.sin(6.283*(430*t+2000*t*t))*np.exp(-t*34)
def thud(f=60,k=11):t=T(.45);return np.exp(-t*k)*np.sin(6.283*f*t)+noise(.45,80,900)*np.exp(-t*30)*.9
def knock():t=T(.2);return np.exp(-t*30)*(np.sin(6.283*210*t)+.7*np.sin(6.283*530*t))+noise(.2,800,4000)*np.exp(-t*120)
def bell(f=440):t=T(2.2);return sum(a*np.exp(-t*k)*np.sin(6.283*f*r*t) for r,a,k in((1,1,1.8),(2.01,.6,2.6),(2.76,.4,3.5),(5.4,.2,6)))
P=lambda k,u,o,a,g:add(fx,S[k]+D[k]*u+o,a,g)
cuts=[('hook',.56),('odio',0),('odio',.36),('problema',0),('problema',.42),('tumba',0),('trono',0),('trono',.52),('gritos',0),('gritos',.36),('gritos',.62),('cargos',0),('veredicto',0),('dedos',0),('dedos',.55),('venganza',0),('venganza',.48),('carcel',0),('carcel',.24),('rescate',0),('rescate',.5),('fin',0),('fin',.46)]
for k,u in cuts:P(k,u,-.12,whoosh(),.22)
P('hook',0,0,bell(196),.3);P('odio',0,.1,bell(294),.13);P('odio',.36,D['odio']*.64*.55,noise(.25,1500,5000)*np.linspace(1,0,int(.25*sr)),.2)
P('problema',.42,.5,pop(),.3);P('tumba',0,.75,noise(.7,90,700)*np.sin(np.linspace(0,np.pi,int(.7*sr)))**.5,.55);P('tumba',0,1.35,thud(70),.35);P('trono',0,.15,pop(),.3)
P('gritos',0,.15,pop(),.3);P('gritos',.36,.25,pop(),.25);P('gritos',.62,.35,pop(),.3);P('cargos',0,.35,knock(),.3);P('cargos',.52,0,knock(),.3)
P('veredicto',.42,-.02,knock(),.8);P('veredicto',.42,-.02,thud(),.6);P('veredicto',.42,.16,knock(),.4)
P('dedos',0,.3,pop(),.25);P('dedos',0,1.2,noise(.12,4000,12000)*np.exp(-T(.12)*28),.45);P('dedos',.55,1.05,noise(.8,250,4500)*np.exp(-T(.8)*5.5),.55)
P('venganza',0,.7,pop(),.3);P('venganza',.48,1.2,bell(880),.12);P('carcel',0,.02,noise(1.2,300,1400)*np.minimum(1,T(1.2)*8)*(1+.5*np.sin(6.283*7*T(1.2)))*np.linspace(1,.2,int(1.2*sr)),.3)
P('carcel',.24,0,thud(90,8)+.5*np.pad(knock(),(0,int(.45*sr)-int(.2*sr))),.45);P('carcel',.83,0,bell(110),.35);P('rescate',0,.6,noise(.7,300,3500)*np.sin(np.linspace(0,np.pi,int(.7*sr))),.2);P('rescate',.5,0,bell(392),.15);P('fin',.46,.14,knock(),.5)
ir=noise(1.1,200,5000)*np.exp(-T(1.1)*5);ir/=np.sqrt((ir**2).sum());wet=fftconvolve(m*.5+fx*.5,ir)[:N]
env=sosfilt(butter(1,5,fs=sr,output='sos'),np.abs(v));duck=1-.55*np.clip(env/.08,0,1);f=np.ones(N);f[-int(.7*sr):]=np.linspace(1,0,int(.7*sr))
o=np.tanh((v*.95+(m+wet*.35)*duck*.62*f+fx*.75*(1-.25*np.clip(env/.08,0,1)))*1.05);sf.write('mix.wav',np.stack([o,o],1)/max(1,abs(o).max()),sr)
