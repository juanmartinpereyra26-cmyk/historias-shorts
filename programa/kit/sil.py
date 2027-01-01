import soundfile as sf,numpy as np,sys
a,sr=sf.read(sys.argv[1]);n=int(.02*sr);r=np.array([np.sqrt((a[i:i+n]**2).mean()) for i in range(0,len(a)-n,n)]);q=r<r.max()*.06;s=None
for i,x in enumerate(list(q)+[False]):
    if x and s is None:s=i
    if not x and s is not None:
        if i-s>=8:print(round(s*.02,2),round(i*.02,2),end=' | ')
        s=None
print()
