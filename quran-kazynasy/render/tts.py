import re,json,glob,numpy as np,soundfile as sf,sherpa_onnx
rows=[]
for l in open('/home/user/kabash-darkhan/quran-kazynasy/02-seriya-01-raskadrovka.md'):
    m=re.match(r'\|\s*(\d+)\s*\|\s*(\d+)\s*\|([^|]*)\|([^|]*)\|([^|]*)\|',l)
    if m: rows.append((int(m[1]),float(m[2]),m[5].strip().strip('«»').rstrip('.').rstrip('»')+'.'))
d=glob.glob('../tts/vits-*')[0]
from piper import PiperVoice,SynthesisConfig
v=PiperVoice.load(d+'/kk_KZ-issai-high.onnx')
cfg=SynthesisConfig(speaker_id=1,length_scale=1.12)
out=[]
for n,sec,text in rows:
    ch=list(v.synthesize(text,syn_config=cfg)); sr=ch[0].sample_rate; gap=np.zeros(int(sr*.35),np.float32); x=np.concatenate([np.concatenate([c.audio_float_array,gap]) for c in ch])
    sf.write(f'n{n:02d}.wav',x,sr)
    dur=max(sec,len(x)/sr+1.8); dur=round(dur*24)/24
    out.append(dict(n=n,dur=dur,voice=len(x)/sr,text=text))
json.dump(out,open('shots.json','w'),ensure_ascii=False)
print(len(out),sum(o['dur'] for o in out),sr,max(o['voice'] for o in out))
for o in out[:3]: print(o['text'])
