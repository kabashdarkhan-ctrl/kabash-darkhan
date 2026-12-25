# episode 4 sound: common intro, narrator and two characters, sea and foley, wordless hum only at the opening and the ending
import json,numpy as np
from scipy.io import wavfile as wf
from scipy.ndimage import uniform_filter1d as uf, gaussian_filter1d as gf
def WIN(t,spans,f=2.5): return sum(np.clip((t-a)/f+(a<=0),0,1)*np.clip((b-t)/f,0,1) for a,b in spans).clip(0,1)
sr,h=wf.read('../nas/hum.wav');h=h.astype(float);s2,a=wf.read('ep_audio2.wav');s3,f=wf.read('ep4/foley.wav');assert sr==s2==s3
a=a[:int(7.75*sr)].astype(float)/32768;a=a if a.ndim==2 else np.stack([a,a],1)
def lvl(x):
    e=np.sqrt(uf(x**2,int(.05*sr)));e=e[e>.012];return np.sqrt((e**2).mean())
# loudness of the narrator in the common intro sets the level of every voice
ref=lvl(a.mean(1))
S=json.load(open('ep4/nur_shots.json'));MIX=json.load(open('ep4/mix.json'))
X={k:wf.read(f'ep4/el/{k}.wav')[1]/32768 for k in('d1','d2','d3','K','S')};X['Q']=wf.read('ep3/nar/full/n222.wav')[1]/32768
G={k:ref/lvl(v)*(1.0 if k in('K','S') else 1.0) for k,v in X.items()}
N=len(a)+len(f);V=np.zeros(N);SP=np.zeros(N);start=len(a)/sr
for s in S:
    for k,p,q,t in MIX[str(s['n'])]:
        x=X[k][int(p*sr):int(q*sr)]*G[k];n=int(.012*sr);x=x.copy();x[:n]*=np.linspace(0,1,n);x[-n:]*=np.linspace(1,0,n)
        i=int((start+t)*sr);V[i:i+len(x)]+=x[:N-i];SP[i:i+len(x)]=1
    start+=s['dur']
END=start
# the sea and the foley dip a little while someone speaks
d=gf(SP[::441],25);d=np.interp(np.arange(N),np.arange(len(d))*441,d)
F=np.concatenate([np.zeros((len(a),2)),f*1.15]);F*=(1-.35*d)[:,None]
Y=F+V[:,None]*(np.arange(N)>=len(a))[:,None];Y[:len(a)]=a
e=np.sqrt(uf((h**2).mean(1),int(.12*sr)));gap=lambda t,w=1.2:int((t-w)*sr)+int(e[int((t-w)*sr):int((t+w)*sr)].argmin())
xf=int(.12*sr);r=np.linspace(0,1,xf)[:,None];p=h[gap(9.3,.8):gap(174.5,1.5)+xf].copy();q=h[gap(17.1):gap(174.5,1.5)].copy();p[-xf:]=p[-xf:]*(1-r)+q[:xf]*r;m=np.vstack([p,q[xf:]]);m=np.vstack([m,m,np.zeros((max(0,N-len(m)),2))])[:N]
t=np.arange(N)/sr
# hum: opening (intro and first shot) and from the last part of the story to the end
T={};c=len(a)/sr
for s in S: T[s['n']]=c;c+=s['dur']
g=10**((-25.5-7.5*np.maximum(d,(t<7.75)))/20)/np.sqrt((h**2).mean())*np.clip(t/3,0,1)*np.clip((N/sr-.5-t)/4,0,1)*WIN(t,[(0,T[403]+1.2),(T[422]-.8,1e9)])
Y=Y+m*g[:,None];Y[-int(.6*sr):]*=np.linspace(1,0,int(.6*sr))[:,None];wf.write('ep4/full_n.wav',sr,Y.astype('float32'));print('mix',N/sr,'peak',np.abs(Y).max(),'hum ends',T[403]+1.2,'returns',T[422]-.8)
