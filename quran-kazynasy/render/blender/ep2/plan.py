# cuts the narration into shots, writes e2_shots.json, MIX for the foley, playlist and mouth stems
import json,numpy as np,shutil
from scipy.io import wavfile as wf
sr=44100;X={k:wf.read(k+'.wav')[1]/32768 for k in('d1','d2','A','B','C')};EN={k:np.convolve(x**2,np.ones(1100)/1100,'same') for k,x in X.items()}
def q(k,t,w=.13):
    if t<=.02: return 0.
    if t>=len(X[k])/sr-.15: return len(X[k])/sr
    a=int((t-w)*sr);b=int((t+w)*sr);return (a+int(np.argmin(EN[k][a:b])))/sr
# shot: list of (source,from,to,gap before), lead, tail
P={102:([('d1',0,6.2,0)],.9,.7),103:([('d1',6.2,12.1,0)],.5,.5),104:([('d1',12.1,19.14,0)],.4,.5),105:([('d1',19.14,24.76,0)],.4,.5),106:([('d1',24.76,30.5,0)],.4,.5),107:([('d1',30.5,36.5,0)],.7,.8),
108:([('d1',36.5,41.14,0)],.4,.4),109:([('A',0,2.52,0),('B',0,5.02,.35)],.6,.8),110:([('d1',41.14,45.86,0)],.6,.9),111:([('d1',45.86,51.0,0),('C',0,2.3,.25),('d1',51.0,53.71,.25)],.4,.4),112:([('d1',53.71,58,0),('C',2.3,4.6,.3)],.4,.6),
113:([('A',2.52,4.54,0)],.7,.6),114:([('d2',0,5.3,0)],.5,.5),115:([('d2',5.3,9.46,0)],.5,1.3),116:([('d2',9.46,14.36,0)],.5,.6),117:([('d2',14.36,18.76,0)],.5,.8),118:([('d2',18.76,23.14,0)],.8,.6),119:([('A',4.54,6.8,0),('B',5.02,6.95,.35)],.5,.7),
120:([('d2',23.14,25.86,0)],.6,.7),121:([('d2',25.86,31.0,0)],.35,.55),122:([('d2',31.0,35.62,0)],.35,.55),123:([('d2',35.62,40.66,0)],.35,.55),124:([('d2',40.66,48.3,0)],.5,1.9)}
SH=[{'n':1,'dur':8.5}];MIX={};PL=[{'key':'1','src':1,'cut':[.75,8.5],'at':2.5833}];E={}
for n,(seg,lead,tail) in P.items():
    t=lead;M=[];D=np.zeros(0)
    for k,a,b,g in seg:
        a,b=q(k,a),q(k,b);t+=g
        if k[0]=='d': f0=len(D)/sr;D=np.concatenate([D,X[k][int(a*sr):int(b*sr)]]);M.append(['D',f0,len(D)/sr,t,1])
        else:
            M.append([k,a,b,t,1]);h=882;v=X[k][int(a*sr):int(b*sr)];e=np.sqrt([np.mean(v[i:i+h]**2) for i in range(0,len(v)-h,h)]);e=np.convolve(e/np.percentile(X_ if (X_:=e[e>.005]).size else e,92),[.25,.5,.25],'same');key=f'{n}{k}';z=E.setdefault(key,np.zeros(1500));i0=int(t/.02);z[i0:i0+len(e)]+=e
        t+=b-a
    dur=np.ceil((t+tail)*12)/12;SH.append({'n':n,'dur':dur});MIX[n]=M;PL.append({'key':str(n),'src':n,'cut':[0,dur]})
    wf.write(f'nar/full/n{n:02d}.wav',sr,((D if len(D) else X['d1'][:sr])*32767).astype('i2'))
shutil.copy('../nar/full/n01.wav','nar/full/');json.dump(SH,open('nur_shots.json','w'));json.dump(MIX,open('nar/full/mix.json','w'));json.dump(PL,open('playlist.json','w'));json.dump({},open('cut.json','w'));np.savez('stems.npz',**E)
for s in SH: print(s['n'],round(s['dur'],2),MIX.get(s['n']))
print('total',sum(s['dur'] for s in SH)-.75)
