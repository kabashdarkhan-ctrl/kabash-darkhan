# episode 1 soundtrack: ambience + narrator + one voice per character; also writes stems.npz for lip sync
import json,numpy as np,re
from scipy.io import wavfile as wf
def rd(f): sr,v=wf.read(f);v=v.astype(float);v=v if v.ndim==1 else v[:,0];return v
src=open('../render/audio.py').read();src=src[:src.index('birds=')].replace("import json,numpy as np,soundfile as sf","import json,numpy as np").replace("open('shots.json')","open('nur_shots.json')")
exec(src)
def norm(v): a=np.abs(v);r=np.sqrt(np.mean(v[a>a.max()*.05]**2));return v/r*.13
CH={k:norm(rd(f'v{k}.wav')) for k in 'ABC'}
# shot: (source, from, to, start in shot, gain); D = narrator
MIX={6:[('D',0,1.38,1.0,1),('A',0,3.46,2.55,1),('B',0,3.15,2.56,.62),('C',0,3.35,2.55,.62),('D',4.76,6.45,6.3,1)],
 8:[('D',0,1.6,1.0,1),('A',3.46,4.98,2.85,1),('C',3.55,5.88,4.75,1),('D',1.72,5.1,7.5,1)],
 12:[('D',0,5.15,1.0,1),('A',5.02,9.96,6.9,1)],
 19:[('D',0,.8,1.0,1),('A',9.98,11.28,1.95,1),('D',2.16,3.08,3.4,1),('D',3.28,4.36,4.6,1),('B',3.25,5.84,5.7,1),('D',7.28,8.08,8.45,1),('D',8.2,9.16,9.35,1),('C',5.88,8.0,10.45,1),('D',11.43,11.95,12.85,1)],
 20:[('D',0,4.3,1.0,1),('A',11.27,13.84,5.6,1)]}
birds={1,3,4,10,14,21,26};nightS={15,24,27};fireS={8,12,13,19,25};out=[];st={}
for s in shots:
    n=s['n'];N=int(round(s['dur']*sr));a=wind(N)*.035
    if n in birds:a+=chirps(N,2.5,3200,4600,.09)*.035
    if n in nightS:a+=chirps(N,.9,4100,4150,.05)*.018
    if n in fireS:a+=crackle(N)*.03
    a*=np.minimum(1,np.minimum(np.arange(N),N-np.arange(N))/(sr*.6));D=norm(rd(f'../render/n{n:02d}.wav'))
    for w,f,t,at,g in MIX.get(n,[('D',0,len(D)/sr,4. if n==2 else 1.,1)]):
        v=(D if w=='D' else CH[w])[int(f*sr):int(t*sr)].copy();k=min(int(.015*sr),len(v)//4);v[:k]*=np.linspace(0,1,k);v[-k:]*=np.linspace(1,0,k);i=min(int(at*sr),max(0,N-len(v)-int(.2*sr)));v=v[:N-i]
        a[i:i+len(v)]+=v*g
        if w!='D': z=st.setdefault(f'{n}{w}',np.zeros(N));z[i:i+len(v)]+=v
    out.append(a)
x=np.concatenate(out);pk=np.abs(x).max();x=np.tanh(x*1.15)/1.15 if pk>.8 else x;x*=.84/np.abs(x).max();wf.write('nur_audio.wav',sr,(x*32767).astype('i2'))
h=int(sr*.02);E={}
for k,v in st.items():
    e=np.sqrt(np.array([np.mean(v[i:i+h]**2) for i in range(0,len(v)-h,h)]));e/=np.percentile(e[e>.01],92);E[k]=np.convolve(e,[.25,.5,.25],'same')
np.savez('stems.npz',**E);print(len(x)/sr,{k:round(len(v)*.02,1) for k,v in E.items()})
