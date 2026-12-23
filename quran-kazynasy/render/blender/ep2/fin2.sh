# episode 2: encode the shots, join with the reusable intro, add sound and checks
cd /tmp/claude-0/s/755234249826/scratchpad/film; mkdir -p v3; D(){ python3 -c "import json;print([s['dur'] for s in json.load(open('ep2w/nur_shots.json')) if s['n']==$1][0])"; }
export -f D
printf '%s\n' ${SHOTS:-$(seq 102 124)} | xargs -P 2 -I{} bash -c 'd=$(D {}); c=-; case {} in 102) c=e2tb;; 120) c=e2tq;; 121) c=e2t1;; 122) c=e2t2;; 123) c=e2t3;; esac; x=""; [ {} = 124 ] && x=",fade=out:st=9.2:d=0.8"; bash enc2.sh e2_{} e{} 12 0 $d $c "$x"'
{ echo "file 'c01.mp4'"; for s in $(seq 102 124); do echo "file 'e2_$s.mp4'"; done; } > v3/list2.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i v3/list2.txt -c copy v3/v_e2.mp4
../bv/bin/python - <<'P'
import numpy as np
from scipy.io import wavfile as wf
sr,a=wf.read('ep_audio2.wav');s2,b=wf.read('ep2w/ep2.wav');assert sr==s2
wf.write('ep2w/full.wav',sr,np.concatenate([a[:int(7.75*sr)],b]))
P
O=/home/user/kabash-darkhan/quran-kazynasy/output; T=$(ffprobe -v error -select_streams v:0 -show_entries stream=duration -of csv=p=0 v3/v_e2.mp4)
ffmpeg -y -loglevel error -i v3/v_e2.mp4 -i ep2w/full.wav -c:v copy -af "volume=-1.4dB,alimiter=limit=0.8:level=0,afade=t=out:st=$(python3 -c "print($T-.6)"):d=0.5" -ar 48000 -c:a aac -b:a 192k -movflags +faststart $O/yt-2.mp4
ffprobe -v error -show_entries stream=codec_name,duration -of csv=p=0 $O/yt-2.mp4; ls -la $O/yt-2.mp4
