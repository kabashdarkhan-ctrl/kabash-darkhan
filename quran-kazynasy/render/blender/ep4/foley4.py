# episode 4 sound without voices: sea, birds, wood, water, doors, stones, steps. Uses the tools of foley.py
import json,os,sys,pickle,glob,numpy as np
os.chdir('/tmp/claude-0/s/755234249826/scratchpad/film/ep3');exec(open('foley.py').read().split('\nMIX={}')[0]);os.chdir('..')
S_=json.load(open('ep4/nur_shots.json'));R=np.random.default_rng(11);TOT=sum(s['dur'] for s in S_);NN=int(TOT*sr);F=np.zeros((NN+sr,2));T0={};t=0
for s in S_: T0[s['n']]=(t,s['dur']);t+=s['dur']
def put(x,n,t,g,pan=0.):
    a,d=T0[n];i=int((a+t)*sr);j=int((a+d)*sr)
    if i<0 or t>d: return
    x=x[:NN+sr-i];F[i:i+len(x),0]+=x*g*np.sqrt((1-pan)/2)*1.41;F[i:i+len(x),1]+=x*g*np.sqrt((1+pan)/2)*1.41
def splash(k=1.,d=.7): n=int(d*sr);t=np.arange(n)/sr;x=bp(R.normal(size=n),350,2600)*np.exp(-t/(.13*k))*np.minimum(1,t/.012)+.35*bp(R.normal(size=n),1800,5200)*np.exp(-t/.09)*np.minimum(1,t/.02);x/=np.abs(x).max();[x.__setitem__(slice(i,i+int(.12*sr)),x[i:i+int(.12*sr)]+.35*drop()[:max(0,min(int(.12*sr),n-i))]) for i in R.integers(int(.08*sr),n-int(.13*sr),int(5*k)+1)];return x
def flut(d,rate=15):
    n=int(d*sr);x=np.zeros(n+sr)
    for q in np.arange(0,d,1/rate): f=lp(flap(),1100);i=int(q*sr);x[i:i+len(f)]+=f*R.uniform(.6,1)
    x=x[:n];return x*np.hanning(n)**.4
def pour(d=.8): n=int(d*sr);x=bp(R.normal(size=n),500,3200)*np.hanning(n)**.7*(.6+.4*np.interp(np.arange(n),np.linspace(0,n,18),R.uniform(0,1,18)));x/=np.abs(x).max();[x.__setitem__(slice(i,i+int(.12*sr)),x[i:i+int(.12*sr)]+.4*drop()) for i in R.integers(0,n-int(.13*sr),9)];return x
def sailflap(d=1.2): n=int(d*sr);x=lp(R.normal(size=n),700)*np.hanning(n)*(.5+.5*np.sin(np.arange(n)/sr*17+2*np.sin(np.arange(n)/sr*5)));return x/np.abs(x).max()
# ---- the sea: slow separate swells, no constant hiss
SEA={402:.8,404:.55,405:.9,406:.7,408:.8,409:.75,410:.65,430:.6,411:.35,412:.7,417:.7,418:.9,431:.8,419:.6,422:.8,423:.7,424:.85,425:.8,427:.85}
W=np.zeros((NN+sr,2));q=0.
while q<TOT:
    d=R.uniform(4.2,5.8);n=int(d*sr);u=np.arange(n)/n;e=np.where(u<.36,np.sin(u/.36*1.5708)**2.2,np.cos((u-.36)/.64*1.5708)**1.7);x=lp(R.normal(size=n),620);x/=x.std();y=bp(R.normal(size=n),900,3000);y/=y.std();e2=np.clip((u-.22)/.2,0,1)**2*np.clip((1-u)/.62,0,1)**2.2;w=(x*e*.75+y*e2*.33)*R.uniform(.75,1.05);p=R.uniform(-.45,.45);i=int(q*sr);m=min(n,NN+sr-i);W[i:i+m,0]+=(w*np.sqrt((1-p)/2)*1.41)[:m];W[i:i+m,1]+=(w*np.sqrt((1+p)/2)*1.41)[:m];q+=d*R.uniform(.62,.80)
g=np.zeros(NN+sr)
for n_,(a,d) in T0.items(): g[int(a*sr):int((a+d)*sr)]=SEA.get(n_,0)
from scipy.ndimage import uniform_filter1d as uf
g=uf(uf(g,int(.35*sr)),int(.35*sr));F+=W*g[:,None]*.021
# ---- events
for n in(402,427):
    for t in np.arange(.9,T0[n][1]-.8,2.7): put(lp(creak(.9),900),n,t+R.uniform(-.3,.3),.020,R.uniform(-.2,.2))
    put(sailflap(),n,2.2,.030);put(sailflap(),n,6.4,.028)
[put(rustle(.7),403,t,.012,R.uniform(-.5,.5)) for t in(3.1,6.2)]
[put(chirp(),n,t,.012,p) for n,t,p in((403,1.2,.5),(404,1.0,-.4),(404,4.6,.5),(407,2.0,.5),(407,6.1,-.5),(410,2.05,.0),(410,5.35,.0),(430,1.3,-.1),(430,4.5,-.1),(413,.7,.5),(413,2.0,-.5),(420,4.6,.4),(432,5.6,-.3),(421,1.0,.6),(421,3.8,-.6),(433,1.2,.5),(424,.95,-.1),(424,3.2,0),(425,2.2,-.4),(426,1.6,.6),(419,1.2,-.5))]
put(rustle(.4),405,.95,.03);put(rustle(.4),405,1.45,.03);put(flut(.5,18),405,.95,.022);put(splash(1.),405,3.33,.10,.2)
[put(drop(),405,t,.020,.3) for t in(3.9,4.2,4.8,5.6)]
for n in(406,407,408,413,414,416,417,422):
    d=T0[n][1];x=np.zeros(int(d*sr))
    for t in np.arange(.2,d-1.4,1.9): r=rustle(1.35);r=lp(r,3800);i=int((t+R.uniform(0,.4))*sr);m=min(len(r),len(x)-i);x[i:i+m]+=r[:m]
    put(x,n,0,.013 if n in(407,413) else .007)
put(creak(.7),409,.3,.030,.2);[put(rustle(.35),409,t,.026,.35) for t in(.5,1.25,2.0,2.8,3.3)]
put(flut(1.65),410,.05,.034,-.2);put(flut(.8),410,2.75,.034);put(splash(.4,.4),410,3.62,.035);put(drop(),410,3.75,.03);put(flut(1.0),410,3.93,.034);put(drop(),430,6.95,.030)
put(creak(1.3),411,1.0,.060);put(creak(.5),411,2.2,.045);put(thud(1.),411,3.55,.10)
for t in np.arange(1.7,T0[411][1]-.2,.13): put(drop(),411,t+R.uniform(0,.1),.016,R.uniform(-.2,.2))
put(lp(bp(R.normal(size=int(5.6*sr)),500,2400),2200)*np.minimum(1,np.arange(int(5.6*sr))/sr/.8)*np.minimum(1,(5.6-np.arange(int(5.6*sr))/sr)/.4),411,1.9,.020)
for i in(0,1):
    for c in range(0,5):
        t=1.9*(c+.62)-.95*i
        if -.1<t<T0[412][1]-.3: put(pour(.8),412,max(0,t),.045,(-.25,.25)[i])
        t=1.9*(c+.14)-.95*i
        if 0<t<T0[412][1]-.3: put(splash(.5,.45),412,t,.028,(-.25,.25)[i])
for i in range(3): t=.35+1.35*i;put(creak(.75),415,t+1.15,.042,(-.45,0,.45)[i]);put(lp(thud(1.7),260),415,min(t+1.98,T0[415][1]-.12),.24,(-.45,0,.45)[i]);put(tick(),415,min(t+2.0,T0[415][1]-.1),.05,(-.45,0,.45)[i])
for t in np.arange(2.8,7.0,.21): k=np.sin((t-2.8)/4.2*np.pi);put(lp(grains(int(.26*sr),900,220,1500),1300)*np.hanning(int(.26*sr))*6,416,t+R.uniform(0,.1),.028*k,R.uniform(-.4,.4));put(lp(thud(.8),300),416,t+R.uniform(0,.12),.045*k*R.uniform(.4,1),R.uniform(-.4,.4))
for t in(.6,2.6,4.2): put(lp(creak(1.2),500),418,t,.045,-.1)
put(sailflap(1.6),418,1.4,.05,-.1);[put(lp(creak(.5),800),432,t,.016) for t in(1.0,3.1,5.2)];put(crackle(T0[432][1]),432,0,.010)
for j,t in enumerate((.35,1.75,3.15,4.55)): put(lp(thud(.7),500),421,t,.06,(-.4,.4)[j%2]);[put(lp(thud(.35),700),421,t+q,.05,0) for q in(.28,.62)]
for t in np.arange(.4,3.8,.60): put(creak(.35),425,t,.026,-.25);put(rustle(.3),425,t+.05,.022,-.25)
put(sailflap(1.5),425,.9,.045);put(sailflap(1.3),425,2.6,.050);put(flut(1.4),424,3.98,.034,.1)
# ---- steps from the animation
for f in sorted(glob.glob('ep4/steps_4*.pkl')):
    n=int(f[-7:-4]);L,C=pickle.load(open(f,'rb'));C={round(q[0]*50):q for q in C};A={};ns=0
    for r in L: A.setdefault(r[1],[]).append(r)
    for rs in A.values():
        pv=None;last=-9
        for r in rs:
            t=r[0];w=r[3];cam=C[round(t*50)];d=np.array(r[4])-np.array(cam[1]);D=np.linalg.norm(d);pan=float(np.clip(np.dot(d,cam[2])/max(D,.1)*1.1,-.7,.7));g_=min(1.,3.6/max(D,1.))**1.35
            if pv is not None:
                if w is not None and pv[0] is not None and np.floor(pv[0][0]*2)!=np.floor(w[0]*2) and w[1]>.12: put(step('sand'),n,t,.17*g_*(.5+.5*w[1]),pan);ns+=1
                if w is None and pv[1] is not None:
                    sp=np.abs(r[5]-pv[1]).max()*50
                    if sp>.55 and t-last>.55 and n not in(412,): put(rustle(R.uniform(.28,.5)),n,max(0,t-.06),.030*g_*min(1.6,sp),pan);last=t
            pv=(w,r[5],r[6])
    print(n,'steps',ns)
F=F[:NN];F=np.tanh(F*1.1)/1.1;wf.write('ep4/foley.wav',sr,F.astype('float32'));print('len',NN/sr,'rms',20*np.log10(np.sqrt((F**2).mean())),'peak',np.abs(F).max())
