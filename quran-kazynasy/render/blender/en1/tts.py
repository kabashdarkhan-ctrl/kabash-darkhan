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
# shots with dialogue: (who, planned start in shot, text); 'same' = together with the previous one
M={6:[('D',1.0,"They stood firm and declared:"),('A',2.9,"Our Lord is the Lord of the heavens and the earth!"),('B','same',"Our Lord is the Lord of the heavens and the earth!"),('C','same',"Our Lord is the Lord of the heavens and the earth!")],
8:[('D',1.0,"They talked it over."),('A',2.85,"Let us shelter in the cave."),('C',4.75,"Our Lord will show us mercy."),('D',7.3,"To protect their faith, they chose the cave.")],
12:[('D',1.0,"They prayed to their Lord for mercy and guidance."),('A',5.6,"Our Lord, grant us Your mercy, and guide us rightly in our affair.")],
19:[('D',1.0,"One asked:"),('A',1.95,"How long did we sleep?"),('D',3.4,"The others said:"),('B',4.8,"A day, or part of a day."),('D',8.0,"Then they said:"),('C',9.4,"Our Lord knows best.")],
20:[('D',1.0,"They were hungry. They sent one of them to town with silver coins."),('A',5.6,"Bring clean food, and be very careful.")]}
PL=json.load(open('playlist.json'));VS={11:3.35,18:.95};mix={};tracks={k:[] for k in 'ABC'};rep=[];pos={k:0. for k in 'ABCD'}
def put(path,x,sr): sf.write(path,np.clip(x,-1,1),sr,subtype="PCM_16")
for e in PL:
    key,n,(a,b)=e['key'],e['src'],e['cut']
    if key in('rq','r1','r2','r3','rb'):
        name={'rq':'r0','rb':'r4'}.get(key,key);x,sr,sp=say('D',R[name],b-e['at']-.15);put(f'en1/{name}.wav',x,sr);e['nar']=f'en1/{name}.wav';rep.append((key,len(x)/sr,b-e['at'],sp));continue
    if n in M:
        D=[];seg=[];prev=0;last=0
        for w,at,text in M[n]:
            x,sr,sp=say(w,text);d=len(x)/sr
            if at=='same': at=last
            else: at=max(at,prev+.12) if prev else at
            if w=='D': f=sum(len(q) for q in D)/sr;D.append(x);seg.append(['D',f,f+d,at,1])
            else: f=sum(len(q) for q in tracks[w])/sr;tracks[w].append(x);seg.append([w,f,f+d,at,.62 if w in 'BC' and n==6 else 1])
            last=at;prev=max(prev,at+d)
        mix[n]=seg;put(f'en1/n{n:02d}.wav',np.concatenate(D),sr);rep.append((key,prev,b,1))
    else:
        at=e.get('at') or VS.get(n,1.);x,sr,sp=say('D',N[n],b-at-.15);put(f'en1/n{n:02d}.wav',x,sr);rep.append((key,len(x)/sr,b-at,sp))
for k,v in tracks.items(): put(f'en1/v{k}.wav',np.concatenate(v),sr)
json.dump(mix,open('en1/mix.json','w'));json.dump(PL,open('en1/playlist.json','w'))
for k,d,av,sp in rep:
    if d>av-.05 or sp>1.12: print('CHECK',k,round(d,2),'slot',round(av,2),'speed',round(sp,2))
print('done',len(rep))
