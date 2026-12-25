import numpy as np,json,os
from scipy.io import wavfile as wf
os.makedirs('nar/full',exist_ok=True)
def cutpts(w,bs):
    sr,x=wf.read(f'nar/{w}.wav');y=x/32768;e=np.convolve(y**2,np.ones(int(.05*sr))/int(.05*sr),'same');p=np.mean(y**2);c=[0]
    for b in bs: i0=int((b-.4)*sr);i1=int((b+.2)*sr);c.append(i0+int(np.argmin(e[i0:i1])))
    c.append(len(x));print(w,[round(10*np.log10(e[q]/p+1e-9)) for q in c[1:-1]]);return sr,x,c
for w,ns,bs in(('p1',(1,2,3,4,5),(5.8,11.96,19.86,26.02)),('p2',(6,7,8,12,14,15),(6.58,8.92,13.96,18.74,22.74)),('p3',(16,17,18,19,20,21),(4.44,11.64,14.02,25.08,32.6)),('p4',(22,23,24,25,26,27),(2.76,10.92,16.82,22.02,28.52))):
    sr,x,c=cutpts(w,bs)
    for n,a,b in zip(ns,c,c[1:]): wf.write(f'nar/full/n{n:02d}.wav',sr,x[a:b])
    if w=='p2': o6,o8=c[0]/sr,c[2]/sr
    if w=='p3': o19,o20=c[3]/sr,c[4]/sr
import shutil
for n in(9,10,11,13): shutil.copy(f'nar/adi/n{n:02d}.wav','nar/full/')
# word boundaries inside the scenes where the characters speak, moved to the quietest point
def q(n,t,off,w=.14):
    sr,x=wf.read(f'nar/full/n{n:02d}.wav');y=x/32768;e=np.convolve(y**2,np.ones(int(.025*sr))/int(.025*sr),'same');i0=max(0,int((t-off-w)*sr));i1=int((t-off+w)*sr);k=i0+int(np.argmin(e[i0:i1]));print(n,t,'->',round(k/sr+off,2),round(10*np.log10(e[k]/np.mean(y**2)+1e-9)),'dB');return round(k/sr,3)
L=lambda n:len(wf.read(f'nar/full/n{n:02d}.wav')[1])/44100
MIX={6:[('D',0,q(6,1.50,o6),1.0,1),('A',0,3.46,2.55,1),('B',0,3.15,2.56,.62),('C',0,3.35,2.55,.62),('D',q(6,4.6,o6),L(6),6.3,1)],
8:[('D',0,q(8,10.45,o8),1.0,1),('A',3.46,4.98,2.85,1),('C',3.55,5.88,4.75,1),('D',q(8,10.52,o8),L(8),7.5,1)],
12:[('D',0,L(12),1.0,1),('A',5.02,9.96,6.9,1)],
19:[('D',0,q(19,14.9,o19),1.0,1),('A',9.98,11.28,1.95,1),('D',q(19,16.03,o19),q(19,16.98,o19),3.4,1),('D',q(19,16.98,o19),q(19,18.0,o19),4.6,1),('B',3.25,5.84,5.7,1),('D',q(19,20.43,o19),q(19,21.22,o19),8.45,1),('D',q(19,21.22,o19),q(19,22.08,o19),9.35,1),('C',5.88,8.0,10.45,1),('D',q(19,24.19,o19),L(19),12.85,1)],
20:[('D',0,q(20,29.2,o20),1.0,1),('A',11.27,13.84,5.6,1)]}
json.dump(MIX,open('nar/full/mix.json','w'))
