# English dub of episode 1 with Kokoro (Apache-2.0): narrator + three youths, timed to the picture
import json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
K='/tmp/claude-0/s/755234249826/scratchpad/kokoro_dl/'
tts=Kokoro(K+'kokoro-v1.0.onnx',K+'voices-v1.0.bin')
VOICE=dict(D=('am_michael',.95),A=('am_puck',1.02),B=('bm_george',1.0),C=('am_fenrir',1.0))
def say(w,text,maxlen=None):
    sid,sp=VOICE[w]
    for _ in range(6):
        x,sr=tts.create(text,voice=sid,speed=sp,lang='en-us');x=np.array(x);nz=np.flatnonzero(np.abs(x)>.01);x=x[max(0,nz[0]-480):nz[-1]+1200];d=len(x)/sr
        if maxlen is None or d<=maxlen or sp>=1.2: break
        sp=min(1.2,sp*max(1.03,d/maxlen))
    return x,sr,sp
N={1:"Treasures of the Quran. A lesson from every story.",2:"Today's story is about the young men in the cave. It is told in Surah Al-Kahf.",
3:"Long ago there was a city. Most of its people forgot the One God and worshipped other things.",4:"But a few young men did not. They believed in their Lord with all their hearts.",
5:"Allah increased their faith and made their hearts strong.",7:"The people of the city did not like these words.",9:"They left the city. A dog went with them.",
10:"Ahead was the mountain, behind them their home. But their hope was in Allah.",11:"At last, they reached the cave.",13:"Allah made them sleep. That sleep lasted for many years.",
14:"When the sun rose, its light leaned away to the right of the cave.",15:"At sunset it passed to the left, while they lay in the open space inside.",
16:"Their dog lay at the entrance with its front paws stretched out.",17:"Winter passed and spring came. Year after year went by. Allah kept them safe.",18:"One day, Allah woke them.",
21:"He came to the city. But a very long time had passed.",22:"And so the people learned about them.",23:"Through this story, Allah showed people that His promise is true and the Last Hour is certain.",
24:"How many were they? People said different things. Allah knows best.",25:"The Quran says they stayed in the cave for three hundred years, and nine more.",
26:"This surah has one more lesson. When we plan something for tomorrow, let us say: If Allah wills.",27:"Remember: whoever truly trusts in Allah never loses hope, even in hard times."}
R={'r0':"So what do we learn from this story?",'r1':"First: true believers hold on to the truth, even when they are few.",'r2':"Second: in hard times, we pray to Allah and ask for His help.",
'r3':"Third: a good friend walks with you towards what is good.",'r4':"Until the next story, God willing!"}
# shots with dialogue. Narrator: (who, start, text). A youth: (who, (from, to), text) = exactly while that mouth moves (stems.npz)
CH="Our Lord is the Lord of the heavens and the earth!"
M={6:[('D',1.0,"They stood and declared:"),('A',(2.58,5.50),CH),('B',(2.60,5.42),CH),('C',(2.62,5.40),CH)],
8:[('D',1.0,"They talked it over."),('A',(2.86,3.76),"To the cave!"),('C',(4.88,6.62),"Our Lord will have mercy."),('D',7.3,"To protect their faith, they chose the cave.")],
12:[('D',1.0,"They prayed to their Lord for mercy and guidance."),('A',(6.98,7.68),"Our Lord,"),('A',(8.12,9.20),"grant us mercy,"),('A',(9.82,11.32),"and guide us rightly.")],
19:[('D',1.0,"One asked:"),('A',(2.04,2.92),"How long was it?"),('D',3.9,"The others said:"),('B',(5.90,8.06),"A day, or part of a day."),('D',8.6,"Then they said:"),('C',(10.48,12.30),"Our Lord knows best.")],
20:[('D',1.0,"They were hungry. One was sent to town with silver coins."),('A',(5.70,6.60),"Bring clean food,"),('A',(7.08,7.96),"and take care.")]}
import subprocess
def fit(w,text,dur):
    sid,sp=VOICE[w]
    for _ in range(5):
        x,sr=tts.create(text,voice=sid,speed=sp,lang='en-us');x=np.array(x);nz=np.flatnonzero(np.abs(x)>.012);x=x[nz[0]:nz[-1]+1];r=len(x)/sr/dur
        if abs(r-1)<.04 or (sp>=1.2 and r>1) or (sp<=.9 and r<1): break
        sp=float(np.clip(sp*r,.9,1.2))
    r=len(x)/sr/dur;sf.write('en1/_t.wav',x,sr,subtype='PCM_16')
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i','en1/_t.wav','-af',f'atempo={np.clip(r,.94,1.12):.4f}','en1/_u.wav'],check=True)
    y,sr=sf.read('en1/_u.wav');print('FIT',w,text,'want',round(dur,2),'got',round(len(y)/sr,2),'speed',round(sp,2),'tempo',round(float(r),2))
    return y,sr
PL=json.load(open('playlist.json'));VS={11:3.35,18:.95};mix={};tracks={k:[] for k in 'ABC'};rep=[];pos={k:0. for k in 'ABCD'}
def put(path,x,sr): sf.write(path,np.clip(x,-1,1),sr,subtype="PCM_16")
for e in PL:
    key,n,(a,b)=e['key'],e['src'],e['cut']
    if key in('rq','r1','r2','r3','rb'):
        name={'rq':'r0','rb':'r4'}.get(key,key);x,sr,sp=say('D',R[name],b-e['at']-.15);put(f'en1/{name}.wav',x,sr);e['nar']=f'en1/{name}.wav';rep.append((key,len(x)/sr,b-e['at'],sp));continue
    if n in M:
        D=[];seg=[];ends=[]
        for w,at,text in M[n]:
            if w=='D':
                x,sr,sp=say(w,text);d=len(x)/sr;f=sum(len(q) for q in D)/sr;D.append(x);seg.append(['D',f,f+d,at,1]);ends.append(('D',at,at+d))
            else:
                x,sr=fit(w,text,at[1]-at[0]);d=len(x)/sr;f=sum(len(q) for q in tracks[w])/sr;tracks[w].append(x);seg.append([w,f,f+d,at[0],.62 if w in 'BC' and n==6 else 1]);ends.append((w,at[0],at[0]+d))
        for w,u,v in ends:
            for w2,u2,v2 in ends:
                if w=='D' and w2!='D' and u<v2 and u2<v: print('OVERLAP shot',n,round(u,2),round(v,2),'with',w2,u2,round(v2,2))
        mix[n]=seg;put(f'en1/n{n:02d}.wav',np.concatenate(D),sr);rep.append((key,max(v for _,_,v in ends),b,1))
    else:
        at=e.get('at') or VS.get(n,1.);x,sr,sp=say('D',N[n],b-at-.15);put(f'en1/n{n:02d}.wav',x,sr);rep.append((key,len(x)/sr,b-at,sp))
for k,v in tracks.items(): put(f'en1/v{k}.wav',np.concatenate(v),sr)
json.dump(mix,open('en1/mix.json','w'));json.dump(PL,open('en1/playlist.json','w'))
for k,d,av,sp in rep:
    if d>av-.05 or sp>1.12: print('CHECK',k,round(d,2),'slot',round(av,2),'speed',round(sp,2))
print('done',len(rep))

# mouth envelopes from the English youths, placed exactly as in the soundtrack (same method as nur_audio.py)
dur={q['n']:q['dur'] for q in json.load(open('nur_shots.json'))};E={}
for n,seg in mix.items():
    st={}
    for w,f,t,at,g in seg:
        if w=='D': continue
        v,sr=sf.read(f'en1/v{w}.wav');v=v[int(f*sr):int(t*sr)];v=v/np.sqrt(np.mean(v[np.abs(v)>np.abs(v).max()*.05]**2))*.13
        z=st.setdefault(w,np.zeros(int(round(dur[n]*sr))));i=int(at*sr);v=v[:len(z)-i];z[i:i+len(v)]+=v
    for w,z in st.items():
        h=int(sr*.02);e=np.sqrt(np.array([np.mean(z[i:i+h]**2) for i in range(0,len(z)-h,h)]));e/=np.percentile(e[e>.01],92);E[f'{n}{w}']=np.convolve(e,[.25,.5,.25],'same')
np.savez('en1/stems.npz',**E)
old=np.load('stems.npz');todo={}
for n in (6,8,12,19,20):
    act=set()
    for d in (old,E):
        for k in [k for k in (old.files if d is old else E) if k.startswith(str(n)) and k[len(str(n)):] in 'ABC']:
            for i in np.flatnonzero(np.asarray(d[k])>.10):
                c=int(round(i*.02*24));act.update(range(c-6,c+8))
    todo[n]=sorted(f for f in act if 0<=f<=int(round(dur[n]*24)))
    print('shot',n,'frames to render',len(todo[n]))
json.dump(todo,open('en1/todo.json','w'))
