# lays the wordless vocal hum under the episode 3 sound, lower while the narrator speaks
import numpy as np
from scipy.io import wavfile as wf
from scipy.ndimage import uniform_filter1d as uf, gaussian_filter1d as gf
def WIN(t,spans,f=2.5): return sum(np.clip((t-a)/f+(a<=0),0,1)*np.clip((b-t)/f,0,1) for a,b in spans).clip(0,1)
sr,h=wf.read('../nas/hum.wav');s2,a=wf.read('ep3/full.wav');assert sr==s2;K=sr//100
a=a.astype(float)/(32768 if a.dtype==np.int16 else 1);a=a if a.ndim==2 else np.stack([a,a],1)
e=np.sqrt(uf((h**2).mean(1),int(.12*sr)))
def gap(t,w=1.2): i=int((t-w)*sr);return i+int(e[i:int((t+w)*sr)].argmin())
g0,g1,g2=gap(9.3,.8),gap(17.1),gap(33.2);end=int(174.5*sr);print('gaps',g0/sr,g1/sr,g2/sr,[round(20*np.log10(e[g]+1e-9)) for g in (g0,g1,g2)])
X=int(.12*sr);r=np.linspace(0,1,X)[:,None]
p=h[g0:g2+X].copy();q=h[g1:end].copy();p[-X:]=p[-X:]*(1-r)+q[:X]*r;m=np.vstack([p,q[X:]])
N=len(a);m=np.vstack([m,np.zeros((max(0,N-len(m)),2))])[:N]
nar=np.sqrt(uf((a**2).mean(1),int(.25*sr)))
act=(nar>10**(-34/20)).astype(float);act=(uf(act,int(.9*sr))>.02).astype(float)
d=gf(act[::K],55);d=np.interp(np.arange(N),np.arange(len(d))*K,d)
rms=np.sqrt((h**2).mean());G=10**((-25.5-7.5*d)/20)/rms
t=np.arange(N)/sr;G*=np.clip(t/3,0,1)*np.clip((N/sr-.6-t)/4,0,1);G*=WIN(t,[(0,16.5),(122.5,1e9)]);m*=G[:,None]
print('speech share',round(act.mean(),2),'len',N/sr);wf.write('ep3/hum_bed.wav',sr,m.astype('float32'));wf.write('ep3/full_n.wav',sr,(a+m).astype('float32'))
w=(act>.5);L=lambda x:round(20*np.log10(np.sqrt((x**2).mean())),1);print('speech: sound',L(a[w]),'hum',L(m[w]),'| pauses: sound',L(a[~w]),'hum',L(m[~w]))
