(for s in s4 s5; do ../bv/bin/python anim.py $s 0 2 24 > p0$s.txt 2>&1; done)& (for s in s4 s5; do ../bv/bin/python anim.py $s 1 2 24 > p1$s.txt 2>&1; done)& wait
echo frames $(ls s4/????.png | wc -l)/204 $(ls s5/????.png | wc -l)/156
OFF=$(python3 -c "import json;print(sum(s['dur'] for s in json.load(open('../render/shots.json'))[:3]))"); OFF2=$(python3 -c "print($OFF+12)")
BL="format=gbrp,hqdn3d=1.5:1.5:5:5,split[a][b];[b]lutrgb=r='clip((val-225)*8,0,255)':g='clip((val-225)*8,0,255)':b='clip((val-215)*8,0,255)',gblur=sigma=12[c];[a][c]blend=all_mode=screen:all_opacity=.42,scale=1920:1080:flags=lanczos,unsharp=5:5:.5,format=yuv420p"
for x in "s4 8.5 $OFF" "s5 6.5 $OFF2"; do set -- $x; ffmpeg -y -loglevel error -framerate 24 -i $1/%04d.png -ss $3 -t $2 -i ../render/audio.wav -filter_complex "[0]$BL,fade=in:0:8,fade=out:st=$(python3 -c "print($2-.35)"):d=.35[v];[1]afade=in:0:d=.2,afade=out:st=$(python3 -c "print($2-.4)"):d=.4[au]" -map "[v]" -map "[au]" -c:v libx264 -crf 17 -preset medium -c:a aac -b:a 192k -ar 48000 $1.mp4; done
printf "file 's4.mp4'\nfile 's5.mp4'\n" > cl.txt
O=/home/user/kabash-darkhan/quran-kazynasy/output/nur-qozgalys-ulgi.mp4
ffmpeg -y -loglevel error -f concat -safe 0 -i cl.txt -c:v copy -af loudnorm=I=-16:TP=-1.5 -ar 48000 -c:a aac -b:a 192k -movflags +faststart $O
ffprobe -v error -show_entries format=duration,size:stream=codec_name,width,height,r_frame_rate,nb_frames -of compact $O
ffmpeg -hide_banner -nostats -i $O -af ebur128=peak=true:framelog=quiet -vn -f null - 2>&1 | grep -E "I:|Peak:"
ffmpeg -y -loglevel error -i $O -vf "fps=1,scale=480:-1,tile=4x4" -frames:v 1 clip.jpg
grep -h "rror" p*.txt | grep -v CUEW
