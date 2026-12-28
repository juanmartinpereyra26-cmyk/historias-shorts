import soundfile as sf,numpy as np,glob
def st(f):
    a,sr=sf.read(f);a=a if a.ndim==1 else a[:,0];n=int(.04*sr);F=[];E=[]
    for i in range(0,len(a)-n,n//2):
        x=a[i:i+n]*np.hanning(n);e=np.sqrt((x**2).mean());E.append(e)
        if e<.02:continue
        c=np.correlate(x,x,'full')[n-1:];lo,hi=int(sr/300),int(sr/60);k=lo+np.argmax(c[lo:hi])
        if c[k]>.45*c[0]:F.append(sr/k)
    F=np.array(F);X=np.abs(np.fft.rfft(a[:sr*20]));fr=np.fft.rfftfreq(len(a[:sr*20]),1/sr);cen=(X**2*fr).sum()/(X**2).sum()
    return f'{len(a)/sr:5.1f}s f0 med {np.median(F):.0f} p10 {np.percentile(F,10):.0f} p90 {np.percentile(F,90):.0f} centroide {cen:.0f} rms {np.sqrt((a**2).mean()):.3f}'
