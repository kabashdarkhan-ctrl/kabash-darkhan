# rs.sh <shot> [fps]: render one shot with two workers, add glow and its narration -> clip_NN.mp4
s=$1; f=${2:-24}; D=n$(printf %02d $s)
for k in 0 1; do FPS=$f python nur.py $s part $k 2 > r_$s$k.txt 2>&1 & done; wait
grep -hE "Error|, line" r_${s}0.txt r_${s}1.txt | tail -3; echo "$D frames $(ls $D/????.png | wc -l)"
read OFF DUR <<< $(python3 -c "
import json;a=json.load(open('nur_shots.json'));print(sum(x['dur'] for x in a if x['n']<$s),[x['dur'] for x in a if x['n']==$s][0])")
ffmpeg -y -loglevel error -framerate $f -i $D/%04d.png -ss $OFF -t $DUR -i nur_audio.wav -filter_complex "[0]format=gbrp,hqdn3d=1.2:1.2:3:3,split[a][b];[b]lutrgb=r='clip((val-225)*8,0,255)':g='clip((val-225)*8,0,255)':b='clip((val-215)*8,0,255)',gblur=sigma=11,format=gbrp[c];[a]format=gbrp[a2];[a2][c]blend=all_mode=screen:all_opacity=0.34,format=gbrp,scale=1920:1080:flags=lanczos,unsharp=5:5:.5,format=yuv420p,fps=24,fade=in:0:6,fade=out:st=$(python3 -c "print($DUR-.3)"):d=0.3[v]" -map "[v]" -map 1:a -t $DUR -c:v libx264 -crf 17 -preset medium -c:a aac -b:a 192k -ar 48000 clip_$(printf %02d $s).mp4
