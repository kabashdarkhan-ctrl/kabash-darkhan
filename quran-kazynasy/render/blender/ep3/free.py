import re,sys,glob,numpy as np,soundfile as sf
from piper import PiperVoice,SynthesisConfig
S='/tmp/claude-0/s/755234249826/scratchpad/';sp=int(sys.argv[1]);out=sys.argv[2]
v=PiperVoice.load(glob.glob(S+'tts/vits-*/*.onnx')[0])
t=open('/home/user/kabash-darkhan/quran-kazynasy/04-seriya-03-raskadrovka.md').read().split('## Мәтін')[1]
SP={'Д':(sp,1.08,1),'К':(1-sp,.98,1),'Б':(4,1.0,1.16),'Ә':(1-sp,1.08,.93)}
sr=22050;X=[];pos=0
for l in t.splitlines():
    m=re.match(r'- (2\d\d) ([ДКБӘ]:.*)',l)
    if not m: continue
    s=re.sub(r'\[.*?\]|\(\d[\d, -]*\)','',m[2])
    P=re.split(r'([ДКБӘ]):',s)[1:]
    for who,x in zip(P[::2],P[1::2]):
        k,ls,pt=SP[who]
        for q in re.split(r'(?<=[.!?])\s+',x.replace('«','').replace('»','').strip()):
            if not re.search(r'\w',q): continue
            a=np.concatenate([c.audio_float_array for c in v.synthesize(q,syn_config=SynthesisConfig(speaker_id=k,length_scale=ls*pt,noise_scale=.55,noise_w_scale=.7))])
            if pt!=1: a=np.interp(np.arange(0,len(a)-1,pt),np.arange(len(a)),a)
            i=np.where(abs(a)>.012)[0];a=a[max(0,i[0]-900):i[-1]+1800]
            print(m[1],who,round(pos,2),round(len(a)/sr,2),q);X+=[a,np.zeros(int(.28*sr))];pos+=len(a)/sr+.28
    X.append(np.zeros(int(.35*sr)));pos+=.35
sf.write(out,np.concatenate(X),sr);print('TOTAL',pos)
