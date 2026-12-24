# episode soundtrack without the wind bed: narrator + characters + footsteps, paws, cloth, coins timed from the animation (steps_NN.pkl)
import json,pickle,os,numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile as wf
sr=44100;R=np.random.default_rng(7);CUT={int(k):v for k,v in json.load(open(os.environ.get('CUT','cut.json'))).items()}
def rd(f):
    s,v=wf.read(f);v=v.astype(float);v=v if v.ndim==1 else v[:,0];return np.interp(np.arange(0,len(v),s/sr),np.arange(len(v)),v)
def norm(v): a=np.abs(v);r=np.sqrt(np.mean(v[a>a.max()*.05]**2));return v/r*.13
def bp(x,a,b): return sosfilt(butter(2,[a,b],'band',fs=sr,output='sos'),x)
def lp(x,a): return sosfilt(butter(2,a,'low',fs=sr,output='sos'),x)
def env(n,at,dc): t=np.arange(n)/sr;return np.minimum(1,t/at)*np.exp(-np.maximum(0,t-at)/dc)
def grains(n,dens,lo,hi): x=np.zeros(n);m=R.poisson(dens*n/sr);x[R.integers(0,n,m)]=R.normal(size=m)*R.uniform(.2,1,m);return bp(x,lo,hi)
KIND=os.environ.get('STEP','soft')
def load(k): return [wf.read(f)[1].astype(float)/32768 for f in sorted(glob.glob(f'fs/{k}_*.wav'))]
import glob
GRAVEL=load('gravel');POOL=GRAVEL if KIND=='soft' else load({'sandal':'boots','stone':'tile','earth':'grass'}.get(KIND,'boots'))
# kind: pitch, brightness, attack, toe level, gravel texture, low body, other walkers, level
TUNE=dict(boots=(1,1,1,.42,1,1,1,1),soft=(1,1,1,.42,0,1,1,1),sandal=(1.12,.55,2.2,.60,.35,.5,.35,1.05),stone=(1.05,1.5,.6,.55,.25,.4,.7,.85),earth=(1.5,.7,1.5,.35,.9,.6,.6,1.0))[KIND];_last=[-1]
def take(rate,cut,at,POOL=POOL):
    k=int(R.integers(len(POOL)))
    if k==_last[0]: k=(k+1)%len(POOL)
    _last[0]=k;x=POOL[k];x=np.interp(np.arange(0,len(x),rate),np.arange(len(x)),x);x=np.pad(x,(0,int(.06*sr)));x=lp(lp(x,cut),cut*1.3);x=sosfilt(butter(2,70,'high',fs=sr,output='sos'),x)
    n=int(at*sr);x[:n]*=np.sin(np.linspace(0,1.5708,n))**2;m=int(.05*sr);x[-m:]*=np.linspace(1,0,m);return x/np.sqrt(np.mean(x**2)+1e-12)*.10
def step(surf,soft=1.):
    # a real recorded step: soft heel, quieter roll onto the toes, a low warm body
    P,br,at,toe,gr,low,_o,lv=TUNE;c=dict(sand=2300,stone=2900,cave=2400,rug=1100)[surf]*br;n=int(.42*sr);out=np.zeros(n);h=take(R.uniform(.80,.92)*P,c,.010*at);t=take(R.uniform(.88,1.0)*P,c*.8,.020*at);out[:len(h)]+=h[:n];i=int(R.uniform(.095,.125)*sr);m=min(len(t),n-i);out[i:i+m]+=t[:m]*toe
    if gr:
        x=take(R.uniform(.85,1.),2300*min(1,br*1.2),.015,GRAVEL)*gr*(.30 if surf in('sand','cave') else .12);k=min(n,len(x));out[:k]+=x[:k]
    if KIND=='earth': out=sosfilt(butter(2,110,'high',fs=sr,output='sos'),out);out*=.10/(np.sqrt(np.mean(out[:int(.2*sr)]**2))+1e-9)
    b=int(.12*sr);q=np.arange(b)/sr;out[:b]+=.10*low*np.sin(6.2832*(105*q-160*q*q))*np.hanning(b)
    return out*soft*lv*R.uniform(.88,1.06)
def paw(surf): x=take(R.uniform(1.25,1.45),1700,.008,GRAVEL);return x[:int(.12*sr)]*np.linspace(1,0,min(len(x),int(.12*sr)))
def rustle(d=.38): n=int(d*sr);x=bp(R.normal(size=n),1300,6500)+.7*grains(n,1500,1800,7000);e=np.hanning(n)*(.55+.45*np.interp(np.arange(n),np.linspace(0,n,14),R.uniform(0,1,14)));x=x*e;return x/np.abs(x).max()
def coin(): n=int(.5*sr);t=np.arange(n)/sr;f=R.uniform(.93,1.08);return sum(a*np.sin(6.2832*q*f*t)*np.exp(-t/d) for q,a,d in((3900,.5,.10),(6100,.35,.07),(8700,.22,.05),(11900,.12,.03)))
def chirp(): 
    out=np.zeros(int(.9*sr))
    for k in range(R.integers(2,5)): n=int(.085*sr);f=np.linspace(3200,4600,n)*R.uniform(.92,1.08);j=int(k*.15*sr);out[j:j+n]+=np.sin(2*np.pi*np.cumsum(f)/sr)*np.hanning(n)
    return out
def thud(k=1.):
    n=int(.42*sr);t=np.arange(n)/sr;x=np.sin(6.2832*(62*t-38*t*t))*np.exp(-t/.10)*np.minimum(1,t/.012)+.35*lp(R.normal(size=n),420)*np.exp(-t/.07);return x*k*R.uniform(.85,1.05)
def flap(): n=int(.16*sr);x=lp(R.normal(size=n),1500)*np.hanning(n);return x/np.abs(x).max()
def tick(): n=int(.09*sr);t=np.arange(n)/sr;x=bp(R.normal(size=n),900,4200)*np.exp(-t/.014);return x/np.abs(x).max()
def bell():
    n=int(.8*sr);t=np.arange(n)/sr;f=R.uniform(.97,1.03);return sum(a*np.sin(6.2832*q*f*t)*np.exp(-t/d) for q,a,d in((1180,.6,.16),(1890,.35,.10),(2960,.15,.06)))*np.minimum(1,t/.004)
def chime(i): n=int(1.1*sr);t=np.arange(n)/sr;f=1046*2**((0,2,4,7,9,12,14,16,19,21,24)[i]/12);return np.sin(6.2832*f*t)*np.exp(-t/.28)*np.minimum(1,t/.02)
def drop(): n=int(.12*sr);t=np.arange(n)/sr;f=R.uniform(700,1500)*(1+3.2*t);return np.sin(6.2832*np.cumsum(f)/sr)*np.exp(-t/.022)*np.minimum(1,t/.003)
def creak(d=.55):
    # wood under load: short irregular knocks through a wooden resonance
    n=int(d*sr);x=np.zeros(n);p=0.
    while p<n-1: x[int(p)]=R.uniform(.4,1);p+=sr/(38+34*np.sin(np.pi*p/n)*R.uniform(.85,1.15))
    y=sum(g*bp(x,a,b) for a,b,g in((260,420,1.),(620,880,.8),(1300,1700,.4)));y*=np.hanning(n)**.6;return y/np.abs(y).max()
def crackle(d):
    n=int(d*sr);x=np.zeros(n)
    for i in R.integers(0,n-2000,int(d*7)): m=int(R.uniform(.004,.012)*sr);x[i:i+m]+=R.normal(size=m)*np.linspace(1,0,m)*R.uniform(.2,1)
    return bp(x,900,6000)
CAMEL={208:(.75,.8),210:(.65,.6),240:(.65,.55),218:(.5,.8),225:(.66,.7),242:(.8,.8),226:(.64,.7)}
def room(x,d,wet): n=int(d*sr);h=R.normal(size=n)*np.exp(-np.arange(n)/(d*sr/5));h=lp(h,3200);h/=np.sqrt(np.sum(h**2));return x+wet*fftconvolve(x,h)[:len(x)]
def squeeze(v,mx=.38):
    # shorten long silences inside the narration
    h=int(.02*sr);e=np.sqrt([np.mean(v[i:i+h]**2) for i in range(0,len(v)-h,h)]);q=e<e.max()*.03;keep=np.ones(len(v),bool);i=0
    while i<len(q):
        j=i
        while j<len(q) and q[j]: j+=1
        if (j-i)*.02>mx and i>0 and j<len(q): a=int((i+mx/.04)*h);keep[a:a+(j-i)*h-int(mx*sr)]=False
        i=max(j,i+1)
    if keep.all(): return v
    ed=np.flatnonzero(np.diff(keep.astype(int))<0);out=v[keep].copy();return out
MIX={}
_m=os.environ.get('NAR','')+'/mix.json'
if os.path.exists(_m): MIX={int(k):v for k,v in json.load(open(_m)).items()}
CH={k:norm(rd(f'v{k}.wav')) for k in 'ABK'};SURF={234:'stone',238:'stone'};CAVE={211,231,212,213,234,238,216};VS={}
def pre():
    BED={}
    return BED
tot=[];info=[]
PL=json.load(open('playlist.json'))[1:];SH_={q['n']:q for q in json.load(open('nur_shots.json'))}
for e in PL:
    key,n,(a,b)=e['key'],e['src'],e['cut'];s=SH_[n];N=int(round(max(s['dur'],b)*sr));F=np.zeros((N,2));V=np.zeros(N)
    def put(x,t,g,pan=0.):
        i=int(t*sr)
        if i<0 or i>=N: return
        x=x[:N-i];F[i:i+len(x),0]+=x*g*np.sqrt((1-pan)/2*1.0+.0)*1.41;F[i:i+len(x),1]+=x*g*np.sqrt((1+pan)/2)*1.41
    ns=nr=0
    if os.path.exists(f'steps_{n:02d}.pkl'):
        L,C=pickle.load(open(f'steps_{n:02d}.pkl','rb'));C={round(q[0]*50):q for q in C};A={}
        for r in L: A.setdefault((r[2],r[1]),[]).append(r)
        near={}
        for (kind,k_),rs in A.items():
            if kind=='man' and any(r[3] is not None for r in rs): near[k_]=np.mean([np.linalg.norm(np.array(r[4])-np.array(C[round((r[0]-rs[0][0])*50)][1])) for r in rs])
        LEAD={k_:(1.,.40*TUNE[6],.28*TUNE[6])[min(2,q)] for q,k_ in enumerate(sorted(near,key=near.get))}
        for (kind,_),rs in A.items():
            pv=None;last=-9
            for r in rs:
                t,w,loc=r[0]-rs[0][0],r[3],r[4];cam=C[round(t*50)];d=np.array(loc)-np.array(cam[1]);D=np.linalg.norm(d);pan=float(np.clip(np.dot(d,cam[2])/max(D,.1)*1.1,-.7,.7));g=min(1.,3.6/max(D,1.))**1.35
                if pv is not None and w is not None and pv[0] is not None:
                    q0,q1=pv[0][0],w[0];m=2 if kind=='man' else 4
                    if np.floor(q0*m)!=np.floor(q1*m) and w[1]>.12: put(step(SURF.get(n,'sand')) if kind=='man' else paw(''),t,(.27*LEAD.get(_,.32) if kind=='man' else .045)*g*(.5+.5*w[1]),pan);ns+=1
                if kind=='man' and pv is not None and w is None and pv[1] is not None:
                    sp=np.abs(r[5]-pv[1]).max()*50+abs(r[6]-pv[2])*25
                    if sp>.55 and t-last>.55: put(rustle(R.uniform(.28,.5)),t-.06,.050*g*min(1.6,sp),pan);last=t;nr+=1
                pv=(w,r[5],r[6])
    BI={206:0,223:2,224:4,242:3,225:2,218:2,215:2,236:2,217:2,240:2,211:2,222:2}
    for _ in range(BI.get(n,0)): put(chirp(),R.uniform(.2,max(.3,N/sr-1.2)),.011,R.uniform(-.7,.7))
    if n in CAMEL:
        sp,k=CAMEL[n]
        for t in np.arange(.15,N/sr-.2,.5/sp): put(lp(thud(.6),200),t+R.uniform(-.03,.03),.075*k,R.uniform(-.4,.4));put(step('sand',.6),t+.02,.05*k,R.uniform(-.4,.4))
        for t in np.arange(.4,N/sr-.6,1/sp): put(bell(),t+R.uniform(-.05,.05),.010*k,R.uniform(-.5,.5))
    if n in(204,205,213,231): put(crackle(N/sr),0,.030 if n!=231 else .022)
    if n==207:
        x=bp(R.normal(size=N),900,7000)*.5+grains(N,900,1500,7500);x=x/np.sqrt(np.mean(x**2));q=np.arange(N);x*=np.minimum(1,np.minimum(q,N-q)/(.7*sr));put(x,0,.0085)
        for t in R.uniform(.2,N/sr-.3,26): put(drop(),t,.020,R.uniform(-.7,.7))
    if n==206:
        for t in(3.7,4.5): put(room(np.pad(drop(),(0,sr//2)),.7,.8),t,.085)
    if n==209:
        for t in np.arange(.15,N/sr-.4,1.208): put(creak(),t,.055,-.05);put(rustle(.3),t+.1,.018)
    if n==210:
        for t in(.10,.24,.35): put(coin(),t,.040,-.05)
    if n==211 or n==222: pass
    if n==231: put(creak(1.0),.35,.075);put(thud(2.4),1.60,.36);put(tick(),1.62,.16)
    if n==216: put(tick(),.10,.13);put(creak(1.3),.2,.075)
    if n==238:
        for t in(.30,.38): put(coin(),t,.022,.25)
    if n==213: put(rustle(.5),.5,.09)
    if n==233:
        for t in np.arange(.2,N/sr-.2,.21): put(step('rug',.6),t,.035,R.uniform(-.5,.5))
    if n in(214,215,235):
        x=bp(R.normal(size=N),2200,8000)*(.6+.4*np.sin(np.arange(N)/sr*2.4));x=x/np.abs(x).max()*np.minimum(1,np.minimum(np.arange(N),N-np.arange(N))/(.4*sr));put(x,0,.024)
    if n==239: [put(rustle(.45),t,.022,.2) for t in(1.0,2.6,4.1)]
    if n==219:
        q=np.arange(N)/sr;x=grains(N,2600,1800,8500);x=x/np.sqrt(np.mean(x**2))*np.clip((q-.75)/.4,0,1)*(np.clip((N/sr-q)/.5,0,1) if n==239 else np.minimum(1,(N/sr-q)/.05));
        if n==239: x=grains(N,2600,1800,8500);x=x/np.sqrt(np.mean(x**2))*np.minimum(1,q/.05)*np.clip((N/sr-q)/.6,0,1)
        put(x,0,.016)
    if n in(217,236,237):
        for t in(1.1,3.4): put(rustle(.35),t,.016,-.4)
    if n in(204,203,220,241):
        for t in np.arange(.8,N/sr-.6,2.1): put(rustle(.7),t,.012,.1)
    if n==220: put(rustle(.45),.12,.05)
    if n in(203,221):
        for i in range(11 if n==221 else 6): put(chime(i),.6+i*(.16),.010,(i-5)/8)
    if n in CAVE:
        for j in(0,1): F[:,j]=room(F[:,j],.9,.30)
    _p=e.get('nar') or f"{os.environ.get('NAR','../render')}/n{n:02d}.wav";D=norm(rd(_p if os.path.exists(_p) else f'../render/n{n:02d}.wav'));at0=e.get('at') or VS.get(n,1.)
    mx=MIX
    if n not in mx: D=squeeze(D)
    for w,f,t,at,g in mx.get(n,[('D',0,len(D)/sr,at0,1)]):
        v=(D if w=='D' else CH[w])[int(f*sr):int(t*sr)].copy();k=min(int(.012*sr),len(v)//4);v[:k]*=np.linspace(0,1,k);v[-k:]*=np.linspace(1,0,k);i=int(at*sr);v=v[:N-i];V[i:i+len(v)]+=v*g
    act=np.flatnonzero(np.abs(V)>.01)/sr;dk=np.convolve((np.abs(V)>.01).astype(float)[::441],np.hanning(41)/20,'same');dk=1-.35*np.clip(np.interp(np.arange(N),np.arange(len(dk))*441,dk),0,1)
    X=F*dk[:,None]+V[:,None];i0,i1=int(round(a*sr)),int(round(b*sr));X=X[i0:i1];f=int(.012*sr);X[:f]*=np.linspace(0,1,f)[:,None];X[-f:]*=np.linspace(1,0,f)[:,None]
    tot.append(X);info.append((key,round(b-a,1),'voice',round(act[0]-a,2),round(b-act[-1],2),'steps',ns,'cloth',nr))
X=np.concatenate(tot);X=np.tanh(X*1.1)/1.1;X*=.85/np.abs(X).max();wf.write(os.environ.get('WAV','ep_audio.wav'),sr,(X*32767).astype('i2'))
for q in info: print(*q)
json.dump({q[0]:[q[3],q[4]] for q in info},open('gaps.json','w'))
print('total',len(X)/sr)
