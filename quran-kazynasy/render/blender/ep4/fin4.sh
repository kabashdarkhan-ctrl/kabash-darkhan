# episode 4 without voices: encode the finished shots, join with the common intro, add sea/foley and the wordless hum
cd /tmp/claude-0/s/755234249826/scratchpad/film; mkdir -p v3; D(){ python3 -c "import json;print([s['dur'] for s in json.load(open('ep4/nur_shots.json')) if s['n']==$1][0])"; }
export -f D
ORD=$(python3 -c "import json;print(*[s['n'] for s in json.load(open('ep4/nur_shots.json'))])")
printf '%s\n' ${SHOTS:-$ORD} | xargs -P 2 -I{} bash -c 'd=$(D {}); c=-; case {} in 402) c=e4tb;; 423) c=e4tq;; 424) c=e4t1;; 425) c=e4t2;; 426) c=e4t3;; esac; x=""; [ {} = 427 ] && x=",fade=out:st=$(python3 -c "print($d-.8)"):d=0.75"; bash enc2.sh e4_{} f{} 12 0 $d $c "$x"'
{ echo "file 'c01.mp4'"; for s in $ORD; do echo "file 'e4_$s.mp4'"; done; } > v3/list4.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i v3/list4.txt -c copy v3/v_e4.mp4
../bv/bin/python ep4/mix4.py
O=/home/user/kabash-darkhan/quran-kazynasy/output
ffmpeg -y -loglevel error -i v3/v_e4.mp4 -i ep4/full_n.wav -c:v copy -af "alimiter=limit=0.8:level=0" -ar 48000 -c:a aac -b:a 192k -movflags +faststart $O/yt-4-dauyssyz.mp4
ffprobe -v error -show_entries stream=codec_name,duration -of csv=p=0 $O/yt-4-dauyssyz.mp4; ls -la $O/yt-4-dauyssyz.mp4
