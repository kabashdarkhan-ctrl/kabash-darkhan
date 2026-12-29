# episode 3: encode the shots, join with the reusable intro, add sound and checks
cd /tmp/claude-0/s/755234249826/scratchpad/film; mkdir -p v3; D(){ python3 -c "import json;print([s['dur'] for s in json.load(open('ep3/nur_shots.json')) if s['n']==$1][0])"; }
export -f D
ORD=$(python3 -c "import json;print(*[s['n'] for s in json.load(open('ep3/nur_shots.json'))])")
printf '%s\n' ${SHOTS:-$ORD} | xargs -P 2 -I{} bash -c 'd=$(D {}); c=-; case {} in 202) c=e3tb;; 222) c=e3tq;; 223) c=e3t1;; 224) c=e3t2;; 225) c=e3t3;; esac; x=""; [ {} = 226 ] && x=",fade=out:st=7.8:d=0.75"; bash enc2.sh e3_{} f{} 12 0 $d $c "$x"'
{ echo "file 'c01.mp4'"; for s in $ORD; do echo "file 'e3_$s.mp4'"; done; } > v3/list3.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i v3/list3.txt -c copy v3/v_e3.mp4
../bv/bin/python - <<'P'
import numpy as np
from scipy.io import wavfile as wf
sr,a=wf.read('ep_audio2.wav');s2,b=wf.read('ep3/ep3.wav');assert sr==s2
wf.write('ep3/full.wav',sr,np.concatenate([a[:int(7.75*sr)],b]))
P
O=/home/user/kabash-darkhan/quran-kazynasy/output; T=$(ffprobe -v error -select_streams v:0 -show_entries stream=duration -of csv=p=0 v3/v_e3.mp4)
ffmpeg -y -loglevel error -i v3/v_e3.mp4 -i ep3/full.wav -c:v copy -af "volume=-1.4dB,alimiter=limit=0.8:level=0,afade=t=out:st=$(python3 -c "print($T-.6)"):d=0.5" -ar 48000 -c:a aac -b:a 192k -movflags +faststart $O/yt-3.mp4
ffprobe -v error -show_entries stream=codec_name,duration -of csv=p=0 $O/yt-3.mp4; ls -la $O/yt-3.mp4

