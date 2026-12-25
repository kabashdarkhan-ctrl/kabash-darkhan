import json,numpy as np,soundfile as sf
shots=json.load(open('shots.json')); sr=22050; rng=np.random.default_rng(1)
def lowpass(x,n): c=np.cumsum(np.insert(x,0,np.zeros(n))); return (c[n:]-c[:-n])/n
def wind(N):
    w=lowpass(rng.standard_normal(N),40); t=np.arange(N)/sr
    return w/np.abs(w).max()*(0.6+0.4*np.sin(2*np.pi*t*0.11))
def chirps(N,every,f0,f1,dur):
    x=np.zeros(N); i=int(rng.uniform(.2,1)*sr)
    while i<N-sr:
        for k in range(rng.integers(2,5)):
            n=int(dur*sr); t=np.arange(n)/sr; f=np.linspace(f0,f1,n)*rng.uniform(.9,1.1)
            j=i+int(k*dur*1.6*sr); x[j:j+n]+=np.sin(2*np.pi*np.cumsum(f)/sr)*np.hanning(n)
        i+=int(rng.uniform(.6,1.4)*every*sr)
    return x
def crackle(N):
    x=np.zeros(N)
    for i in rng.integers(0,N-200,int(N/sr*7)): x[i:i+120]+=rng.standard_normal(120)*np.exp(-np.arange(120)/22)*rng.uniform(.2,1)
    return x
birds={1,3,4,10,14,21,26}; night={15,24,27}; fire={8,12,13,19,25}
out=[]
for s in shots:
    n=s['n']; N=int(round(s['dur']*sr)); a=wind(N)*0.035
    if n in birds: a+=chirps(N,2.5,3200,4600,.09)*0.035
    if n in night: a+=chirps(N,.9,4100,4150,.05)*0.018
    if n in fire: a+=crackle(N)*0.03
    fade=np.minimum(1,np.minimum(np.arange(N),N-np.arange(N))/(sr*.6)); a*=fade
    v,_=sf.read(f'n{n:02d}.wav'); v=v/np.abs(v).max()*0.8
    lead=int((4.0 if n==2 else 1.0)*sr); lead=min(lead,max(0,N-len(v)-int(.3*sr)))
    a[lead:lead+len(v)]+=v[:N-lead]
    out.append(a)
sf.write('audio.wav',np.concatenate(out),sr)
print(sum(map(len,out))/sr)
