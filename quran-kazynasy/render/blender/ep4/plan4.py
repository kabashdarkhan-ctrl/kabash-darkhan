# cuts the episode 4 voices into shots; keeps a finished shot's length when the voice fits it
import json,os,shutil,sys,numpy as np
from scipy.io import wavfile as wf
os.chdir(os.path.dirname(os.path.abspath(__file__)))
sr=44100;X={k:wf.read('el/'+k+'.wav')[1]/32768 for k in('d1','d2','d3','K','S')}
s2,q3=wf.read('../ep3/nar/full/n222.wav');assert s2==sr;X['Q']=q3/32768
EN={k:np.convolve(x**2,np.ones(1100)/1100,'same') for k,x in X.items()}
def q(k,t,w=.09):
    n=len(X[k])/sr
    if t<=.02: return 0.
    if t>=n-.12: return n
    a=int((t-w)*sr);b=int((t+w)*sr);return (a+int(np.argmin(EN[k][a:b])))/sr
# shot: (pieces (key,from,to,gap before), lead)
P={402:([('d1',0,8.72,0)],.7),403:([('d1',8.72,17.48,0)],.4),404:([('d1',17.48,24.16,0)],.4),405:([('d1',24.16,31.30,0)],.4),406:([('d1',31.30,38.02,0)],.35),407:([('d1',38.02,45.14,0)],.35),408:([('d1',45.14,99,0)],.3),
409:([('K',0,2.76,0)],.55),410:([('d2',0,4.90,0)],.4),430:([('d2',4.90,12.26,0)],.3),411:([('d2',12.26,18.76,0)],.6),412:([('S',0,2.36,0),('K',2.76,5.00,.45)],.45),413:([('d2',18.76,25.78,0)],.5),414:([('d2',25.78,29.96,0)],.35),415:([('d2',29.96,34.10,0)],.45),416:([('d2',34.10,42.18,0)],.45),417:([('d2',42.18,47.38,0)],.45),
418:([('d2',47.38,50.28,0)],.6),431:([('d2',50.28,99,0)],.3),419:([('S',2.36,99,0),('K',5.00,99,.45)],.4),420:([('d3',0,7.30,0)],.45),432:([('d3',7.30,12.82,0)],.2),421:([('d3',12.82,16.68,0)],.6),433:([('d3',16.68,22.66,0)],.2),422:([('d3',22.66,33.20,0)],.5),
423:([('Q',0,99,0)],.6),424:([('d3',33.20,38.04,0)],.45),425:([('d3',38.04,43.54,0)],.45),426:([('d3',43.54,48.17,0)],.4),427:([('d3',48.17,99,0)],.4)}
S=json.load(open('nur_shots.json'))
if not os.path.exists('nur_shots.silent.json'): shutil.copy('nur_shots.json','nur_shots.silent.json')
old={s['n']:s['dur'] for s in json.load(open('nur_shots.silent.json'))}
MIX={};E={};rep=[]
for s in S:
    n=s['n'];seg,lead=P[n];t=lead;M=[]
    for k,a,b,g in seg:
        a,b=q(k,a),q(k,min(b,len(X[k])/sr));t+=g;M.append([k,a,b,t])
        if k in('K','S'):
            h=882;v=X[k][int(a*sr):int(b*sr)];e=np.sqrt([np.mean(v[i:i+h]**2) for i in range(0,len(v)-h,h)]);e=np.convolve(e/np.percentile(e[e>.005],92),[.25,.5,.25],'same');z=E.setdefault(f"{n}{'U' if k=='S' else 'K'}",np.zeros(1500));i0=int(t/.02);z[i0:i0+len(e)]+=e
        t+=b-a
    o=old[n];tail=o-t
    need=(1.8 if n==427 else .15)
    # keep the rendered length if the voice fits without a long pause
    dur=o if need<=tail<=(3.6 if n==427 else 1.9) else float(np.ceil((t+(1.9 if n==427 else .55))*12)/12)
    s['dur']=dur;MIX[n]=M;rep.append((n,round(t,2),round(o,2),round(dur,2)))
json.dump(S,open('nur_shots.json','w'));json.dump(MIX,open('mix.json','w'));np.savez('stems.npz',**E)
for r in rep: print(*r,'' if r[2]==r[3] else 'CHANGED')
print('total',7.75+sum(s['dur'] for s in S),'rerender frames',sum(round(r[3]*12) for r in rep if r[2]!=r[3] or r[0] in(409,412,419)))
