import numpy as np
from scipy.io import wavfile as wf
from scipy.ndimage import uniform_filter1d as uf
def WIN(t,spans,f=2.5): return sum(np.clip((t-a)/f+(a<=0),0,1)*np.clip((b-t)/f,0,1) for a,b in spans).clip(0,1)
sr,h=wf.read('../nas/hum.wav');h=h.astype(float);s2,a=wf.read('ep_audio2.wav');s3,f=wf.read('ep4/foley.wav');assert sr==s2==s3
a=a[:int(7.75*sr)].astype(float)/32768;a=a if a.ndim==2 else np.stack([a,a],1);X=np.concatenate([a,f*1.25]);N=len(X)
e=np.sqrt(uf((h**2).mean(1),int(.12*sr)));gap=lambda t,w=1.2:int((t-w)*sr)+int(e[int((t-w)*sr):int((t+w)*sr)].argmin())
# two passes of the hum joined at breaths
xf=int(.12*sr);r=np.linspace(0,1,xf)[:,None];p=h[gap(9.3,.8):gap(174.5,1.5)+xf].copy();q=h[gap(17.1):gap(174.5,1.5)].copy();p[-xf:]=p[-xf:]*(1-r)+q[:xf]*r;m=np.vstack([p,q[xf:]]);m=np.vstack([m,np.zeros((max(0,N-len(m)),2))])[:N]
t=np.arange(N)/sr;g=10**(-26/20)/np.sqrt((h**2).mean())*(1-.45*np.clip((7.75-t)/1.,0,1))*np.clip(t/3,0,1)*np.clip((N/sr-.5-t)/4,0,1);g*=WIN(t,[(0,20.5),(175.0,1e9)]);Y=X+m*g[:,None];Y[-int(.6*sr):]*=np.linspace(1,0,int(.6*sr))[:,None];wf.write('ep4/full_n.wav',sr,Y.astype('float32'));print('mix',N/sr,'peak',np.abs(Y).max())
