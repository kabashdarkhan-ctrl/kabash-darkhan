cd .
while [ $(ls nend 2>/dev/null | grep -cE '^[0-9]{4}\.png') -lt 115 ]; do sleep 5; pgrep -f "queue_end.sh|intro.py 2 part|ending.py 24 part" >/dev/null || break; done; sleep 3
echo frames $(ls nintro|grep -cE '^[0-9]{4}\.png') $(ls nend|grep -cE '^[0-9]{4}\.png')
bash enc2.sh c01 nintro 24 0 7.75 ta ",fade=in:0:12" & bash enc2.sh rq nend 12 0 3.6667 trq & wait
bash enc2.sh rb nend 12 4.75 9.5 - ",fade=out:st=4.05:d=0.7"
python3 - <<'P'
import json,os
L=[]
for p in json.load(open('playlist.json')):
    k=p['key'];f=f'c{int(k):02d}' if k.isdigit() else k;L.append(f"file '../{'v3' if os.path.exists(f'v3/{f}.mp4') else 'v2'}/{f}.mp4'")
open('v3/list.txt','w').write('\n'.join(L))
P
ffmpeg -y -loglevel error -f concat -safe 0 -i v3/list.txt -c copy v3/v.mp4
O=../../output
ffmpeg -y -loglevel error -i v3/v.mp4 -i ep_audio2.wav -i $O/1-seriya-oblojka.jpg -map 0:v -map 1:a -map 2 -c:v copy -disposition:v:1 attached_pic -af volume=-1.2dB,alimiter=limit=0.8:level=0,afade=t=out:st=208.3:d=0.5 -ar 48000 -c:a aac -b:a 192k -movflags +faststart $O/1-seriya-tolyq.mp4
ffprobe -v error -show_entries stream=codec_name,duration -of csv=p=0 $O/1-seriya-tolyq.mp4; ls -la $O/1-seriya-tolyq.mp4
ffmpeg -hide_banner -i $O/1-seriya-tolyq.mp4 -map 0:v:0 -vf scale=480:-1,freezedetect=n=0.0004:d=1.2,blackdetect=d=.3 -f null - 2>&1 | grep -E "freeze_|black_start" &
ffmpeg -hide_banner -i $O/1-seriya-tolyq.mp4 -vn -af ebur128=peak=true -f null - 2>&1 | grep -E "I: |Peak:" | tail -2 & wait
i=0;for t in 0.3 1.2 2.2 3 5 7.5 10 178 181 186 191.5 197 200 204.8 206.5 208.4; do ffmpeg -y -loglevel error -ss $t -i $O/1-seriya-tolyq.mp4 -frames:v 1 -vf scale=480:-1 fc_$(printf %02d $i).png; i=$((i+1)); done; ffmpeg -y -loglevel error -i fc_%02d.png -vf tile=4x4 fc.png; echo DONE
