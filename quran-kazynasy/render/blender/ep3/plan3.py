# cuts the narration into shots, writes nur_shots.json, mix.json and mouth stems
import json,numpy as np
from scipy.io import wavfile as wf
sr=44100;X={k:wf.read(k+'.wav')[1]/32768 for k in('d1','d2','d3','K','A','B')};EN={k:np.convolve(x**2,np.ones(1100)/1100,'same') for k,x in X.items()}
def q(k,t,w=.13):
    if t<=.02: return 0.
    if t>=len(X[k])/sr-.15: return len(X[k])/sr
    a=int((t-w)*sr);b=int((t+w)*sr);return (a+int(np.argmin(EN[k][a:b])))/sr
o=lambda k,a,b,l=.25,t=.10:([(k,a,b,0)],l,t)
P=[(202,o('d1',0,5.80,.9,.3)),(203,o('d1',5.80,12.28,.4,.3)),(204,o('d1',12.28,18.28)),(205,o('d1',18.28,23.56)),(206,o('d1',23.56,27.64,.3,.7)),(207,o('d1',27.64,35.08,.3,.4)),(208,([('d1',35.08,38.28,0),('K',0,2.16,.1)],.4,.35)),(209,o('d1',38.28,42.44,.25,.2)),(210,o('d1',42.44,45.78,.3,.05)),(240,o('d1',45.78,48.28,.1,.5)),(211,o('d1',48.28,51.53,.4,.05)),(231,o('d1',51.53,60,.1,.7)),
(212,o('d2',0,4.92,.4,.3)),(213,o('d2',4.92,7.64,.3,.1)),(233,o('d2',7.64,11.40,.2,.3)),(214,o('d2',11.40,15.24,.2,.05)),(234,o('d2',15.24,17.29,.15,.3)),(215,o('d2',17.29,19.56,.3,.1)),(235,o('d2',19.56,21.54,.25,.2)),(236,o('d2',21.54,24.44,.2,.1)),(237,o('d2',24.44,27.54,.2,.3)),(216,o('d2',27.54,29.72,.3,.05)),(238,o('d2',29.72,32.58,.1,.3)),(217,([('B',0,3.2,0),('A',0,2.56,.2)],.35,.4)),(218,o('d2',32.58,38.60,.3,.2)),(219,o('d2',38.60,42.10,.3,.05)),(239,o('d2',42.10,60,.1,.5)),
(220,o('d3',0,2.58,.35,.05)),(241,o('d3',2.58,7.21,.1,.3)),(242,o('d3',7.21,12.92,.15,.3)),(221,o('d3',12.92,18.04,.3,.6)),(222,o('d3',18.04,20.50,.5,.5)),(223,o('d3',20.50,24.92,.3,.3)),(224,o('d3',24.92,29.38,.3,.3)),(225,o('d3',29.38,34.10,.3,.3)),(226,o('d3',34.10,60,.4,1.9))]
SH=[];MIX={};E={}
for n,(seg,lead,tail) in P:
    t=lead;M=[];D=np.zeros(0)
    for k,a,b,g in seg:
        a,b=q(k,a),q(k,b);t+=g
        if k[0]=='d': f0=len(D)/sr;D=np.concatenate([D,X[k][int(a*sr):int(b*sr)]]);M.append(['D',f0,len(D)/sr,t,1])
        else:
            M.append([k,a,b,t,1]);h=882;v=X[k][int(a*sr):int(b*sr)];e=np.sqrt([np.mean(v[i:i+h]**2) for i in range(0,len(v)-h,h)]);e=np.convolve(e/np.percentile(e[e>.005],92),[.25,.5,.25],'same');z=E.setdefault(f'{n}{k}',np.zeros(1500));i0=int(t/.02);z[i0:i0+len(e)]+=e
        t+=b-a
    dur=float(np.ceil((t+tail)*12)/12);SH.append({'n':n,'dur':dur});MIX[n]=M
    wf.write(f'nar/full/n{n}.wav',sr,((D if len(D) else X['d1'][:sr])*32767).astype('i2'))
json.dump(SH,open('nur_shots.json','w'));json.dump(MIX,open('nar/full/mix.json','w'));np.savez('stems.npz',**E)
print([(s['n'],round(s['dur'],2)) for s in SH],'total',sum(s['dur'] for s in SH)+7.75)
