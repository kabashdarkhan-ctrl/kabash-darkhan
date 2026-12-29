# join.sh <shot...>: encode the used part of each scene, hard cuts, new soundtrack -> $OUT
cd "$(dirname "$0")"; OUT=${OUT:-part.mp4}; mkdir -p v2; : > v2/list.txt
enc(){ n=$(printf %02d $1); read A B <<< $(python3 -c "import json;print(*json.load(open(__import__('os').environ.get('CUT','cut.json')))['$1'])")
 F=$(cat new_$n 2>/dev/null || python3 -c "import os;n=len([f for f in os.listdir('n$n') if len(f)==8]);import json;d=[x['dur'] for x in json.load(open('nur_shots.json')) if x['n']==$1][0];print(24 if n>d*18 else 12)")
 S=$(python3 -c "print(round($A*$F))"); N=$(python3 -c "print(round(($B-$A)*$F))"); X=""; [ $1 = 1 ] && X=",fade=in:0:10"; [ $1 = 27 ] && X=",fade=out:st=$(python3 -c "print($B-$A-.6)"):d=0.6"
 ffmpeg -y -loglevel error -threads 2 -framerate $F -start_number $S -i n$n/%04d.png -frames:v $((N*24/F)) -filter_complex "[0]format=gbrp,hqdn3d=1.2:1.2:3:3,split[a][b];[b]lutrgb=r='clip((val-225)*8,0,255)':g='clip((val-225)*8,0,255)':b='clip((val-215)*8,0,255)',gblur=sigma=11,format=gbrp[c];[a]format=gbrp[a2];[a2][c]blend=all_mode=screen:all_opacity=0.34,format=gbrp,scale=1920:1080:flags=lanczos,unsharp=5:5:.5,format=yuv420p,fps=24$X[v]" -map "[v]" -c:v libx264 -crf 17 -preset medium v2/c$n.mp4; }
for s in "$@"; do n=$(printf %02d $s); [ -s v2/c$n.mp4 -a -z "$FORCE" ] || enc $s; echo "file 'c$n.mp4'" >> v2/list.txt; done
ffmpeg -y -loglevel error -f concat -safe 0 -i v2/list.txt -c copy v2/v.mp4
../bv/bin/python - "$@" <<'P'
import sys,json,numpy as np
from scipy.io import wavfile as wf
C=json.load(open(__import__('os').environ.get('CUT','cut.json')));sr,x=wf.read('ep_audio.wav');o={};t=0
for n in range(1,28): a,b=C[str(n)];o[n]=(t,t+b-a);t+=b-a
wf.write('v2/a.wav',sr,np.concatenate([x[round(o[int(n)][0]*sr):round(o[int(n)][1]*sr)] for n in sys.argv[1:]]))
P
ffmpeg -y -loglevel error -i v2/v.mp4 -i v2/a.wav -c:v copy -af volume=-1.2dB,alimiter=limit=0.8:level=0 -ar 48000 -c:a aac -b:a 192k -shortest -movflags +faststart $OUT; ffprobe -v error -show_entries format=duration,size -of csv=p=0 $OUT
