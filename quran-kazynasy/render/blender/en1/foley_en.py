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
src=open('nur_audio.py').read();exec(src[src.index('MIX={'):src.rindex('birds={')])
_m=os.environ.get('NAR','')+'/mix.json'
if os.path.exists(_m): MIX={int(k):v for k,v in json.load(open(_m)).items()}
CH={k:norm(rd(os.environ.get('NAR','.')+f'/v{k}.wav')) for k in 'ABC'};SURF={3:'stone',4:'stone',5:'stone',6:'stone',7:'stone',8:'rug',9:'sand',10:'sand',11:'cave',21:'stone',22:'stone'};CAVE={11,12,13,14,15,16,18,19,20};VS={11:3.35,18:.95}
def pre():
    BED={}
    return BED
tot=[];info=[]
PL=json.load(open(os.environ.get('PLAY','playlist.json')));SH_={q['n']:q for q in json.load(open('nur_shots.json'))}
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
    if n==18:
        for i in range(3): put(rustle(.9),.7+i*.65+.35,.10,(-.5,0,.5)[i]);put(rustle(.7),.7+i*.65+1.0,.09,(-.5,0,.5)[i])
    if n==15: put(rustle(1.1),3.1,.09,-.45);put(rustle(.7),4.0,.06,-.45)
    if n==20:
        for i in range(4): put(coin(),9.45+i*.12,.050,.1)
        for q in(2.7,3.0): put(coin(),q,.028,-.2)
    if key=='1':
        for i in range(3): put(rustle(.75),a+.30+i*.52,.075,.15-.15*i)
    if n in(8,12,13,18,19,20):
        k=int(N/sr*5);
        for t in R.uniform(0,N/sr,k): m=int(.02*sr);x=bp(R.normal(size=m),900,7000)*env(m,.0008,.004);put(x/np.abs(x).max(),t,.030*R.uniform(.2,1),.1)
    if n in(2,3,4,10,14,21,26) and key[0]!='r':
        for t in np.arange(1.2,N/sr,3.4): put(chirp(),t+R.uniform(0,1.2),.013,R.uniform(-.6,.6))
    if n==23:
        for t in R.uniform(.8,8.5,9): put(rustle(R.uniform(.3,.6)),t,.022,R.uniform(-.7,.7))
    if n==25: x=bp(R.normal(size=N),2500,9000)*(.7+.3*np.sin(np.arange(N)/sr*5));put(x/np.abs(x).max(),0,.012)
    if n in CAVE:
        for j in(0,1): F[:,j]=room(F[:,j],.9,.30)
    _p=e.get('nar') or f"{os.environ.get('NAR','../render')}/n{n:02d}.wav";D=norm(rd(_p if os.path.exists(_p) else f'../render/n{n:02d}.wav'));at0=e.get('at') or VS.get(n,1.)
    mx=MIX if key[0]!='r' else {}
    if n not in mx: D=squeeze(D)
    for w,f,t,at,g in mx.get(n,[('D',0,len(D)/sr,at0,1)]):
        v=(D if w=='D' else CH[w])[int(f*sr):int(t*sr)].copy();k=min(int(.012*sr),len(v)//4);v[:k]*=np.linspace(0,1,k);v[-k:]*=np.linspace(1,0,k);i=int(at*sr);v=v[:N-i];V[i:i+len(v)]+=v*g
    act=np.flatnonzero(np.abs(V)>.01)/sr;dk=np.convolve((np.abs(V)>.01).astype(float)[::441],np.hanning(41)/20,'same');dk=1-.35*np.clip(np.interp(np.arange(N),np.arange(len(dk))*441,dk),0,1)
    X=F*dk[:,None]+V[:,None];i0,i1=int(round(a*sr)),int(round(b*sr));X=X[i0:i1];f=int(.012*sr);X[:f]*=np.linspace(0,1,f)[:,None];X[-f:]*=np.linspace(1,0,f)[:,None]
    tot.append(X);info.append((key,round(b-a,1),'voice',round(act[0]-a,2),round(b-act[-1],2),'steps',ns,'cloth',nr))
X=np.concatenate(tot);X=np.tanh(X*1.1)/1.1;X*=.85/np.abs(X).max();wf.write(os.environ.get('WAV','ep_audio.wav'),sr,(X*32767).astype('i2'))
for q in info: print(*q)
json.dump({q[0]:[q[3],q[4]] for q in info},open('en1/gaps.json','w'))
print('total',len(X)/sr)
