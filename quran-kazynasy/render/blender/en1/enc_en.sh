# enc2.sh <name> <frames dir> <fps> <from s> <to s> <caption dir|-> [extra filter]
cd /tmp/claude-0/s/755234249826/scratchpad/film; o=$1;d=$2;F=$3
S=$(python3 -c "print(round($4*$F))");N=$(python3 -c "print(round(($5-$4)*24))")
G="[0]format=gbrp,hqdn3d=1.2:1.2:3:3,split[a][b];[b]lutrgb=r='clip((val-225)*8,0,255)':g='clip((val-225)*8,0,255)':b='clip((val-215)*8,0,255)',gblur=sigma=11,format=gbrp[c];[a]format=gbrp[a2];[a2][c]blend=all_mode=screen:all_opacity=0.34,format=gbrp,scale=1920:1080:flags=lanczos,unsharp=5:5:.5,fps=24${7}[m]"
if [ "$6" = - ]; then I="";G="$G;[m]format=yuv420p[v]"; else I="-framerate 24 -i $6/%04d.png";G="$G;[m][1]overlay=eof_action=pass:format=auto,format=yuv420p[v]"; fi
ffmpeg -y -loglevel error -threads 2 -framerate $F -start_number $S -i $d/%04d.png $I -filter_complex "$G" -map "[v]" -frames:v $N -c:v libx264 -crf 17 -preset medium en1/$o.mp4
echo $o $(ffprobe -v error -count_packets -show_entries stream=nb_read_packets -of csv=p=0 en1/$o.mp4) want $N
